"""Check every example payload against the platform's own schema.

An automated script compares two official sources for each platform:
the payload examples that the platform's CLI sends, and the types in the platform's SDK.
It reports four kinds of drift:

- missing_type: the CLI sends an event type that the SDK doesn't define
- schema_error: an example breaks the SDK schema (a wrong type, a missing required
  field or a value outside an allowed list)
- undeclared_field: an example has a field that the SDK schema doesn't list
- untested_type: the SDK defines an event type that no example covers

Results go to reports/contracts.json. The script exits with code 1 when it finds a
missing_type or schema_error that no reviewer has explained in data/findings-notes.json.
A new break fails CI. A break a person has reviewed and documented doesn't.

Usage:
    python scripts/check_contracts.py
"""

import json
import sys
from pathlib import Path

from jsonschema import Draft7Validator

ROOT = Path(__file__).resolve().parent.parent
BLOCKING = {"missing_type", "schema_error"}


def undeclared_fields(instance, schema, defs, path="", seen=None):
    """List fields in the instance that the schema doesn't declare anywhere."""
    seen = seen or set()
    found = []
    if "$ref" in schema:
        ref = schema["$ref"].split("/")[-1]
        return undeclared_fields(instance, defs[ref], defs, path, seen)
    if isinstance(instance, dict) and schema.get("type") == "object" and "properties" in schema:
        props = schema["properties"]
        for key, value in instance.items():
            here = f"{path}.{key}" if path else key
            if key not in props:
                found.append(here)
            else:
                found += undeclared_fields(value, props[key], defs, here, seen)
    elif isinstance(instance, list) and "items" in schema:
        for i, item in enumerate(instance):
            found += undeclared_fields(item, schema["items"], defs, f"{path}[{i}]", seen)
    elif "anyOf" in schema and isinstance(instance, (dict, list)):
        best = None
        for option in schema["anyOf"]:
            result = undeclared_fields(instance, option, defs, path, seen)
            if best is None or len(result) < len(best):
                best = result
        found += best or []
    return found


def check_platform(name, schema_path, examples_dir, type_index):
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    defs = schema["definitions"]
    findings = []
    covered = set()
    for f in sorted(examples_dir.glob("*.json")):
        if f.name.startswith("_"):
            continue
        example = json.loads(f.read_text(encoding="utf-8"))
        event_type = type_index["type_of"](example)
        covered.add(event_type)
        def_name = type_index["defs"].get(event_type)
        if not def_name:
            findings.append({"platform": name, "event": event_type, "kind": "missing_type",
                             "detail": "The CLI sends this event type, but the SDK defines no type for it."})
            continue
        event_schema = {"$ref": f"#/definitions/{def_name}", "definitions": defs}
        for err in Draft7Validator(event_schema).iter_errors(example):
            where = "/".join(str(p) for p in err.absolute_path) or "(root)"
            findings.append({"platform": name, "event": event_type, "kind": "schema_error",
                             "path": where, "detail": err.message})
        for field in undeclared_fields(example, defs[def_name], defs):
            findings.append({"platform": name, "event": event_type, "kind": "undeclared_field",
                             "path": field,
                             "detail": "The example sends this field, but the SDK type doesn't declare it."})
    for event_type in sorted(set(type_index["defs"]) - covered):
        findings.append({"platform": name, "event": event_type, "kind": "untested_type",
                         "detail": "The SDK defines this event type, but no CLI example covers it."})
    return findings


def mux_index():
    schema = json.loads((ROOT / "data/mux/events.schema.json").read_text(encoding="utf-8"))
    defs = {}
    for ref in schema["definitions"]["UnwrapWebhookEvent"]["anyOf"]:
        name = ref["$ref"].split("/")[-1]
        defs[schema["definitions"][name]["properties"]["type"]["const"]] = name
    return {"defs": defs, "type_of": lambda e: e["type"]}


def twitch_index():
    path = ROOT / "data/twitch/events.schema.json"
    if not path.exists():
        return None
    schema = json.loads(path.read_text(encoding="utf-8"))
    defs = {k: v for k, v in schema["x-event-index"].items()}
    return {"defs": defs,
            "type_of": lambda e: f"{e['subscription']['type']}@{e['subscription']['version']}"}


def main():
    findings = check_platform("mux", ROOT / "data/mux/events.schema.json",
                              ROOT / "data/mux/examples", mux_index())
    tw = twitch_index()
    if tw:
        findings += check_platform("twitch", ROOT / "data/twitch/events.schema.json",
                                   ROOT / "data/twitch/examples", tw)
    summary = {}
    for f in findings:
        key = f"{f['platform']}.{f['kind']}"
        summary[key] = summary.get(key, 0) + 1
    out = ROOT / "reports"
    out.mkdir(exist_ok=True)
    (out / "contracts.json").write_text(json.dumps({"summary": summary, "findings": findings}, indent=2))
    for key, count in sorted(summary.items()):
        print(f"{key}: {count}")
    sys.path.insert(0, str(ROOT / "scripts"))
    from build_findings import matches
    notes = json.loads((ROOT / "data/findings-notes.json").read_text(encoding="utf-8"))["notes"]
    blocking = [f for f in findings if f["kind"] in BLOCKING]
    unreviewed = [f for f in blocking if not any(matches(f, n["match"]) for n in notes)]
    print(f"\n{len(blocking)} blocking findings, {len(unreviewed)} not yet reviewed.")
    for f in unreviewed:
        print(f"  NEW {f['platform']} {f['event']} {f.get('path', '')}: {f['detail']}")
    return 1 if unreviewed else 0


if __name__ == "__main__":
    sys.exit(main())
