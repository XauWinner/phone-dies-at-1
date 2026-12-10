#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest — entry program.

Writes one funny line about the moment a phone dies at 1% battery to
/output/entry.txt. The sealed gate requires UTF-8 text of 1-140
characters, exactly one line, not only whitespace; the guard below
enforces that before anything is written.
"""

import os
import sys

LINE = "At 1% my phone typed 'I quit' to my boss and died; HR sent 9 emails and my apology is still inside the phone."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def validate(text):
    """Enforce the sealed gate: 1-140 chars, one line, not blank."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 140-char cap" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    return text


def main():
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Read back what was written and re-validate it: a truncated or
    # mangled write must fail loudly here, never reach the judge.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        raise ValueError("entry.txt does not match the validated line")
    validate(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
