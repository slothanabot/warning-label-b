#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — make.fun entry (Account B).

Writes a single-line warning label for the box of a human being to
entry.txt. Stdlib only; deterministic output.
"""

import os
import sys

# The label: a factory warning for the human inside the box.
# 21 words, 127 chars — wit from recognition, not shock.
LINE = (
    "WARNING: Contains one human. May suddenly cry at commercials, "
    "forget why it entered a room, and blame the Wi-Fi for everything."
)

MAX_CHARS = 180
MAX_WORDS = 25


def main() -> int:
    line = LINE.strip()

    # Verify step: the gate is 1-180 chars, at most 25 words, one line.
    if not line:
        raise SystemExit("entry is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    if len(line.split()) > MAX_WORDS:
        raise SystemExit(f"entry is {len(line.split())} words, over the {MAX_WORDS} limit")

    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)

    print(f"wrote {path}: {len(line)} chars, {len(line.split())} words")
    return 0


if __name__ == "__main__":
    sys.exit(main())
