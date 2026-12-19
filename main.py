#!/usr/bin/env python3
"""Write the Node.js JSON-cleanup program to /output/entry.txt."""

import os

NODE_PROGRAM = """\
const fs = require("node:fs");

// Read the whole input: a JSON array of records, each with an id.
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass, keeping the first record seen for each id; later
// duplicates are dropped. Records are kept untouched, so every
// field and its order survive exactly as parsed.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Sort survivors by ascending numeric id (negatives included).
// Compare instead of subtracting: the difference of two safe
// integers can exceed 2^53, while comparisons stay exact.
const cleaned = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id)
);
process.stdout.write(JSON.stringify(cleaned));
"""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(NODE_PROGRAM)
    except OSError:
        # Local fallback when /output is not writable.
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(NODE_PROGRAM)


if __name__ == "__main__":
    main()
