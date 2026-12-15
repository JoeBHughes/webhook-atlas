"""Run every Python snippet in the docs against the signature test vectors."""

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "snippets" / "python"))

from verify_mux import verify_mux          # noqa: E402
from verify_twitch import verify_twitch    # noqa: E402

DATA = json.loads((ROOT / "tests" / "vectors.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("v", DATA["vectors"], ids=lambda v: f"{v['platform']}: {v['name']}")
def test_vector(v):
    body = v["body"].encode()
    if v["platform"] == "mux":
        result = verify_mux(body, v["headers"].get("Mux-Signature", ""), DATA["secret"], now=v["now"])
    else:
        now = datetime.fromtimestamp(v["now"], timezone.utc)
        result = verify_twitch(v["headers"], body, DATA["secret"], now=now)
    assert result is v["expect"]


def test_playback_urls_from_cli_example():
    from on_asset_ready import playback_urls
    event = json.loads((ROOT / "data/mux/examples/video.asset.ready.json").read_text(encoding="utf-8"))
    urls = playback_urls(event)
    pid = event["data"]["playback_ids"][0]["id"]
    assert urls["hls"] == f"https://stream.mux.com/{pid}.m3u8"
    assert urls["thumbnail"] == f"https://image.mux.com/{pid}/thumbnail.jpg"
    assert urls["duration_seconds"] == 120.5


def test_playback_urls_rejects_other_events():
    from on_asset_ready import playback_urls
    event = json.loads((ROOT / "data/mux/examples/video.asset.created.json").read_text(encoding="utf-8"))
    with pytest.raises(ValueError):
        playback_urls(event)
