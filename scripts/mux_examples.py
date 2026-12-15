"""Rebuild the example webhook payloads that the official Mux CLI sends.

`mux webhooks trigger` in muxinc/cli sends synthetic events built by
src/lib/example-webhooks.ts. This script is a line-by-line Python port of that file,
with fixed IDs and timestamps so the output is the same on every run. It writes one
file per event type to data/mux/examples/.

The port keeps the CLI's field names, values and event list exactly. Only the random
IDs and the current time are replaced with fixed values.

Usage:
    python scripts/mux_examples.py
"""

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "mux" / "examples"
CLI_SOURCE = "https://github.com/muxinc/cli/blob/0352a3de6036ac11a431d4a4c5da4a904750153d/src/lib/example-webhooks.ts"

WEBHOOK_EVENT_TYPES = [
    "video.asset.created", "video.asset.ready", "video.asset.errored", "video.asset.updated",
    "video.asset.deleted", "video.asset.live_stream_completed",
    "video.asset.non_standard_input_detected", "video.asset.master.ready",
    "video.asset.master.preparing", "video.asset.master.deleted", "video.asset.master.errored",
    "video.asset.track.created", "video.asset.track.ready", "video.asset.track.errored",
    "video.asset.track.deleted", "video.asset.static_rendition.created",
    "video.asset.static_rendition.ready", "video.asset.static_rendition.errored",
    "video.asset.static_rendition.deleted", "video.asset.static_rendition.skipped",
    "video.asset.warning", "video.upload.asset_created", "video.upload.cancelled",
    "video.upload.created", "video.upload.errored", "video.live_stream.created",
    "video.live_stream.connected", "video.live_stream.recording", "video.live_stream.active",
    "video.live_stream.disconnected", "video.live_stream.idle", "video.live_stream.updated",
    "video.live_stream.enabled", "video.live_stream.disabled", "video.live_stream.deleted",
    "video.live_stream.warning", "video.live_stream.simulcast_target.created",
    "video.live_stream.simulcast_target.idle", "video.live_stream.simulcast_target.starting",
    "video.live_stream.simulcast_target.broadcasting",
    "video.live_stream.simulcast_target.errored", "video.live_stream.simulcast_target.deleted",
    "video.live_stream.simulcast_target.updated",
]

NOW_UNIX = 1797292800            # 2026-12-15T00:00:00Z, a fixed stand-in for "now"
NOW_ISO = "2026-12-15T00:00:00.000000Z"


def fixed_id(*parts):
    """A stable stand-in for the CLI's random base64url IDs."""
    return hashlib.sha256("/".join(parts).encode()).hexdigest()[:22]


def example_asset(status, asset_id):
    base = {
        "id": asset_id, "status": status, "created_at": NOW_UNIX,
        "video_quality": "plus", "max_resolution_tier": "1080p", "encoding_tier": "smart",
        "ingest_type": "on_demand_url", "master_access": "none", "mp4_support": "none",
        "normalize_audio": False, "passthrough": "", "is_live": False, "test": False,
        "meta": {"title": "", "creator_id": "", "external_id": ""},
        "progress": ({"state": "completed", "progress": 100} if status == "ready"
                     else {"state": "errored", "progress": -1} if status == "errored"
                     else {"state": "ingesting", "progress": 0}),
    }
    if status == "ready":
        base.update({
            "duration": 120.5, "aspect_ratio": "16:9", "max_stored_resolution": "HD",
            "max_stored_frame_rate": 29.97, "resolution_tier": "1080p",
            "tracks": [
                {"type": "video", "id": fixed_id(asset_id, "video"), "status": "ready",
                 "primary": True, "max_width": 1920, "max_height": 1080,
                 "max_frame_rate": 29.97, "duration": 120.5},
                {"type": "audio", "id": fixed_id(asset_id, "audio"), "status": "ready",
                 "primary": True, "name": "Default", "language_code": "und",
                 "max_channels": 2, "duration": 120.5},
            ],
            "playback_ids": [{"id": fixed_id(asset_id, "playback"), "policy": "public"}],
            "static_renditions": {"status": "ready"},
        })
    if status == "errored":
        base["errors"] = {"type": "invalid_input",
                          "messages": ["The input file is not a valid video file."]}
    return base


def example_upload(status, upload_id):
    base = {"id": upload_id, "status": status, "created_at": NOW_UNIX, "timeout": 3600,
            "new_asset_settings": {"playback_policies": ["public"]},
            "cors_origin": "https://example.com"}
    if status == "asset_created":
        base["asset_id"] = fixed_id(upload_id, "asset")
    return base


def example_live_stream(status, stream_id):
    return {"id": stream_id, "status": status, "created_at": NOW_UNIX,
            "stream_key": fixed_id(stream_id, "key"),
            "playback_ids": [{"id": fixed_id(stream_id, "playback"), "policy": "public"}],
            "new_asset_settings": {"playback_policies": ["public"]},
            "latency_mode": "low", "reconnect_window": 60, "max_continuous_duration": 43200}


