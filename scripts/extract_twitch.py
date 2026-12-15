"""Extract Twitch EventSub subscription types and payload shapes from the official Twitch CLI.

Twitch doesn't publish a machine-readable EventSub schema. The official Twitch CLI
(twitchdev/twitch-cli) is the closest thing: it defines a Go struct for every event it
can send. An automated script reads those Go files as text. It doesn't build or run
the CLI. It writes:

- data/twitch/events.json: each subscription type, its version and its payload struct
- data/twitch/events.schema.json: a JSON Schema built from the Go structs
- data/twitch/examples/: one example notification per subscription type

Usage:
    python scripts/extract_twitch.py path/to/twitch-cli
"""

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "twitch"

STRUCT = re.compile(r"type (\w+) struct \{(.*?)\n\}", re.S)
FIELD = re.compile(r'^\s*(\w+)\s+([\[\]\*\w.{}]+)\s+`json:"([^"]*)"`', re.M)
SCALARS = {"string": "string", "int": "integer", "int64": "integer", "bool": "boolean",
           "float64": "number"}


def parse_structs(models_dir):
    structs = {}
    for f in sorted(models_dir.glob("*.go")):
        if f.name.endswith("_test.go"):
            continue
        for name, body in STRUCT.findall(f.read_text(encoding="utf-8")):
            fields = []
            for _, gotype, tag in FIELD.findall(body):
                json_name, *opts = tag.split(",")
                if json_name == "-":
                    continue
                fields.append({"name": json_name, "go_type": gotype,
                               "optional": "omitempty" in opts or gotype.startswith("*")})
            structs[name] = {"fields": fields, "file": f.name}
    return structs


def to_schema(gotype, structs):
    nullable = gotype.startswith("*")
    gotype = gotype.lstrip("*")
    if gotype.startswith("[]"):
        schema = {"type": "array", "items": to_schema(gotype[2:], structs)}
    elif gotype in SCALARS:
        schema = {"type": SCALARS[gotype]}
    elif gotype in ("interface{}", "any"):
        schema = {}
    elif gotype in structs:
        schema = {"$ref": f"#/definitions/{gotype}"}
    else:
        schema = {}
    if nullable and schema:
        schema = {"anyOf": [schema, {"type": "null"}]}
    return schema


def struct_schema(name, structs):
    props, required = {}, []
    for field in structs[name]["fields"]:
        props[field["name"]] = to_schema(field["go_type"], structs)
        if not field["optional"]:
            required.append(field["name"])
    return {"type": "object", "properties": props, "required": required,
            "x-go-struct": name, "x-go-file": structs[name]["file"]}


def parse_event_files(types_dir):
    """Return (topic, version, struct, source file) for every webhook subscription type."""
    rows = []
    for d in sorted(p for p in types_dir.iterdir() if p.is_dir() and p.name != "_template"):
        files = [f for f in d.glob("*.go") if not f.name.endswith("_test.go")]
        src = "\n".join(f.read_text(encoding="utf-8") for f in files)
        webhook_block = re.search(r"models\.TransportWebhook:\s*\{(.*?)\}", src, re.S)
        topics = re.findall(r'"[\w-]+":\s*"([\w.]+)"', webhook_block.group(1)) if webhook_block else []
        version = re.search(r'func \(e Event\) SubscriptionVersion\(\) string \{\s*return "([^"]+)"', src)
        # The payload struct is the one assigned to the Event field of the response.
        event_structs = list(dict.fromkeys(re.findall(r"Event:\s*models\.(\w+)\{", src)))
        envelope = None
        if not event_structs:
            literals = [c for c in dict.fromkeys(re.findall(r"models\.(\w+)\{", src))
                        if not c.startswith("Eventsub")]
            responses = [c for c in literals if c.endswith("Response")]
            if responses:
                envelope = responses[0]
            event_structs = [c for c in literals if c.endswith("Event")]
        for topic in sorted(set(topics)):
            struct = event_structs[0] if event_structs else None
            if len(event_structs) > 1:
                last = topic.rsplit(".", 1)[-1]
                match = [s for s in event_structs if last[:5].lower() in s.lower()]
                struct = match[0] if match else event_structs[0]
            rows.append({"type": topic, "version": version.group(1) if version else "1",
                         "event_struct": struct, "envelope_struct": envelope,
                         "cli_package": d.name})
    return rows


