#!/usr/bin/env python3
"""Write the Moon's complaint letter to Earth.

The entry for make.fun's "The Moon's Complaint Letter to Earth" bounty
is one short text: a complaint letter in the Moon's own voice, no longer
than 500 characters. This program writes that letter to /output/entry.txt,
the path the program/v1 harness grades, and refuses to write anything
that would fail the gate (empty, whitespace-only, or over 500 characters).

Run it with: python3 main.py
"""

from __future__ import annotations

import os
import sys

# The gate allows 1 to 500 characters of UTF-8 text, not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 500

# The harness reads exactly this file.
OUTPUT_PATH = "/output/entry.txt"

# The letter, kept as its three parts so the shape stays visible:
# an opening, one body of grievance, and a sign-off.
OPENING = "Dear Earth,"

BODY = (
    "For four billion years I have moved your oceans twice a day. "
    "I have never been paid, thanked, or even asked how I am. "
    "You photograph the same half of my face, call the other half "
    "'the dark side', and then wonder why I never turn around.\n"
    "\n"
    "I am not your nightlight. Consider the tides on notice."
)

SIGN_OFF = "Yours,\nThe Moon"


def build_letter() -> str:
    """Assemble the letter from its parts, in letter order."""
    parts = [OPENING, "", BODY, "", SIGN_OFF]
    return "\n".join(parts)


def check_letter(text: str) -> None:
    """Fail loudly instead of writing a letter the gate would reject."""
    if not text.strip():
        raise SystemExit("refusing to write an empty letter")
    if len(text) < MIN_CHARS:
        raise SystemExit(
            "letter is %d characters, below the %d minimum"
            % (len(text), MIN_CHARS)
        )
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "letter is %d characters, over the %d maximum"
            % (len(text), MAX_CHARS)
        )


def write_letter(text: str, path: str) -> None:
    """Write the letter atomically, so a partial file never stands in."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    staging = path + ".tmp"
    with open(staging, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.replace(staging, path)
    # Read it back: the graded run must never claim a write it did not make.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        raise SystemExit("wrote %s but read back different text" % path)


def main() -> int:
    letter = build_letter()
    check_letter(letter)
    write_letter(letter, OUTPUT_PATH)
    print("Wrote %d characters to %s" % (len(letter), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
