#!/usr/bin/env python3
"""The wallet speaks, one day after payday.

Writes a single honest line from the wallet's point of view to
/output/entry.txt, exactly as the competition gate requires:
UTF-8, one line, between 1 and 200 characters, not only whitespace,
and no trailing newline.
"""

import os

LINE = (
    "You swore we'd save this month, then Saturday 9:14am bought a "
    "$189 'emergency' air fryer for fries you still microwave. "
    "I hold its receipt and $3.07."
)


def check(line):
    """Refuse to emit anything the gate would reject."""
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be 1-200 characters long")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not carry leading or trailing whitespace")
    # The gate counts characters, but the file must be clean UTF-8 too:
    # a strict encode/decode round-trip proves both before we write.
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("line must round-trip through UTF-8 unchanged")


def main():
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