SAMPLE = [
    (re.compile(r"_login$"), "examplestreamer"),
    (re.compile(r"_name$"), "ExampleStreamer"),
    (re.compile(r"(^|_)id$"), "12826"),
    (re.compile(r"_at$"), "2026-12-15T00:00:00.000000000Z"),
    (re.compile(r"title"), "Example title"),
]


def sample(schema, defs, field=""):
    if "$ref" in schema:
        return sample(defs[schema["$ref"].split("/")[-1]], defs, field)
    if "anyOf" in schema:
        return sample(schema["anyOf"][0], defs, field)
    t = schema.get("type")
    if t == "object":
        return {k: sample(v, defs, k) for k, v in schema["properties"].items()}
    if t == "array":
        return [sample(schema["items"], defs, field)] if schema.get("items") else []
    if t == "integer":
        return 100
    if t == "number":
        return 1.5
    if t == "boolean":
        return False
    if t == "string":
        for pattern, value in SAMPLE:
            if pattern.search(field):
                return value
        return "example"
    return None


METHODS = re.compile(r"http\.Method(\w+):\s*(true|false)")
SCOPES = re.compile(r"http\.Method(\w+):\s*\{([^}]*)\}")
PATH = re.compile(r'Path\(\) string \{\s*return "([^"]+)"')

# Which Helix endpoints manage the thing an event is about.
EVENT_TO_HELIX = [
    ("channel.poll.", ["/polls"]),
    ("channel.prediction.", ["/predictions"]),
    ("channel.channel_points_custom_reward_redemption.", ["/channel_points/custom_rewards/redemptions"]),
    ("channel.channel_points_custom_reward.", ["/channel_points/custom_rewards"]),
    ("channel.goal.", ["/goals"]),
    ("channel.hype_train.", ["/hypetrain/events"]),
    ("channel.raid", ["/raids"]),
    ("channel.ban", ["/moderation/bans", "/moderation/banned"]),
    ("channel.unban", ["/moderation/bans", "/moderation/banned"]),
    ("channel.moderator.", ["/moderation/moderators"]),
    ("channel.shield_mode.", ["/moderation/shield_mode"]),
    ("channel.shoutout.", ["/chat/shoutouts"]),
    ("channel.charity_campaign.", ["/charity/campaigns", "/charity/donations"]),
    ("channel.follow", ["/channels/followers"]),
    ("channel.subscribe", ["/subscriptions"]),
    ("channel.subscription.", ["/subscriptions"]),
    ("stream.", ["/streams"]),
    ("channel.update", ["/channels"]),
    ("user.update", ["/users"]),
    ("drop.entitlement.", ["/entitlements/drops"]),
    ("channel.ad_break.", ["/channels/commercial"]),
    ("channel.cheer", ["/bits/leaderboard"]),
]


