#!/usr/bin/env python3
"""Pitch a Game in One Line — make.fun entry.

Writes one 140-character-max pitch for an original game idea to
/output/entry.txt (and prints it).

The game: INKBOUND, a noir detective game where every clue you write
in your notebook becomes true — and the killer is reading over your
shoulder. The twist turns the detective's own notebook, the genre's
safest tool, into the threat: every deduction you commit to ink
rewrites the case, and the murderer watches you write it.
"""

import os
import sys

PITCH = (
    "INKBOUND: a noir detective game where every clue you write in "
    "your notebook becomes true — and the killer is reading over "
    "your shoulder."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(PITCH) <= 140:
        print(f"pitch is {len(PITCH)} chars, must be 1-140", file=sys.stderr)
        sys.exit(1)
    assert PITCH.strip(), "pitch must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(PITCH)


if __name__ == "__main__":
    main()
