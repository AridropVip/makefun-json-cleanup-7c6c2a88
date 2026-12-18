"""Entry: a Node.js program that keeps the first record per id, then sorts by id."""

import os

ENTRY = """// First record per id wins; later duplicates are dropped untouched.
const fs = require('fs');
const rows = JSON.parse(fs.readFileSync(0, 'utf8'));
const first = new Map();
for (const row of rows) {
  if (!first.has(row.id)) first.set(row.id, row);
}
const kept = [...first.values()];
kept.sort((a, b) => (a.id > b.id) - (a.id < b.id));
process.stdout.write(JSON.stringify(kept));
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
