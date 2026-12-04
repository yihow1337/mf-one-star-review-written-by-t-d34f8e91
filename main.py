#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the competition artifact: a one-star review in the voice of a house cat.

The review lives in entry.txt beside this file; it is copied, stripped of its
trailing newline, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
No clock, no randomness, no network: identical bytes on every run.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
MAX_CHARS = 130  # the gate: UTF-8 text of 1..130 characters, not only whitespace


def review():
    """Return the review text exactly as it is submitted."""
    with open(SOURCE, "r", encoding="utf-8") as fh:
        return fh.read().strip()


def main():
    text = review()
    if not text or len(text) > MAX_CHARS:
        sys.exit("review must be 1..%d non-blank characters, got %d"
                 % (MAX_CHARS, len(text)))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote %s (%d characters)" % (path, len(text)))


if __name__ == "__main__":
    main()
