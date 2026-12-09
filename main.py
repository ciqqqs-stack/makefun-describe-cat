#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes one line describing the cat to /output/entry.txt.
Gate: UTF-8 text, 1 to 200 characters, one line.
"""

import os

ENTRY = (
    "Orange, round, and permanently unimpressed: he sleeps on my laptop "
    "during deadlines, knocks glasses off tables for sport, and purrs "
    "only when the fridge opens."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate check: one line, 1 to 200 characters.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
    print(f"Character count: {len(ENTRY)} (limit 200) — within gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read back and assert the file is byte-identical to ENTRY.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY byte-for-byte"
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
