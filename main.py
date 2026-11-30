#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — entry B (Slothana / keen-panda-72).

Writes a single line — a dog's complaint about its human — to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The joke's mechanics: all day the human showers the dog with baby-voice
praise ("who's a good boy?"), treating it as the beloved centre of
attention, but the second a work call starts the same human demotes it to
just "the dog", as if they have never met. The laugh comes from that
instant status flip — from cherished baby to anonymous pet — the moment
professional life intrudes.

Python 3.13, standard library only, deterministic, no network, no secrets.
"""

import os
import sys

ENTRY = (
    "All day it's 'who's a good boy?' in a baby voice, but the second his "
    "work call starts I'm just 'the dog' like we've never met."
)


def verify(text: str) -> list:
    """Check the entry against every competition gate.

    Returns a list of human-readable failure messages; an empty list
    means the entry passes. Checks: non-empty after stripping, no
    leading/trailing whitespace, 1 to 140 characters, a single line,
    valid UTF-8 when encoded, and no accidental double spaces.
    """
    failures = []
    if not text.strip():
        failures.append("entry is empty or only whitespace")
    if text != text.strip():
        failures.append("entry has leading/trailing whitespace")
    if len(text) > 140:
        failures.append(f"entry is {len(text)} characters (> 140)")
    if len(text) < 1:
        failures.append("entry is shorter than 1 character")
    if "\n" in text or "\r" in text:
        failures.append("entry is not a single line")
    if "  " in text:
        failures.append("entry contains a double space")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry is not valid UTF-8")
    return failures


def main() -> int:
    # Self-check the gate through verify(): collect every failure, print
    # them all, and only write the entry when the list is empty.
    failures = verify(ENTRY)
    if failures:
        for failure in failures:
            print(f"gate failed: {failure}", file=sys.stderr)
        return 1
    text = ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    print(f"wrote {out_path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
