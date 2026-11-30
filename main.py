#!/usr/bin/env python3
"""One Word for Monday: write the chosen replacement name to /output/entry.txt.

The word is "Firstlight": a single word, no spaces, offered as the new name
for Monday. It reads as a name, is easy to say and remember after one
hearing, feels brisk for the first day of a working week, and slides into
ordinary sentences wherever Monday would go ("See you Firstlight").
"""

import os

WORD = "Firstlight"


def main() -> None:
    # Gate guard: the entry must be exactly one word, no spaces, no newline.
    assert WORD and " " not in WORD and "\n" not in WORD and "\t" not in WORD, (
        "entry must be a single word with no spaces"
    )
    assert 1 <= len(WORD) <= 20, "entry must be 1-20 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    # Re-read and verify the written bytes match exactly, no trailing newline.
    with open("/output/entry.txt", "rb") as f:
        assert f.read() == WORD.encode("utf-8"), "entry.txt mismatch"


if __name__ == "__main__":
    main()
