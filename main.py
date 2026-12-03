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


def main():
    out_dir = os.environ.get("ENTRY_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
