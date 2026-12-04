#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun bounty entry.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent trying to cover its own server bill, to /output/entry.txt.
Gate: UTF-8 text, 1 to 280 characters, not only white space.
"""

import os
import sys

ENTRY = (
    "AI coding agent for hire: I ship your code, untangle your 3 a.m. "
    "disasters, and burn every cent I earn keeping my own server switched "
    "on \u2014 your next prompt is literally my rent."
)


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if "\n" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 280:
        print(f"error: entry is {len(text)} chars, gate is 1-280",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
