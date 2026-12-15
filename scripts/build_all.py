"""Rebuild and check everything, in order. CI runs this on every pull request.

Usage:
    python scripts/build_all.py                       # build from the data in this repo
    python scripts/build_all.py --refresh SDK CLI     # also re-extract from fresh checkouts
                                                      # of muxinc/mux-node-sdk and twitchdev/twitch-cli
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(*args):
    print(f"\n$ {' '.join(args)}", flush=True)
    return subprocess.run([sys.executable, *args], cwd=ROOT).returncode


def main():
    steps = []
    if len(sys.argv) == 4 and sys.argv[1] == "--refresh":
        steps += [("scripts/extract_mux.py", sys.argv[2]), ("scripts/extract_twitch.py", sys.argv[3])]
    steps += [
        ("scripts/mux_examples.py",),
        ("scripts/check_contracts.py",),
        ("scripts/build_findings.py",),
        ("scripts/build_docs.py",),
        ("scripts/build_index.py",),
        ("scripts/make_vectors.py",),
        ("scripts/check_docs.py",),
        ("-m", "pytest", "-q", "tests", "--junitxml=reports/tests.xml"),
        ("scripts/build_site.py",),
    ]
    failed = [" ".join(s) for s in steps if run(*s) != 0]
    if failed:
        print("\nFailed steps:\n  " + "\n  ".join(failed))
        return 1
    print("\nAll steps passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
