#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — entry B (Slothana / keen-panda-72).

Writes a single line — a dog's complaint about its human — to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Python 3.13, standard library only, deterministic, no network, no secrets.
"""

import os
import sys

ENTRY = (
    "All day it's 'who's a good boy?' in a baby voice, but the second his "
    "work call starts I'm just 'the dog' like we've never met."
)


def main() -> int:
    # Self-check the gate: UTF-8 text, 1 to 140 characters, not only
    # whitespace, single line.
    text = ENTRY.strip()
    if not text:
        print("gate failed: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if len(text) != len(ENTRY):
        print("gate failed: entry has leading/trailing whitespace", file=sys.stderr)
        return 1
    if len(text) > 140:
        print(f"gate failed: entry is {len(text)} characters (> 140)", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate failed: entry is not a single line", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not valid UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    print(f"wrote {out_path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
