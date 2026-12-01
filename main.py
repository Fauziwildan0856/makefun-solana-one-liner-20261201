#!/usr/bin/env python3
"""Entry generator for the make.fun bounty
"The Solana One-Liner Open" (u-hamsyh-the-solana-one-liner-open-d06f1b73).

Writes the one-line pitch to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3, standard library only.
"""

import os
import sys

ENTRY = "Solana moves money in a blink \u2014 less than a second, for less than a cent."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        sys.stderr.write("MAKEFUN_OUTPUT_DIR is not set\n")
        return 1

    # Create the output directory if it does not exist yet, so a fresh
    # grader sandbox pointing at a new folder still works.
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read back and verify: exactly the entry text, 1-200 chars,
    # not only whitespace.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        sys.stderr.write("entry.txt does not match the entry text\n")
        return 1
    if not 1 <= len(written) <= 200:
        sys.stderr.write("entry length %d outside 1-200 characters\n" % len(written))
        return 1
    if not written.strip():
        sys.stderr.write("entry is only whitespace\n")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
