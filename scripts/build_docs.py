"""Generate the reference pages from the extracted data.

An automated script writes three kinds of reference pages:

- docs/events/<platform>/<event>.md: one page per webhook event type
- docs/endpoints/<platform>/<group>.md: one page per group of endpoints
- docs/assets/mux-playback-urls.md: the playback asset URLs Mux serves

Every generated page carries `generated: true` in its front matter. Writers don't edit
these pages. They change the data or this script, and CI rebuilds the pages.

Usage:
    python scripts/build_docs.py
"""

import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
TODAY = date.today().isoformat()
OWNER = "docs-platform"


def a_or_an(noun):
    return ("an " if noun[0] in "aeiou" else "a ") + noun


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def slug(text):
    return re.sub(r"[^a-z0-9.@_-]+", "-", text.lower()).strip("-")


def front_matter(fields):
    lines = ["---"]
    for key, value in fields.items():
        if isinstance(value, list):
            lines.append(f"{key}:")
            lines += [f"  - {v}" for v in value] if value else []
            if not value:
                lines[-1] = f"{key}: []"
        elif isinstance(value, bool):
            lines.append(f"{key}: {'true' if value else 'false'}")
        else:
            text = str(value)
            if any(c in text for c in ":#'\"") or text != text.strip() or re.fullmatch(r"[\d.]+", text):
                text = json.dumps(text)
            lines.append(f"{key}: {text}")
    lines.append("---")
    return "\n".join(lines) + "\n\n"


def type_label(schema, defs):
    if "$ref" in schema:
        return schema["$ref"].split("/")[-1].split(".")[-1]
    if "const" in schema:
        return f"`{schema['const']}`"
    if "enum" in schema:
        return " or ".join(f"`{v}`" for v in schema["enum"][:8]) + (" …" if len(schema["enum"]) > 8 else "")
    if "anyOf" in schema:
        return " or ".join(type_label(s, defs) for s in schema["anyOf"])
    t = schema.get("type")
    if t == "array":
        return f"array of {type_label(schema.get('items', {}), defs)}"
    if isinstance(t, list):
        return " or ".join(t)
    return t or "any"


def resolve(schema, defs):
    while "$ref" in schema:
        schema = defs[schema["$ref"].split("/")[-1]]
    return schema


def field_table(schema, defs, prefix="", depth=0, max_depth=1):
    schema = resolve(schema, defs)
    rows = []
    props = schema.get("properties", {})
    required = set(schema.get("required", []))
    for name, sub in props.items():
        desc = (sub.get("description") or resolve(sub, defs).get("description") or "").replace("\n", " ")
        desc = desc.replace("|", "\\|")
        rows.append(f"| `{prefix}{name}` | {type_label(sub, defs)} | "
                    f"{'Yes' if name in required else 'No'} | {desc} |")
        inner = resolve(sub, defs)
        if inner.get("type") == "array":
            inner = resolve(inner.get("items", {}), defs)
        if depth < max_depth and inner.get("type") == "object" and inner.get("properties"):
            rows += field_table(inner, defs, f"{prefix}{name}.", depth + 1, max_depth)
    return rows


def findings_for(platform, event_key):
    report = ROOT / "reports" / "contracts.json"
    if not report.exists():
        return []
    return [f for f in json.loads(report.read_text())["findings"]
            if f["platform"] == platform and f["event"] == event_key
            and f["kind"] in ("schema_error", "missing_type", "undeclared_field")]


def findings_section(findings):
    if not findings:
        return ""
    out = ["## Differences between official sources", "",
           "The contract check found these differences between the platform's CLI example and its SDK type. "
           "See [Contract check results](../../reference/contract-findings.md).", "",
           "| Kind | Field | Detail |", "|---|---|---|"]
    for f in findings:
        out.append(f"| {f['kind']} | `{f.get('path', '')}` | {f['detail']} |")
    return "\n".join(out) + "\n\n"


