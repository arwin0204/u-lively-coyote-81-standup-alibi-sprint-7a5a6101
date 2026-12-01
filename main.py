#!/usr/bin/env python3
"""Standup Alibi Sprint — writes the funniest one-line excuse for missing
the morning standup meeting to /output/entry.txt.

Deterministic: the same single sentence is written on every run, with no
randomness, no network access, and no input read from anywhere.
"""

import os

# One sentence, 115 characters. The excuse is concrete (a toddler, a laptop
# password, the word "dinosaur"), the twist is unexpected (the password
# changer forgot how to spell the password), and the payoff lands inside
# the sentence in a single breath.
ENTRY = (
    "Sorry I missed standup \u2014 my toddler changed my laptop password "
    "to 'dinosaur' and then forgot how to spell dinosaur."
)


def main() -> None:
    # Self-check the gate: 1 to 180 characters, not only white space.
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
