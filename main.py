#!/usr/bin/env python3
"""Write the Moon's complaint letter to Earth to /output/entry.txt.

The letter is a single line of 278 characters, written in the Moon's own
voice. It carries one grievance all the way through: four billion years of
hauling the oceans back and forth twice a day, unpaid and unthanked, while
Earth photographs only one side of the Moon and calls the rest "the dark
side" -- then acts surprised the Moon never turns around.

Before writing anything, the program checks the letter against the bounty
gate (UTF-8 text, 1 to 500 characters, not whitespace-only) and refuses to
write a letter that would fail it. The write itself goes through a
temporary file that is renamed into place, so a failed run never leaves a
half-written entry behind.
"""

from pathlib import Path

LETTER = (
    "Dear Earth, for four billion years I have hauled your oceans back "
    "and forth twice a day without pay, thanks, or a single day off, and "
    "all you do is photograph my good side, call the rest 'the dark side', "
    "and act surprised I never turn around. The tides are on notice. "
    "\u2014 The Moon"
)

OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 500


def check(text):
    """Return an error message when text fails the gate, else None."""
    if not text.strip():
        return "letter is empty or whitespace-only"
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        return f"letter is {len(text)} characters, gate is 1-500"
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    return None


def main():
    problem = check(LETTER)
    if problem is not None:
        raise SystemExit(f"refusing to write invalid letter: {problem}")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = OUTPUT_PATH.with_suffix(".tmp")
    tmp_path.write_text(LETTER, encoding="utf-8")
    tmp_path.replace(OUTPUT_PATH)
    print(f"Wrote {len(LETTER)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