def example_track(status, track_id):
    base = {"id": track_id, "type": "text", "text_type": "subtitles", "language_code": "en",
            "name": "English", "status": status}
    if status == "ready":
        base["duration"] = 120.5
    if status == "errored":
        base["errors"] = {"type": "invalid_input",
                          "messages": ["The subtitle file could not be parsed."]}
    return base


def example_static_rendition(status, rendition_id):
    return {"id": rendition_id, "name": "720p.mp4", "ext": "mp4", "resolution": "720p",
            "resolution_tier": "720p", "width": 1280, "height": 720, "bitrate": 2000000,
            "filesize": "30000000", "status": status, "type": "standard"}


def example_simulcast_target(status, target_id):
    return {"id": target_id, "status": status, "url": "rtmp://live.example.com/app",
            "stream_key": fixed_id(target_id, "key"), "passthrough": ""}


def object_type(event_type):
    if event_type.startswith("video.upload."):
        return "upload"
    if event_type.startswith("video.live_stream.simulcast_target."):
        return "simulcast-target"
    if event_type.startswith("video.live_stream."):
        return "live-stream"
    if ".track." in event_type:
        return "track"
    if ".static_rendition." in event_type:
        return "static-rendition"
    return "asset"


def data_for(event_type, oid):
    t = event_type
    if t == "video.asset.created":
        return example_asset("preparing", oid)
    if t == "video.asset.errored":
        return example_asset("errored", oid)
    if t in ("video.asset.ready", "video.asset.updated", "video.asset.deleted",
             "video.asset.live_stream_completed", "video.asset.warning"):
        return example_asset("ready", oid)
    if t == "video.asset.non_standard_input_detected":
        a = example_asset("preparing", oid)
        a.update({
            "non_standard_input_reasons": {"video_codec": "av1"}, "aspect_ratio": "16:9",
            "max_stored_resolution": "HD", "max_stored_frame_rate": 30, "resolution_tier": "1080p",
            "tracks": [
                {"type": "audio", "primary": True, "max_channels": 2,
                 "max_channel_layout": "stereo", "id": fixed_id(oid, "audio"), "duration": 120.5},
                {"type": "video", "max_width": 1920, "max_height": 1080, "max_frame_rate": 30,
                 "id": fixed_id(oid, "video"), "duration": 120.5},
            ],
        })
        return a
    if t.startswith("video.asset.master."):
        return example_asset("ready", oid)
    if t.startswith("video.asset.track."):
        status = {"created": "preparing", "errored": "errored"}.get(t.rsplit(".", 1)[1], "ready")
        return example_track(status, oid)
    if t.startswith("video.asset.static_rendition."):
        status = {"created": "preparing", "errored": "errored", "skipped": "skipped"}.get(
            t.rsplit(".", 1)[1], "ready")
        return example_static_rendition(status, oid)
    if t.startswith("video.upload."):
        status = {"created": "waiting", "asset_created": "asset_created",
                  "cancelled": "cancelled", "errored": "errored"}[t.rsplit(".", 1)[1]]
        return example_upload(status, oid)
    if t.startswith("video.live_stream.simulcast_target."):
        status = {"starting": "starting", "broadcasting": "broadcasting", "errored": "errored",
                  "deleted": "deleted"}.get(t.rsplit(".", 1)[1], "idle")
        return example_simulcast_target(status, oid)
    if t.startswith("video.live_stream."):
        status = {"connected": "connected", "recording": "recording", "active": "active",
                  "disconnected": "disconnected"}.get(t.rsplit(".", 1)[1], "idle")
        return example_live_stream(status, oid)
    return example_asset("ready", oid)


def generate(event_type):
    oid = fixed_id(event_type, "object")
    return {
        "type": event_type,
        "id": f"{fixed_id(event_type, 'event')[:8]}-0000-4000-8000-000000000000",
        "created_at": NOW_ISO,
        "object": {"type": object_type(event_type), "id": oid},
        "environment": {"name": "Development", "id": "env-example"},
        "data": data_for(event_type, oid),
        "request_id": None,
        "attempts": [],
        "accessor": None,
        "accessor_source": None,
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for t in WEBHOOK_EVENT_TYPES:
        (OUT / f"{t}.json").write_text(json.dumps(generate(t), indent=2) + "\n")
    (OUT / "_source.json").write_text(json.dumps(
        {"source": CLI_SOURCE, "note": "Python port with fixed IDs and timestamps",
         "event_types": len(WEBHOOK_EVENT_TYPES)}, indent=2) + "\n")
    print(f"Wrote {len(WEBHOOK_EVENT_TYPES)} Mux example payloads")


if __name__ == "__main__":
    main()
