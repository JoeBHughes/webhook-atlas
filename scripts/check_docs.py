"""Check every page in docs/ before it ships.

An automated script runs these checks in CI:

1. Front matter: every page follows docs/_model/frontmatter.schema.json.
2. IDs: every ID is unique, and every ID in `related` points to a real page.
3. Links: every relative Markdown link points to a file that exists.
4. Snippets: every code block tagged `<!-- snippet: ... -->` matches its file exactly.
5. Freshness: written pages verified more than 90 days ago get a warning.

Errors fail the build. Warnings don't. Results also go to reports/docs-check.json for
the health dashboard.

Usage:
    python scripts/check_docs.py
"""

import ast
import json
import re
import sys
from datetime import date
from pathlib import Path

import yaml
from jsonschema import Draft7Validator

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
STALE_DAYS = 90
SNIPPET = re.compile(r"<!-- snippet: (?P<spec>[^ ]+) -->\n```[a-z]*\n(?P<code>.*?)\n```", re.S)
LINK = re.compile(r"\]\((?!https?://|mailto:|#)([^)#\s]+)(#[^)]*)?\)")


def read_page(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return None, text
    end = text.index("\n---\n", 4)
    return yaml.safe_load(text[4:end]), text[end + 5:]


def snippet_source(spec):
    path, _, name = spec.partition("#")
    src = (ROOT / path).read_text(encoding="utf-8")
    if not name:
        return src.rstrip()
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name == name:
            lines = src.splitlines()[node.lineno - 1:node.end_lineno]
            indent = len(lines[0]) - len(lines[0].lstrip())
            return "\n".join(line[indent:] for line in lines)
    raise KeyError(f"{name} not found in {path}")


def pages():
    return sorted(p for p in DOCS.rglob("*.md") if "_templates" not in p.parts)


def main():
    validator = Draft7Validator(json.loads((DOCS / "_model/frontmatter.schema.json").read_text()))
    errors, warnings, meta = [], [], {}

    for path in pages():
        rel = str(path.relative_to(ROOT))
        fm, body = read_page(path)
        if fm is None:
            errors.append((rel, "front matter", "The page has no front matter."))
            continue
        fm = {k: (v.isoformat() if isinstance(v, date) else v) for k, v in fm.items()}
        for err in validator.iter_errors(fm):
            where = "/".join(str(p) for p in err.absolute_path) or "page"
            errors.append((rel, "front matter", f"{where}: {err.message}"))
        if fm.get("id") in meta:
            errors.append((rel, "id", f"Duplicate ID {fm['id']}, also in {meta[fm['id']]['path']}"))
        meta[fm.get("id")] = {**fm, "path": rel}

        for m in LINK.finditer(body):
            target = (path.parent / m.group(1)).resolve()
            if not target.exists():
                errors.append((rel, "link", f"Broken link: {m.group(1)}"))

        for m in SNIPPET.finditer(body):
            try:
                expected = snippet_source(m.group("spec"))
            except (FileNotFoundError, KeyError) as e:
                errors.append((rel, "snippet", str(e)))
                continue
            if m.group("code").rstrip() != expected.rstrip():
                errors.append((rel, "snippet", f"Code block differs from {m.group('spec')}"))

        verified = fm.get("last_verified")
        if verified and not fm.get("generated"):
            age = (date.today() - date.fromisoformat(str(verified))).days
            if age > STALE_DAYS:
                warnings.append((rel, "freshness", f"Last verified {age} days ago"))

    for page_id, fm in meta.items():
        for rel_id in fm.get("related", []) or []:
            if rel_id not in meta:
                errors.append((fm["path"], "related", f"Unknown related ID: {rel_id}"))

    report = {
        "pages": len(meta),
        "errors": [{"page": p, "check": c, "detail": d} for p, c, d in errors],
        "warnings": [{"page": p, "check": c, "detail": d} for p, c, d in warnings],
        "snippet_blocks": sum(len(SNIPPET.findall(read_page(p)[1])) for p in pages()),
    }
    (ROOT / "reports").mkdir(exist_ok=True)
    (ROOT / "reports/docs-check.json").write_text(json.dumps(report, indent=2))
    for p, c, d in errors:
        print(f"ERROR {p} [{c}] {d}")
    for p, c, d in warnings:
        print(f"WARN  {p} [{c}] {d}")
    print(f"Checked {len(meta)} pages and {report['snippet_blocks']} snippet blocks: "
          f"{len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
