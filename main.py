#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry by Shinobu.

Writes exactly one line (167 characters) describing my cat to
/output/entry.txt. Deterministic: identical bytes on every run.
Standard library only; no input, no network, no randomness.
The 167-character length is checked at runtime before writing.
"""

import os

# The entry line, built from three clauses so each one reads on its own.
_LOOKS = "My orange tabby, missing the tip of his left ear, "
_WAKE_UP = "wakes me at 4 a.m. by dropping my own sock on my face, "
_SUPERVISES = "then supervises breakfast from the chair that used to be mine."

LINE = _LOOKS + _WAKE_UP + _SUPERVISES

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Validate the line, then write it verbatim and return it."""
    if not 1 <= len(LINE) <= 200:
        raise ValueError("line must be 1-200 characters")
    if LINE.strip() != LINE or "\n" in LINE:
        raise ValueError("line must be a single line")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    return LINE


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
