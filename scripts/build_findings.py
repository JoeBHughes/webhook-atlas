"""Write docs/reference/contract-findings.md from the contract check and the reviewer's notes.

The contract check (scripts/check_contracts.py) finds the differences. A human reviewer
explains them in data/findings-notes.json. This script joins the two, so the page always
shows current counts next to reviewed explanations.

Usage:
    python scripts/build_findings.py
"""

import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def matches(finding, match):
    for key, value in match.items():
        if key == "event_prefix" and not finding["event"].startswith(value):
            return False
        if key == "path_suffix" and not finding.get("path", "").endswith(tuple(value)):
            return False
        if key == "event_in" and finding["event"] not in value:
            return False
        if key not in ("event_prefix", "path_suffix", "event_in") and finding.get(key) != value:
            return False
    return True


def main():
    report = json.loads((ROOT / "reports/contracts.json").read_text(encoding="utf-8"))
    notes = json.loads((ROOT / "data/findings-notes.json").read_text(encoding="utf-8"))["notes"]
    mux = json.loads((ROOT / "data/mux/events.json").read_text(encoding="utf-8"))["meta"]
    findings = report["findings"]

    counts = {}
    for f in findings:
        counts.setdefault(f["platform"], {}).setdefault(f["kind"], 0)
        counts[f["platform"]][f["kind"]] += 1

    lines = ["---", "id: reference.contract-findings", "title: Contract check results",
             "doc_type: reference", "platform: cross-platform", "audience:", "  - partner-engineer",
             "  - platform-engineer", "lifecycle: current", "owner: docs-platform",
             f"last_verified: {date.today().isoformat()}", "generated: true",
             "source: https://github.com/muxinc/mux-node-sdk",
             "related:", "  - concept.webhook-envelopes", "  - contributing.content-model",
             "summary: Where each platform's official CLI examples and official SDK types disagree, and what that means for your code.",
             "---", "",
             "# Contract check results", "",
             "Every build compares two official sources for each platform: the example events its CLI sends and "
             "the types in its SDK. When they disagree, a partner who tests with one and codes against the other "
             "can ship a bug. This page lists every difference the check found, with a reviewer's note on each.", "",
             f"Mux sources: `muxinc/mux-node-sdk` at `{mux['commit'][:7]}` and `muxinc/cli` at `0352a3d`.", "",
             "## Summary", "",
             "| Platform | Breaks the SDK type | Fields the SDK doesn't declare | SDK types with no CLI example |",
             "|---|---|---|---|"]
    for platform in ("mux", "twitch"):
        c = counts.get(platform, {})
        lines.append(f"| {platform.capitalize()} | {c.get('schema_error', 0) + c.get('missing_type', 0)} | "
                     f"{c.get('undeclared_field', 0)} | {c.get('untested_type', 0)} |")
    lines += ["", "The Twitch row is empty by design. Twitch publishes no EventSub schema, so the Twitch pages "
              "use the Twitch CLI's Go structs as both the schema and the examples. There's nothing independent "
              "to compare.", ""]

    used = set()
    for note in notes:
        hits = [f for f in findings if id(f) not in used and matches(f, note["match"])]
        if not hits:
            continue
        used.update(id(h) for h in hits)
        events = sorted({h["event"] for h in hits})
        lines += [f"## {note['title']}", "",
                  f"{len(hits)} {'finding' if len(hits) == 1 else 'findings'} across {len(events)} event "
                  f"{'type' if len(events) == 1 else 'types'}.", "",
                  note["finding"], "", "Evidence:", ""]
        lines += [f"- {e}" for e in note["evidence"]]
        lines += ["", f"What it means for your code: {note['impact']}", "",
                  f"What the docs do about it: {note['docs_action']}", ""]
        if len(events) <= 12:
            lines += ["Event types: " + ", ".join(f"`{e}`" for e in events), ""]

    rest = [f for f in findings if id(f) not in used]
    if rest:
        lines += ["## Other findings", "", "These haven't been reviewed yet.", "",
                  "| Platform | Event | Kind | Field |", "|---|---|---|---|"]
        lines += [f"| {f['platform']} | `{f['event']}` | {f['kind']} | `{f.get('path', '')}` |" for f in rest]
        lines.append("")

    out = ROOT / "docs/reference"
    out.mkdir(parents=True, exist_ok=True)
    (out / "contract-findings.md").write_text("\n".join(lines))
    print(f"Wrote contract findings: {len(findings)} findings, {len(rest)} without a reviewer's note")


if __name__ == "__main__":
    main()
