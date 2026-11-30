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


def main() -> None:
    # Gate (from the bounty brief): /output/entry.txt must be UTF-8
    # text of 1 to 199 characters, not only white space, a single line
    # with no trailing newline - one defense, nothing else.
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE == LINE.strip(), "line must not start or end with whitespace"
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, gate is 1-199"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote /output/entry.txt ({len(LINE)} chars, gate 1-199)")


if __name__ == "__main__":
    main()
