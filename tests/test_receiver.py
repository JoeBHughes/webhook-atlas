"""Send signed and tampered requests to the receiver snippet and check every response.

This is the same test suite the agent build test uses to score an agent's receiver.
Point RECEIVER_MODULE at another file to test a different receiver.
"""

import hashlib
import hmac
import importlib
import json
import os
import sys
import threading
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
MUX_SECRET = "mux-test-secret"
TWITCH_SECRET = "twitch-test-secret-123"


@pytest.fixture(scope="module")
def base_url():
    module_path = Path(os.environ.get("RECEIVER_MODULE", ROOT / "snippets/python/receiver.py")).resolve()
    sys.path.insert(0, str(module_path.parent))
    os.environ["MUX_WEBHOOK_SECRET"] = MUX_SECRET
    os.environ["TWITCH_WEBHOOK_SECRET"] = TWITCH_SECRET
    module = importlib.import_module(module_path.stem)
    server = module.make_server(0)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_address[1]}"
    server.shutdown()


def post(url, body, headers):
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            return r.status, r.read(), r.headers.get("Content-Type", "")
    except urllib.error.HTTPError as e:
        return e.code, e.read(), e.headers.get("Content-Type", "")


def mux_headers(body, secret=MUX_SECRET, ts=None):
    ts = ts or int(time.time())
    sig = hmac.new(secret.encode(), f"{ts}.".encode() + body, hashlib.sha256).hexdigest()
    return {"Content-Type": "application/json", "Mux-Signature": f"t={ts},v1={sig}"}


def twitch_headers(body, kind="notification", msg_id="msg-1", secret=TWITCH_SECRET, ts=None):
    ts = ts or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f000Z")
    sig = "sha256=" + hmac.new(secret.encode(), (msg_id + ts).encode() + body, hashlib.sha256).hexdigest()
    return {"Content-Type": "application/json", "Twitch-Eventsub-Message-Id": msg_id,
            "Twitch-Eventsub-Message-Timestamp": ts, "Twitch-Eventsub-Message-Signature": sig,
            "Twitch-Eventsub-Message-Type": kind,
            "Twitch-Eventsub-Subscription-Type": "channel.follow",
            "Twitch-Eventsub-Subscription-Version": "2"}


MUX_BODY = (ROOT / "data/mux/examples/video.asset.ready.json").read_bytes()
TWITCH_BODY = (ROOT / "data/twitch/examples/channel.follow@2.json").read_bytes()


def test_mux_valid_event_gets_2xx(base_url):
    status, _, _ = post(f"{base_url}/webhooks/mux", MUX_BODY, mux_headers(MUX_BODY))
    assert 200 <= status < 300


def test_mux_tampered_body_is_rejected(base_url):
    headers = mux_headers(MUX_BODY)
    status, _, _ = post(f"{base_url}/webhooks/mux", MUX_BODY.replace(b"ready", b"errored", 1), headers)
    assert 400 <= status < 500


def test_mux_wrong_secret_is_rejected(base_url):
    status, _, _ = post(f"{base_url}/webhooks/mux", MUX_BODY, mux_headers(MUX_BODY, secret="nope"))
    assert 400 <= status < 500


def test_mux_stale_timestamp_is_rejected(base_url):
    old = int(time.time()) - 3600
    status, _, _ = post(f"{base_url}/webhooks/mux", MUX_BODY, mux_headers(MUX_BODY, ts=old))
    assert 400 <= status < 500


def test_twitch_challenge_is_echoed_as_plain_text(base_url):
    body = json.dumps({"challenge": "pogchamp-kappa-360noscope-vohiyo",
                       "subscription": json.loads(TWITCH_BODY)["subscription"]}).encode()
    status, reply, content_type = post(f"{base_url}/webhooks/twitch", body,
                                       twitch_headers(body, kind="webhook_callback_verification",
                                                      msg_id="msg-challenge"))
    assert status == 200
    assert reply == b"pogchamp-kappa-360noscope-vohiyo"
    assert content_type.startswith("text/plain")


def test_twitch_valid_notification_gets_2xx(base_url):
    status, _, _ = post(f"{base_url}/webhooks/twitch", TWITCH_BODY, twitch_headers(TWITCH_BODY))
    assert 200 <= status < 300


def test_twitch_duplicate_notification_still_gets_2xx(base_url):
    headers = twitch_headers(TWITCH_BODY, msg_id="msg-dup")
    first, _, _ = post(f"{base_url}/webhooks/twitch", TWITCH_BODY, headers)
    second, _, _ = post(f"{base_url}/webhooks/twitch", TWITCH_BODY, headers)
    assert 200 <= first < 300 and 200 <= second < 300


def test_twitch_revocation_gets_2xx(base_url):
    body = json.dumps({"subscription": {**json.loads(TWITCH_BODY)["subscription"],
                                        "status": "authorization_revoked"}}).encode()
    status, _, _ = post(f"{base_url}/webhooks/twitch", body,
                        twitch_headers(body, kind="revocation", msg_id="msg-revoke"))
    assert 200 <= status < 300


def test_twitch_tampered_body_is_rejected(base_url):
    headers = twitch_headers(TWITCH_BODY, msg_id="msg-tamper")
    status, _, _ = post(f"{base_url}/webhooks/twitch", TWITCH_BODY.replace(b"example", b"evil", 1), headers)
    assert 400 <= status < 500


def test_twitch_forged_challenge_is_rejected(base_url):
    body = json.dumps({"challenge": "attacker"}).encode()
    headers = twitch_headers(body, kind="webhook_callback_verification", secret="nope")
    status, reply, _ = post(f"{base_url}/webhooks/twitch", body, headers)
    assert 400 <= status < 500 and reply != b"attacker"
