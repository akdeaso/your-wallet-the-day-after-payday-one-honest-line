#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line.

Writes one line, in the wallet's own voice, to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
Python standard library only.
"""

import os
import sys

TEXT = (
    "Boss, Friday I was fat with a paycheck; by Sunday rent, $89 "
    "sneakers 'for the gym' (still boxed), and a 2 a.m. delivery order "
    "left me two coins and a loyalty card. I'm not empty. I'm a crime scene."
)

MAX_CHARS = 200

FORBIDDEN = (
    tuple(chr(c) for c in range(0x00, 0x20))
    + ("\u007f", "\u0085", "\u2028", "\u2029")
)


def validate(text):
    if not text or text.strip() == "":
        raise ValueError("entry text is empty or only whitespace")
    for ch in text:
        if ch in FORBIDDEN:
            raise ValueError(
                "entry text contains forbidden character U+%04X" % ord(ch)
            )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # The file holds the text plus one trailing newline, so the text
    # itself must fit in MAX_CHARS - 1.
    if len(text) > MAX_CHARS - 1:
        raise ValueError(
            "entry text is %d chars, over the %d limit"
            % (len(text), MAX_CHARS - 1)
        )
    return True


def main():
    validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT + "\n")
    # Self-check: re-read what was written and confirm it is exactly
    # the validated text plus one trailing newline, inside the gate.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != TEXT + "\n":
        raise ValueError("written entry does not match validated text")
    if not 1 <= len(written) <= MAX_CHARS:
        raise ValueError("written entry is outside the 1-200 char gate")
    return 0


if __name__ == "__main__":
    sys.exit(main())
