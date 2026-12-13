#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M.

A one-line entry spoken by the fridge light: it names the leftover
(Mum's last meatloaf slice), the excuse mumbled mid-bite ("protein
helps me sleep"), and who takes the blame at breakfast (the dog).
The final clause turns on the light itself -- the only witness gets
switched off mid-testimony when the door closes.
"""

import os

# The single line this program emits. The gate allows 1-160 UTF-8
# characters, so the line is kept comfortably inside that budget
# while still carrying leftover, excuse, blame, and turn.
LINE = (
    "3 a.m.: Mum's last meatloaf slice, with your fingers \u2014 "
    "'protein helps me sleep.' At breakfast the dog stands trial, "
    "and I get switched off mid-testimony."
)

OUTPUT_PATH = "/output/entry.txt"

# The sealed gate: UTF-8 text of 1 to 160 characters, not only
# white space. Checked here so a future edit to LINE fails loudly
# on the author's machine instead of silently at grading time.
MIN_CHARS = 1
MAX_CHARS = 160


def check_gate(line: str) -> None:
    """Raise ValueError unless *line* satisfies the entry gate."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters; gate allows "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if not line.strip():
        raise ValueError("line is only white space")
    line.encode("utf-8")  # raises if the text is not encodable


def main() -> None:
    """Write the line to /output/entry.txt and echo it to stdout."""
    check_gate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