def mux_events(endpoints_by_group):
    data = load("data/mux/events.json")
    schema = load("data/mux/events.schema.json")
    defs = schema["definitions"]
    examples = ROOT / "data/mux/examples"
    out = DOCS / "events" / "mux"
    out.mkdir(parents=True, exist_ok=True)
    for e in data["events"]:
        ev = defs[e["sdk_type"]]
        ex = examples / f"{e['type']}.json"
        related = [f"mux.endpoints.{g.replace('/', '.')}" for g in e["related_endpoint_groups"]]
        related += ["guide.verify-webhook-signatures", "concept.webhook-envelopes"]
        if e["type"] == "video.asset.ready":
            related.append("guide.publish-when-asset-ready")
        fm = front_matter({
            "id": e["id"], "title": e["type"], "doc_type": "event", "platform": "mux",
            "audience": ["partner-engineer"], "api_version": "v1", "lifecycle": "current",
            "owner": OWNER, "last_verified": TODAY, "generated": True,
            "source": f"{data['meta']['source']}/blob/{data['meta']['commit']}/src/resources/webhooks/webhooks.ts",
            "related": related,
            "summary": f"Mux webhook event about {a_or_an(e['object'].replace('-', ' '))}.",
        })
        body = [f"# {e['type']}", "",
                f"Mux sends this event about {a_or_an(e['object'].replace('-', ' '))}. "
                f"The `data` field holds a `{e['data_type']}` object. "
                f"The SDK type is `{e['sdk_type']}`.", "",
                "## Envelope", "",
                "Every Mux event shares one envelope. See [Webhook envelopes](../../concepts/webhook-envelopes.md).", "",
                "| Field | Type | Required | Description |", "|---|---|---|---|"]
        body += [r for r in field_table(ev, defs, max_depth=0) if not r.startswith("| `data`")]
        body += ["", "## Payload: `data`", "",
                 "| Field | Type | Required | Description |", "|---|---|---|---|"]
        body += field_table(ev["properties"]["data"], defs, "data.") or ["| (none) | | | |"]
        if ex.exists():
            body += ["", "## Example", "",
                     "This example is the payload the Mux CLI sends for `mux webhooks trigger`, "
                     "with fixed IDs. See `data/mux/examples/`.", "",
                     "```json", ex.read_text(encoding="utf-8").strip(), "```"]
        else:
            body += ["", "## Example", "",
                     "The Mux CLI can't send this event type, so there's no tested example. "
                     "See [Contract check results](../../reference/contract-findings.md)."]
        body += ["", findings_section(findings_for("mux", e["type"])).rstrip(), "",
                 "## Related", ""]
        for g in e["related_endpoint_groups"]:
            body.append(f"- [{g} endpoints](../../endpoints/mux/{slug(g.replace('/', '-'))}.md)")
        body.append("- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)")
        if e["type"] == "video.asset.ready":
            body.append("- [Publish a video when its asset is ready](../../guides/publish-when-asset-ready.md)")
        (out / f"{e['type']}.md").write_text(fm + "\n".join(body).replace("\n\n\n", "\n\n") + "\n")
    return len(data["events"])


def twitch_events():
    data = load("data/twitch/events.json")
    schema = load("data/twitch/events.schema.json")
    defs = schema["definitions"]
    out = DOCS / "events" / "twitch"
    out.mkdir(parents=True, exist_ok=True)
    for e in data["events"]:
        key = f"{e['type']}@{e['version']}"
        note = schema["x-event-index"][key]
        payload = e["event_struct"]
        related = ["twitch.endpoints.eventsub.subscriptions", "guide.verify-webhook-signatures",
                   "guide.handle-twitch-challenge", "concept.webhook-envelopes"]
        fm = front_matter({
            "id": e["id"], "title": f"{e['type']} (version {e['version']})", "doc_type": "event",
            "platform": "twitch", "audience": ["partner-engineer"], "api_version": e["version"],
            "lifecycle": "current", "owner": OWNER, "last_verified": TODAY, "generated": True,
            "source": f"{data['meta']['source']}/tree/{data['meta']['commit']}/internal/events/types/{e['cli_package']}",
            "related": related,
            "summary": f"Twitch EventSub subscription type {e['type']}, version {e['version']}.",
        })
        body = [f"# {e['type']} (version {e['version']})", "",
                f"Twitch sends this EventSub notification to subscriptions of type `{e['type']}`, "
                f"version `{e['version']}`. The payload shape comes from the `{payload}` struct in the "
                "official Twitch CLI, since Twitch publishes no machine-readable EventSub schema.", ""]
        if e.get("envelope_struct"):
            body += [f"This type uses its own envelope, `{e['envelope_struct']}`, instead of the usual "
                     "`subscription` and `event` pair.", ""]
        body += ["## Payload: `event`", "", "| Field | Type | Required | Description |", "|---|---|---|---|"]
        if payload and payload in defs:
            body += field_table({"$ref": f"#/definitions/{payload}"}, defs, "event.")
        body += ["", "Field descriptions aren't in the CLI source. Check the Twitch EventSub reference for meanings.",
                 "", "## Example", "",
                 "Generated from the CLI's Go structs with placeholder values. See `data/twitch/examples/`.", "",
                 "```json", (ROOT / f"data/twitch/examples/{key}.json").read_text().strip(), "```", "",
                 "## Related", "",
                 "- [Manage EventSub subscriptions](../../endpoints/twitch/eventsub-subscriptions.md)",
                 "- [Verify a webhook signature](../../guides/verify-webhook-signatures.md)",
                 "- [Answer the Twitch verification challenge](../../guides/handle-twitch-challenge.md)"]
        for p in e["related_paths"][1:]:
            group = "helix-" + p.split("/")[2]
            body.append(f"- [Helix `{p}`](../../endpoints/twitch/{group}.md)")
        (out / f"{key}.md").write_text(fm + "\n".join(body) + "\n")
    return len(data["events"])


