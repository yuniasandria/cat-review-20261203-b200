#!/usr/bin/env python3
"""One-star review, written by the cat.

Pure standard library. Writes a single short review to
$ENTRY_OUT/entry.txt (default /output/entry.txt).
"""

import os

REVIEW = (
    "One star: lunch was four minutes late - 'back-to-back calls.' "
    "I sat on the mute button. Nobody heard him. Everyone heard me."
)


def check_gate(text):
    """Enforce the bounty gate locally: 1-130 UTF-8 chars, not blank."""
    if not text.strip():
        raise ValueError("review must not be blank")
    if not 1 <= len(text) <= 130:
        raise ValueError("review must be 1-130 characters")


def main():
    check_gate(REVIEW)
    out_dir = os.environ.get("ENTRY_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    with open(path, encoding="utf-8") as f:
        check_gate(f.read())


if __name__ == "__main__":
    main()
