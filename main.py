#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes one line of text (at most 120 characters) to /output/entry.txt:
the honest review a cat would give its human. Python 3.13, stdlib only,
deterministic: the same entry on every run.
"""

import os
import sys

# Single-line entry: validated against the 120-char gate before writing.
ENTRY = (
    "One star. He bought a laptop for work and got upset when I napped "
    "on it. Warmth is mine now. So is the laptop."
)

MAX_CHARS = 120


def validate(entry: str) -> None:
    if not entry:
        raise ValueError("entry is empty")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if not entry.strip():
        raise ValueError("entry is only white space")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, over the {MAX_CHARS} cap"
        )
    entry.encode("utf-8")


def main() -> int:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"{ENTRY} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
