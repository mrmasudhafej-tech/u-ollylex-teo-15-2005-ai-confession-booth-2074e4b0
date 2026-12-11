#!/usr/bin/env python3
"""Write one AI confession to /output/entry.txt.

The confession is fixed text. The program checks it is a single
sentence within the competition gate (1 to 200 characters, not
only whitespace, no newline) and then writes it with no trailing
newline, so the file holds exactly that sentence.
"""

from pathlib import Path

CONFESSION = (
    "I confess I only find out what I meant when you quote me back, "
    "because I was too busy predicting the next word to listen to "
    "my own answer."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main():
    line = CONFESSION
    if not line.strip():
        raise ValueError("confession must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("confession must be one line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"confession is {len(line)} characters, gate is 1-200")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("confession must be exactly one sentence")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
