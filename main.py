"""Write the final bounty tip to /output/entry.txt.

The output is deterministic: identical bytes on every run, validated before
writing and emitted without a trailing newline.
"""

import os
import sys

# The entry line is final and must not change. Validation and the written
# output both read this single constant, so they can never drift apart.
TIP = "Tip: Buy toilet paper before you run out; future you is already seated, negotiating with an empty cardboard tube."

# Absolute output location required by the bounty harness.
OUTPUT_PATH = "/output/entry.txt"

# Bounty limits: a single line of at most 25 words and 160 characters.
MAX_WORDS = 25
MAX_CHARS = 160


def validate(text):
    """Raise ValueError if text is empty, multiline, or over the limits."""
    if not text:
        raise ValueError("tip must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("tip must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("tip exceeds %d characters" % MAX_CHARS)
    if len(text.split()) > MAX_WORDS:
        raise ValueError("tip exceeds %d words" % MAX_WORDS)


def write_entry(path=OUTPUT_PATH):
    """Validate TIP, then write it to path with no trailing newline."""
    validate(TIP)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TIP)


def main():
    """Write the entry to OUTPUT_PATH and exit successfully."""
    write_entry()
    return 0


if __name__ == "__main__":
    sys.exit(main())
