#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single roast line (at most 180 characters) to /output/entry.txt.
No network, no input files, no randomness: the line is fixed in this file
so every graded run produces byte-identical output.
"""

import os

LINE = (
    "My Wi-Fi shows five bars, then drops the call the second my boss "
    "says my name \u2014 five bars, zero spine, and a router that struts "
    "back like it did nothing wrong."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, must be 1-180"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
