"""Extract Mux endpoints and webhook events from Mux's official Node SDK.

An automated script reads two things from a local checkout of muxinc/mux-node-sdk:
the api.md files, which list every endpoint with its HTTP method and path, and the
webhook event types. It writes data/mux/endpoints.json and data/mux/events.json.

The JSON Schema for the events (data/mux/events.schema.json) comes from the SDK's
TypeScript types through ts-json-schema-generator. See README.md for the command.

Usage:
    python scripts/extract_mux.py path/to/mux-node-sdk
"""

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "mux"

CODE_LINE = re.compile(
    r'<code title="(?P<method>get|post|put|patch|delete) (?P<path>[^"]+)">'
    r"client\.(?P<client>[A-Za-z0-9.]+)\.<a [^>]*>(?P<op>[A-Za-z0-9]+)</a>\((?P<args>[^)]*)\)"
    r"(?: -&gt; | -> )?(?P<returns>[^<]*)</code>"
)


def endpoint_group(path):
    """Name the API area and resource an endpoint belongs to, such as video/assets."""
    m = re.match(r"^/([a-z0-9-]+)/v\d+/([a-z-]+)", path)
    if m:
        return f"{m.group(1)}/{m.group(2)}"
    return "playback"


def extract_endpoints(sdk):
    files = [sdk / "api.md", *sorted((sdk / "src" / "resources").glob("*/api.md"))]
    endpoints = []
    for f in files:
        for line in f.read_text(encoding="utf-8").splitlines():
            m = CODE_LINE.search(line)
            if not m:
                continue
            path = m.group("path")
            endpoints.append({
                "id": f"mux.{m.group('client')}.{m.group('op')}",
                "method": m.group("method").upper(),
                "path": path,
                "group": endpoint_group(path),
                "sdk_call": f"client.{m.group('client')}.{m.group('op')}({m.group('args')})",
                "returns": m.group("returns").strip() or None,
                "source": str(f.relative_to(sdk)),
            })
    return endpoints


def object_for(event_type):
    """Name the Mux object an event is about, from the event type."""
    if event_type.startswith("video.upload."):
        return "upload"
    if event_type.startswith("video.live_stream.simulcast_target."):
        return "simulcast-target"
    if event_type.startswith("video.live_stream."):
        return "live-stream"
    if ".track." in event_type:
        return "track"
    if ".static_rendition" in event_type:
        return "static-rendition"
    if event_type.startswith("video.asset."):
        return "asset"
    if event_type.startswith("robots."):
        return "robots-job"
    if event_type.startswith("video.delivery."):
        return "delivery"
    return "other"


RELATED_GROUPS = {
    "asset": ["video/assets"],
    "track": ["video/assets"],
    "static-rendition": ["video/assets"],
    "upload": ["video/uploads"],
    "live-stream": ["video/live-streams"],
    "simulcast-target": ["video/live-streams"],
    "robots-job": ["robots/jobs"],
    "delivery": ["video/delivery-usage"],
}


def extract_events(schema):
    defs = schema["definitions"]
    events = []
    for ref in defs["UnwrapWebhookEvent"]["anyOf"]:
        name = ref["$ref"].split("/")[-1]
        d = defs[name]
        props = d["properties"]
        event_type = props["type"]["const"]
        data_ref = props["data"].get("$ref", "").split("/")[-1] or None
        product = "robots" if event_type.startswith("robots.") else "video"
        events.append({
            "id": f"mux.event.{event_type}",
            "type": event_type,
            "product": product,
            "object": object_for(event_type),
            "sdk_type": name,
            "data_type": data_ref,
            "related_endpoint_groups": RELATED_GROUPS.get(object_for(event_type), []),
        })
    return events


def main():
    sdk = Path(sys.argv[1]).resolve()
    schema = json.loads((OUT / "events.schema.json").read_text(encoding="utf-8"))
    commit = subprocess.run(["git", "-C", str(sdk), "rev-parse", "HEAD"],
                            capture_output=True, text=True).stdout.strip()
    endpoints = extract_endpoints(sdk)
    events = extract_events(schema)
    meta = {"source": "https://github.com/muxinc/mux-node-sdk", "commit": commit}
    (OUT / "endpoints.json").write_text(json.dumps({"meta": meta, "endpoints": endpoints}, indent=2))
    (OUT / "events.json").write_text(json.dumps({"meta": meta, "events": events}, indent=2))
    print(f"Mux: {len(endpoints)} endpoints, {len(events)} event types")


if __name__ == "__main__":
    main()
