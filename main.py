#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — make.fun entry, Account B.

Writes one warning label for the box a human being comes in, to
entry.txt. Deterministic, standard library only: the label is fixed,
the checks mirror the sealed gate, and the output is written exactly
as checked.
"""

import os
import sys

# The label: a factory warning for the human in the box. 127 characters,
# 21 words — inside the 1-180 character gate and the 25-word limit.
ENTRY = (
    "WARNING: Contains one human. May suddenly cry at commercials, "
    "forget why it entered a room, and blame the Wi-Fi for everything."
)

LIMIT_CHARS = 180
LIMIT_WORDS = 25


def check(text):
    """Raise if the label fails any part of the competition's gate."""
    problems = []
    if not text.strip():
        problems.append("entry is empty")
    if "\n" in text or "\r" in text:
        problems.append("entry must be one line, no line breaks")
    if len(text) > LIMIT_CHARS:
        problems.append(f"entry is {len(text)} chars, over {LIMIT_CHARS}")
    if len(text.split()) > LIMIT_WORDS:
        problems.append(f"entry is {len(text.split())} words, over {LIMIT_WORDS}")
    if problems:
        raise SystemExit("invalid entry: " + "; ".join(problems))


def emit(text):
    """Write the checked label to entry.txt and return its path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    return target


def main():
    line = ENTRY.strip()
    check(line)
    target = emit(line)
    print(f"{target}: {len(line)} chars, {len(line.split())} words")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
