"""Build the start page and the machine-readable indexes.

An automated script reads the front matter of every page and writes:

- docs/index.md: the start page, grouped by page type
- index.json: every page with its ID, type, platform, summary, path and related IDs,
  plus the event-to-endpoint graph, for search tools and agents
- llms.txt: a plain-text map of the docs for AI agents, following the llms.txt format

Usage:
    python scripts/build_index.py
"""

import json
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SITE = "https://joebhughes.github.io/webhook-atlas"


def read_pages():
    out = []
    for path in sorted(DOCS.rglob("*.md")):
        if "_templates" in path.parts or path.name == "index.md":
            continue
        text = path.read_text(encoding="utf-8")
        fm = yaml.safe_load(text[4:text.index("\n---\n", 4)])
        fm["path"] = str(path.relative_to(DOCS))
        out.append(fm)
    return out


def link(p, base="docs"):
    return f"[{p['title']}]({p['path']})"


def main():
    pages = read_pages()
    by_type = {}
    for p in pages:
        if p.get("lifecycle") != "draft":
            by_type.setdefault(p["doc_type"], []).append(p)

    mux_events = [p for p in by_type.get("event", []) if p["platform"] == "mux"]
    tw_events = [p for p in by_type.get("event", []) if p["platform"] == "twitch"]
    lines = ["---", "id: index.home", "title: Webhook Atlas", "doc_type: index",
             "platform: cross-platform", "audience:", "  - partner-engineer", "lifecycle: current",
             "owner: docs-platform", f"last_verified: {date.today().isoformat()}", "generated: true",
             "source: https://github.com/JoeBHughes/webhook-atlas", "related: []",
             "summary: Start page for the Mux and Twitch webhook docs, from guides to the full event reference.",
             "---", "", "# Webhook Atlas", "",
             f"Developer docs for receiving webhooks from two media platforms, Mux and Twitch. "
             f"The reference covers {len(mux_events)} Mux event types, {len(tw_events)} Twitch EventSub "
             f"subscription types and {sum(1 for p in by_type.get('endpoint', []))} groups of API endpoints, "
             "all generated from each platform's official SDK or CLI.", "",
             "## Start here", ""]
    concepts = {p["id"]: p for p in by_type.get("concept", [])}
    if "concept.what-is-a-webhook" in concepts:
        c = concepts["concept.what-is-a-webhook"]
        lines += [f"New to webhooks? Read {link(c)} first.", ""]
    order = ["guide.verify-webhook-signatures", "guide.build-a-webhook-receiver",
             "guide.handle-twitch-challenge", "guide.subscribe-to-twitch-events",
             "guide.publish-when-asset-ready", "guide.test-webhooks-locally"]
    guides = {p["id"]: p for p in by_type.get("how-to", [])}
    lines += [f"- {link(guides[i])}: {guides[i]['summary']}" for i in order if i in guides]
    lines += ["", "## Concepts", ""]
    lines += [f"- {link(p)}: {p['summary']}" for p in by_type.get("concept", [])]
    lines += ["", "## Troubleshooting", ""]
    lines += [f"- {link(p)}: {p['summary']}" for p in by_type.get("error", [])]
    lines += ["", "## Reference", ""]
    lines += [f"- {link(p)}: {p['summary']}" for p in by_type.get("reference", []) + by_type.get("asset", [])]
    lines += ["", "## Events", "", "### Mux", ""]
    groups = {}
    for p in mux_events:
        groups.setdefault(".".join(p["title"].split(".")[:2]), []).append(p)
    for g, ps in groups.items():
        lines.append(f"- `{g}`: " + ", ".join(f"[{p['title'][len(g) + 1:]}]({p['path']})" for p in ps))
    lines += ["", "### Twitch", ""]
    lines += [f"- [{p['title']}]({p['path']})" for p in tw_events]
    lines += ["", "## Endpoints", ""]
    for platform in ("mux", "twitch"):
        eps = [p for p in by_type.get("endpoint", []) if p["platform"] == platform]
        lines.append(f"- {platform.capitalize()}: " + ", ".join(f"[{p['title'].replace(' endpoints', '')}]({p['path']})" for p in eps))
    lines += ["", "## Contributing", ""]
    lines += [f"- {link(p)}: {p['summary']}" for p in by_type.get("contributing", [])]
    (DOCS / "index.md").write_text("\n".join(lines) + "\n")

    # index.json: pages plus the graph of related IDs
    graph = []
    for src in ("mux", "twitch"):
        for e in json.loads((ROOT / f"data/{src}/events.json").read_text())["events"]:
            graph.append({"event": e["id"], "endpoint_groups": e["related_endpoint_groups"],
                          "paths": e.get("related_paths", [])})
    index = {
        "generated": date.today().isoformat(),
        "pages": [{k: p.get(k) for k in ("id", "title", "doc_type", "platform", "audience", "summary",
                                          "related", "lifecycle", "last_verified", "path")}
                  for p in pages],
        "event_endpoint_graph": graph,
    }
    for p in index["pages"]:
        p["last_verified"] = str(p["last_verified"])
        p["url"] = f"{SITE}/{p['path'].replace('.md', '.html')}"
        p["markdown"] = f"{SITE}/{p['path']}"
    (ROOT / "index.json").write_text(json.dumps(index, indent=2))

    # llms.txt
    llms = ["# Webhook Atlas", "",
            "> Developer docs for receiving webhooks from Mux and Twitch: signature verification, "
            "verification challenges, event payloads and the endpoints that manage each object. "
            "Every page has a Markdown version at the same path with a .md extension.", "",
            "Code on these pages runs in CI against signature test vectors. Event payload pages are "
            "generated from Mux's official Node SDK and the official Twitch CLI.", "", "## Guides", ""]
    llms += [f"- [{guides[i]['title']}]({SITE}/{guides[i]['path']}): {guides[i]['summary']}"
             for i in order if i in guides]
    llms += ["", "## Concepts and troubleshooting", ""]
    llms += [f"- [{p['title']}]({SITE}/{p['path']}): {p['summary']}"
             for p in by_type.get("concept", []) + by_type.get("error", []) + by_type.get("reference", [])]
    llms += ["", "## Reference", "",
             f"- [Full index of all {len(pages)} pages]({SITE}/index.json): IDs, summaries, paths and the event-to-endpoint graph",
             f"- [Mux event schema]({SITE}/data/mux/events.schema.json): JSON Schema for {len(mux_events)} event types",
             f"- [Twitch event schema]({SITE}/data/twitch/events.schema.json): JSON Schema for {len(tw_events)} subscription types",
             "", "## Optional", ""]
    llms += [f"- [{p['title']}]({SITE}/{p['path']})" for p in mux_events if p["title"].startswith("video.")]
    llms += [f"- [{p['title']}]({SITE}/{p['path']})" for p in tw_events]
    (ROOT / "llms.txt").write_text("\n".join(llms) + "\n")
    print(f"Indexed {len(pages)} pages")


if __name__ == "__main__":
    main()