def parse_endpoints(mock_dir):
    """Read the Helix endpoints that the CLI's mock API serves, with methods and scopes."""
    endpoints = []
    for f in sorted(mock_dir.rglob("*.go")):
        if f.name.endswith("_test.go") or "_template" in f.parts:
            continue
        src = f.read_text(encoding="utf-8")
        path = PATH.search(src)
        if not path:
            continue
        methods = [m.upper() for m, on in METHODS.findall(src) if on == "true"]
        scopes = {m.upper(): re.findall(r'"([^"]+)"', body) for m, body in SCOPES.findall(src)}
        for method in methods:
            endpoints.append({
                "id": f"twitch.helix.{method.lower()}.{path.group(1).strip('/').replace('/', '.')}",
                "method": method, "path": "/helix" + path.group(1),
                "group": "helix/" + path.group(1).strip("/").split("/")[0],
                "scopes": scopes.get(method, []),
                "source": str(f.relative_to(mock_dir.parent.parent.parent)),
            })
    # The CLI's mock EventSub server documents the subscriptions endpoint separately.
    for method in ("POST", "GET", "DELETE"):
        endpoints.append({
            "id": f"twitch.helix.{method.lower()}.eventsub.subscriptions",
            "method": method, "path": "/helix/eventsub/subscriptions",
            "group": "eventsub/subscriptions", "scopes": [],
            "source": "internal/events/websocket/mock_server/manager.go",
        })
    return endpoints


def helix_for(event_type):
    for prefix, paths in EVENT_TO_HELIX:
        if event_type.startswith(prefix):
            return ["/helix" + p for p in paths]
    return []


def main():
    cli = Path(sys.argv[1]).resolve()
    structs = parse_structs(cli / "internal" / "models")
    rows = parse_event_files(cli / "internal" / "events" / "types")
    commit = subprocess.run(["git", "-C", str(cli), "rev-parse", "HEAD"],
                            capture_output=True, text=True).stdout.strip()

    defs = {name: struct_schema(name, structs) for name in structs}
    index, events = {}, []
    for r in rows:
        key = f"{r['type']}@{r['version']}"
        def_name = "Notification_" + re.sub(r"\W", "_", key)
        if r["envelope_struct"]:
            defs[def_name] = {"$ref": f"#/definitions/{r['envelope_struct']}"}
        else:
            event_ref = {"$ref": f"#/definitions/{r['event_struct']}"} if r["event_struct"] else {}
            defs[def_name] = {
                "type": "object",
                "properties": {
                    "subscription": {"$ref": "#/definitions/EventsubSubscription"},
                    "event": event_ref,
                },
                "required": ["subscription", "event"],
            }
        index[key] = def_name
        events.append({"id": f"twitch.event.{key}", "type": r["type"], "version": r["version"],
                       "event_struct": r["event_struct"], "envelope_struct": r["envelope_struct"],
                       "cli_package": r["cli_package"],
                       "related_endpoint_groups": ["eventsub/subscriptions"],
                       "related_paths": ["/helix/eventsub/subscriptions"] + helix_for(r["type"])})

    schema = {"$schema": "http://json-schema.org/draft-07/schema#", "definitions": defs,
              "x-event-index": index}
    meta = {"source": "https://github.com/twitchdev/twitch-cli", "commit": commit}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "events.schema.json").write_text(json.dumps(schema, indent=2))
    (OUT / "events.json").write_text(json.dumps({"meta": meta, "events": events}, indent=2))
    endpoints = parse_endpoints(cli / "internal" / "mock_api" / "endpoints")
    (OUT / "endpoints.json").write_text(json.dumps({"meta": meta, "endpoints": endpoints}, indent=2))

    ex_dir = OUT / "examples"
    ex_dir.mkdir(exist_ok=True)
    for e in events:
        key = f"{e['type']}@{e['version']}"
        body = sample(defs[index[key]], defs)
        body["subscription"].update({"type": e["type"], "version": e["version"], "status": "enabled",
                                     "transport": {"method": "webhook",
                                                   "callback": "https://example.com/webhooks/twitch"},
                                     "cost": 0})
        body["subscription"]["condition"] = {"broadcaster_user_id": "12826"}
        (ex_dir / f"{key}.json").write_text(json.dumps(body, indent=2) + "\n")
    (ex_dir / "_source.json").write_text(json.dumps(
        {"source": meta["source"], "commit": commit,
         "note": "Generated from the CLI's Go structs with placeholder values"}, indent=2) + "\n")
    print(f"Twitch: {len(events)} subscription types, {len(structs)} Go structs")


if __name__ == "__main__":
    main()
