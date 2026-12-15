"""Agent build test: can a model build a working webhook receiver from these docs?

An automated script gives a Claude model one task: write a receiver that verifies Mux and
Twitch webhooks and answers the Twitch challenge. It runs the task in two conditions:

- no-docs: the task alone
- with-docs: the task plus four pages from this repo, the way a coding agent would get
  them from llms.txt (the two concept pages, the verify guide and the challenge guide).
  The receiver guide holds a complete answer, so it's left out.

The test suite in tests/test_receiver.py then sends each receiver 10 requests and scores
it. The score is the share of requests the receiver handled correctly.

The model's code runs on your machine. It only listens on 127.0.0.1, but read
agent_test/runs/ before you share results, and run this in a container if you prefer.

Usage:
    python agent_test/run_agent_test.py --trials 5
    python agent_test/run_agent_test.py --trials 5 --model claude-sonnet-5-5
"""

import argparse
import json
import os
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path

from anthropic import Anthropic

ROOT = Path(__file__).resolve().parent.parent
RUNS = Path(__file__).resolve().parent / "runs"
DOC_PAGES = [
    "docs/concepts/webhook-security-models.md",
    "docs/concepts/webhook-envelopes.md",
    "docs/guides/verify-webhook-signatures.md",
    "docs/guides/handle-twitch-challenge.md",
]

TASK = """Write a webhook receiver in Python 3 that uses only the standard library.

Requirements:
- One file. Define make_server(port) that returns an http.server server object with
  serve_forever() and shutdown(). Bind to 127.0.0.1. Port 0 means any free port.
- POST /webhooks/mux receives Mux webhooks. POST /webhooks/twitch receives Twitch EventSub
  webhooks over the webhook transport.
- Read the signing secrets from the environment variables MUX_WEBHOOK_SECRET and
  TWITCH_WEBHOOK_SECRET when make_server is called.
- Reject any request that isn't genuine and recent with a 4xx status.
- Handle every message type each platform sends, and respond the way each platform expects.
- Acknowledge genuine events with a 2xx status, including repeats of the same event.

Reply with the complete file in a single ```python code block and nothing else."""


def docs_context():
    parts = []
    for page in DOC_PAGES:
        text = (ROOT / page).read_text(encoding="utf-8")
        parts.append(f"<document path=\"{page}\">\n{text}\n</document>")
    return "Here is the documentation for these platforms:\n\n" + "\n\n".join(parts)


def ask(client, model, with_docs):
    content = (docs_context() + "\n\n" + TASK) if with_docs else TASK
    msg = client.messages.create(model=model, max_tokens=8000,
                                 messages=[{"role": "user", "content": content}])
    text = "".join(b.text for b in msg.content if b.type == "text")
    m = re.search(r"```python\n(.*?)```", text, re.S)
    return (m.group(1) if m else text), msg.usage.input_tokens


def score(receiver_path):
    report = receiver_path.with_name("junit.xml")
    env = {**os.environ, "RECEIVER_MODULE": str(receiver_path)}
    proc = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider",
                           str(ROOT / "tests/test_receiver.py"), f"--junitxml={report}"],
                          cwd=ROOT, env=env, capture_output=True, text=True, timeout=180)
    results = {}
    if report.exists():
        for case in ET.parse(report).getroot().iter("testcase"):
            failed = any(child.tag in ("failure", "error") for child in case)
            results[case.get("name")] = not failed
    if not results:
        results["module_loads"] = False
    return results, proc.stdout[-2000:]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--trials", type=int, default=5)
    parser.add_argument("--model", default="claude-sonnet-5-5")
    args = parser.parse_args()

    client = Anthropic()
    stamp = datetime.now().strftime("%Y%m%d-%H%M")
    summary = {"model": args.model, "run_at": stamp, "trials": args.trials,
               "tests_per_trial": None, "conditions": {}}
    for condition in ("no-docs", "with-docs"):
        trials = []
        for i in range(1, args.trials + 1):
            out_dir = RUNS / stamp / condition / f"trial-{i}"
            out_dir.mkdir(parents=True, exist_ok=True)
            code, input_tokens = ask(client, args.model, condition == "with-docs")
            receiver = out_dir / "agent_receiver.py"
            receiver.write_text(code, encoding="utf-8")
            results, log = score(receiver)
            (out_dir / "pytest.log").write_text(log, encoding="utf-8")
            passed = sum(results.values())
            trials.append({"trial": i, "passed": passed, "total": len(results),
                           "results": results, "input_tokens": input_tokens})
            print(f"{condition} trial {i}: {passed} out of {len(results)} tests passed")
        total = sum(t["total"] for t in trials)
        passed = sum(t["passed"] for t in trials)
        per_test = {}
        for t in trials:
            for name, ok in t["results"].items():
                per_test.setdefault(name, 0)
                per_test[name] += int(ok)
        summary["conditions"][condition] = {
            "passed": passed, "total": total,
            "pass_rate": round(100 * passed / total) if total else 0,
            "perfect_trials": sum(1 for t in trials if t["passed"] == t["total"] and t["total"] > 1),
            "per_test_passes": per_test, "trials": trials,
        }
    out = ROOT / "reports" / "agent-test.json"
    out.write_text(json.dumps(summary, indent=2))
    print()
    for condition, c in summary["conditions"].items():
        print(f"{condition}: {c['passed']} out of {c['total']} tests passed ({c['pass_rate']}%), "
              f"{c['perfect_trials']} out of {args.trials} receivers passed every test")
    print(f"Saved {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
