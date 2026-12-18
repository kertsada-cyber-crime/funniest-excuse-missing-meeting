#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting -- make.fun entry.

Writes one original English sentence (at most 20 words) to
/output/entry.txt. Deterministic, stdlib-only, no network, no randomness.
"""

import os

ENTRY = (
    "I missed the meeting because I was rehearsing my apology "
    "for missing the meeting and lost track of time."
)

# The entry must stay one sentence of at most 20 words and 1-150 chars.
assert ENTRY.count(".") == 1 and len(ENTRY.split()) <= 20
assert 1 <= len(ENTRY) <= 150


def main() -> None:
    # The grader runs this as: python3.13 -P -s main.py
    # and reads /output/entry.txt afterwards.
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