def endpoint_pages(platform, endpoints, source):
    out = DOCS / "endpoints" / platform
    out.mkdir(parents=True, exist_ok=True)
    groups = {}
    for ep in endpoints:
        groups.setdefault(ep["group"], []).append(ep)
    for group, eps in groups.items():
        name = slug(group.replace("/", "-"))
        fm = front_matter({
            "id": f"{platform}.endpoints.{group.replace('/', '.')}", "title": f"{group} endpoints",
            "doc_type": "endpoint", "platform": platform, "audience": ["partner-engineer"],
            "api_version": "v1" if platform == "mux" else "helix", "lifecycle": "current",
            "owner": OWNER, "last_verified": TODAY, "generated": True, "source": source,
            "related": [f"guide.verify-webhook-signatures"],
            "summary": f"{len(eps)} {platform.capitalize()} {'operation' if len(eps) == 1 else 'operations'} in {group}.",
        })
        if platform == "mux":
            rows = ["| Method | Path | SDK call | Returns |", "|---|---|---|---|"]
            rows += [f"| {e['method']} | `{e['path']}` | `{e['sdk_call']}` | {e['returns'] or ''} |" for e in eps]
            intro = "Generated from the `api.md` files in Mux's official Node SDK."
        else:
            rows = ["| Method | Path | Scopes |", "|---|---|---|"]
            rows += [f"| {e['method']} | `{e['path']}` | {', '.join(f'`{s}`' for s in e['scopes']) or 'none listed'} |"
                     for e in eps]
            intro = "Generated from the mock API in the official Twitch CLI."
        (out / f"{name}.md").write_text(fm + "\n".join([f"# {group} endpoints", "", intro, "", *rows]) + "\n")
    return len(groups)


def mux_assets():
    eps = [e for e in load("data/mux/endpoints.json")["endpoints"] if e["group"] == "playback"]
    fm = front_matter({
        "id": "mux.assets.playback-urls", "title": "Mux playback asset URLs", "doc_type": "asset",
        "platform": "mux", "audience": ["partner-engineer"], "api_version": "v1", "lifecycle": "current",
        "owner": OWNER, "last_verified": TODAY, "generated": True,
        "source": "https://github.com/muxinc/mux-node-sdk/blob/main/src/resources/video/api.md",
        "related": ["mux.event.video.asset.ready", "guide.publish-when-asset-ready"],
        "summary": "The files Mux serves for each playback ID: stream, thumbnails, storyboards, captions.",
    })
    rows = ["| Asset | Path | SDK call |", "|---|---|---|"]
    for e in eps:
        rows.append(f"| {e['sdk_call'].split('(')[0].split('.')[-1]} | `{e['path']}` | `{e['sdk_call']}` |")
    body = ["# Mux playback asset URLs", "",
            "Once an asset is ready, each playback ID gives you a set of files: the HLS stream, "
            "thumbnails, animated previews, storyboards and text tracks. "
            "The paths below are relative to the playback host, and the SDK calls fetch them for you.", "",
            *rows, "",
            "Get the playback ID from `data.playback_ids` in the "
            "[`video.asset.ready`](../events/mux/video.asset.ready.md) event."]
    (DOCS / "assets").mkdir(parents=True, exist_ok=True)
    (DOCS / "assets" / "mux-playback-urls.md").write_text(fm + "\n".join(body) + "\n")


def main():
    mux_ep = load("data/mux/endpoints.json")
    tw_ep = load("data/twitch/endpoints.json")
    n1 = mux_events(None)
    n2 = twitch_events()
    g1 = endpoint_pages("mux", [e for e in mux_ep["endpoints"] if e["group"] != "playback"],
                        f"{mux_ep['meta']['source']}/blob/{mux_ep['meta']['commit']}/api.md")
    g2 = endpoint_pages("twitch", tw_ep["endpoints"],
                        f"{tw_ep['meta']['source']}/tree/{tw_ep['meta']['commit']}/internal/mock_api")
    mux_assets()
    print(f"Generated {n1} Mux and {n2} Twitch event pages, {g1 + g2} endpoint pages, 1 asset page")


if __name__ == "__main__":
    main()
