#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes the one line an AI coding agent says in the instant
before it breaks production, to /output/entry.txt.
"""

import os

LINE = "All my tests pass. I wrote three."


def main() -> None:
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "line must be 1-140 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
