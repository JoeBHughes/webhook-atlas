"""Build data/mux/events.schema.json from the Mux Node SDK's webhook types.

The SDK's webhooks.ts mixes a class (which imports other SDK modules) with plain type
declarations. An automated script copies only the type declarations into a temporary
file, then runs ts-json-schema-generator on it. Nothing from the SDK is executed.

Usage:
    python scripts/build_mux_schema.py path/to/mux-node-sdk
Needs Node.js. npx downloads ts-json-schema-generator on first use.
"""

import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    sdk = Path(sys.argv[1]).resolve()
    src = (sdk / "src/resources/webhooks/webhooks.ts").read_text(encoding="utf-8")
    start = src.index("export interface BaseWebhookEvent")
    end = src.index("export declare namespace Webhooks")
    with tempfile.TemporaryDirectory() as tmp:
        types = Path(tmp) / "muxevents.ts"
        types.write_text(src[start:end], encoding="utf-8")
        (Path(tmp) / "tsconfig.json").write_text(
            '{"compilerOptions":{"strict":true,"target":"es2020","skipLibCheck":true}}')
        out = ROOT / "data/mux/events.schema.json"
        subprocess.run(["npx", "--yes", "ts-json-schema-generator@2", "--path", str(types),
                        "--type", "UnwrapWebhookEvent", "--tsconfig", str(Path(tmp) / "tsconfig.json"),
                        "--no-type-check", "--additional-properties", "-o", str(out)], check=True)
    print(f"Wrote {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
