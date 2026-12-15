"""Build signature test vectors for both platforms.

An automated script signs real example payloads the same way each platform's official
CLI does, then makes broken copies. Every snippet in the docs must accept the good
vectors and reject the bad ones.

- Mux, per muxinc/cli src/lib/webhook-signing.ts:
  HMAC-SHA256 over "<timestamp>.<raw body>", sent as "t=<timestamp>,v1=<hex>"
- Twitch, per twitchdev/twitch-cli internal/events/trigger/forward_event.go:
  HMAC-SHA256 over message ID + timestamp + raw body, sent as "sha256=<hex>"

Usage:
    python scripts/make_vectors.py
"""

import hashlib
import hmac
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECRET = "atlas-test-secret-0123456789"
NOW = 1797292800                                   # 2026-12-15T00:00:00Z
NOW_ISO = "2026-12-15T00:00:00Z"


def mux_sig(body, ts, secret=SECRET):
    return hmac.new(secret.encode(), f"{ts}.".encode() + body, hashlib.sha256).hexdigest()


def twitch_sig(msg_id, ts, body, secret=SECRET):
    return "sha256=" + hmac.new(secret.encode(), (msg_id + ts).encode() + body, hashlib.sha256).hexdigest()


def mux_vectors():
    body = (ROOT / "data/mux/examples/video.asset.ready.json").read_text(encoding="utf-8").encode()
    ts = NOW - 30
    good = f"t={ts},v1={mux_sig(body, ts)}"
    v = [
        ("valid signature", body, good, True),
        ("valid, with two v1 signatures (the Mux SDK accepts any match)",
         body, f"t={ts},v1={mux_sig(body, ts, 'old-secret')},v1={mux_sig(body, ts)}", True),
        ("valid, with spaces after commas", body, f"t={ts}, v1={mux_sig(body, ts)}", True),
        ("body changed after signing", body.replace(b'"ready"', b'"errored"', 1), good, False),
        ("body re-serialized as compact JSON", json.dumps(json.loads(body), separators=(",", ":")).encode(), good, False),
        ("signed with a different secret", body, f"t={ts},v1={mux_sig(body, ts, 'wrong-secret')}", False),
        ("timestamp changed after signing", body, f"t={ts + 1},v1={mux_sig(body, ts)}", False),
        ("timestamp older than 5 minutes", body, f"t={NOW - 301},v1={mux_sig(body, NOW - 301)}", False),
        ("missing v1 signature", body, f"t={ts}", False),
        ("unknown scheme only", body, f"t={ts},v0={mux_sig(body, ts)}", False),
        ("empty header", body, "", False),
    ]
    return [{"platform": "mux", "name": n, "body": b.decode(), "headers": {"Mux-Signature": h},
             "now": NOW, "expect": e} for n, b, h, e in v]


def twitch_vectors():
    body = (ROOT / "data/twitch/examples/channel.follow@2.json").read_text(encoding="utf-8").encode()
    mid = "befa7b53-d79d-478f-86b9-120f112b044e"
    ts = "2026-12-14T23:59:30.123456789Z"
    ts_zero = "2026-12-14T23:59:30.120000000Z"

    def headers(msg_id=mid, timestamp=ts, sig=None, kind="notification", lower=False, b=body):
        h = {"Twitch-Eventsub-Message-Id": msg_id, "Twitch-Eventsub-Message-Timestamp": timestamp,
             "Twitch-Eventsub-Message-Signature": sig or twitch_sig(msg_id, timestamp, b),
             "Twitch-Eventsub-Message-Type": kind,
             "Twitch-Eventsub-Subscription-Type": "channel.follow",
             "Twitch-Eventsub-Subscription-Version": "2"}
        return {k.lower(): v for k, v in h.items()} if lower else h

    v = [
        ("valid notification", body, headers(), True),
        ("valid, header names in lowercase", body, headers(lower=True), True),
        ("valid, timestamp ends in zeros (sign it exactly as sent)", body,
         headers(timestamp=ts_zero, sig=twitch_sig(mid, ts_zero, body)), True),
        ("body changed after signing", body.replace(b"examplestreamer", b"someoneelse", 1), headers(), False),
        ("message ID changed after signing", body,
         headers(msg_id="00000000-0000-0000-0000-000000000000", sig=twitch_sig(mid, ts, body)), False),
        ("timestamp reformatted before signing", body,
         headers(timestamp=ts_zero, sig=twitch_sig(mid, "2026-12-14T23:59:30.12Z", body)), False),
        ("signed with a different secret", body,
         headers(sig=twitch_sig(mid, ts, body, "wrong-secret")), False),
        ("signature without the sha256= prefix", body,
         headers(sig=twitch_sig(mid, ts, body)[7:]), False),
        ("timestamp older than 10 minutes", body,
         headers(timestamp="2026-12-14T23:49:59.000000000Z",
                 sig=twitch_sig(mid, "2026-12-14T23:49:59.000000000Z", body)), False),
    ]
    return [{"platform": "twitch", "name": n, "body": b.decode(), "headers": h, "now": NOW,
             "expect": e} for n, b, h, e in v]


def main():
    vectors = {"secret": SECRET, "now": NOW, "now_iso": NOW_ISO,
               "vectors": mux_vectors() + twitch_vectors()}
    out = ROOT / "tests" / "vectors.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(vectors, indent=2) + "\n")
    print(f"Wrote {len(vectors['vectors'])} signature test vectors")


if __name__ == "__main__":
    main()
