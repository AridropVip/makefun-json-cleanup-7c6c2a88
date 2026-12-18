"""Deterministic make.fun entry: writes one fixed Node.js program to /output/entry.txt.

No dependencies, network, randomness, or secrets. For local testing only,
falls back to ./output/entry.txt beside this file when /output is absent.
"""

from pathlib import Path

TEXT = 'const fs = require("node:fs");\n\nconst records = JSON.parse(fs.readFileSync(0, "utf8"));\nconst firstById = new Map();\nfor (const record of records) {\n  if (!firstById.has(record.id)) firstById.set(record.id, record);\n}\n// Compare without subtracting, so large safe-integer ids stay exact.\nconst sorted = [...firstById.values()].sort(\n  (a, b) => (a.id > b.id) - (a.id < b.id)\n);\nprocess.stdout.write(JSON.stringify(sorted));\n'


def main() -> None:
    output_dir = Path("/output")
    if not output_dir.is_dir():
        output_dir = Path(__file__).resolve().parent / "output"
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
