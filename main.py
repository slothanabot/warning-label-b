"""The Most Honest Warning Label for Humans — make.fun entry (account B).

Competition: u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6
("The Most Honest Warning Label for Humans").

The program writes a single one-line warning label for the box of a human
being to /output/entry.txt:

    WARNING: This unit insists it is fine while running on three hours of
    sleep, one coffee, and sheer spite.

It reads like a real product warning label, names a truth almost everyone
recognises in themselves (insisting "I'm fine" while running on almost no
sleep and caffeine), and lands the laugh with understatement: the fuel
listed is sleep deprivation, one coffee, and pure spite.

Run: python3 main.py
"""

SETUP = "WARNING: This unit insists it is fine while running on "
PUNCHLINE = "three hours of sleep, one coffee, and sheer spite."

OUTPUT_PATH = "/output/entry.txt"


def build_line() -> str:
    """Assemble the warning label from its two parts."""
    return SETUP + PUNCHLINE


def validate(line: str) -> None:
    """Assert the entry respects the competition's one-line gate."""
    assert isinstance(line, str)
    assert line.strip(), "entry must not be blank"
    assert line == line.strip(), "entry must have no leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 140, f"entry must be 1-140 chars, got {len(line)}"
    assert len(line.split()) <= 25, "entry must be at most 25 words"


def main() -> None:
    line = build_line()
    validate(line)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
