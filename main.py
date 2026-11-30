#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line: peanut butter + pickles.

One line, under 200 characters, written to /output/entry.txt. Pure
standard library. The defense argues on flavor logic and texture: the
pickle's brine cuts the peanut butter's sticky richness, the crunch
rescues it from being mere paste, and the closing joke lands the case -
a sandwich that finally learned to argue back. The pairing is not one
of the bounty examples (pickles in a milkshake, ketchup on scrambled
eggs, cereal with orange juice), so the angle is original too.
"""

import os

LINE = (
    "Peanut butter needs pickles: the brine cuts the sticky richness, "
    "the crunch rescues it from paste, and together they taste like a "
    "sandwich that finally learned to argue back."
)

# Gate (from the bounty brief): /output/entry.txt must be UTF-8 text of
# 1 to 199 characters, not only white space, a single line with no
# trailing newline - one defense, nothing else.
MAX_CHARS = 199


def validate_line(line: str) -> str:
    """Check the defense against the bounty gate; return it unchanged."""
    if not line.strip():
        raise ValueError("line must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not start or end with whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate is 1-{MAX_CHARS}")
    return line


def write_line(line: str, path: str = "/output/entry.txt") -> int:
    """Write the validated line to path; return its character count."""
    validated = validate_line(line)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(validated)
    return len(validated)


def main() -> None:
    count = write_line(LINE)
    print(f"wrote /output/entry.txt ({count} chars, gate 1-{MAX_CHARS})")


if __name__ == "__main__":
    main()
