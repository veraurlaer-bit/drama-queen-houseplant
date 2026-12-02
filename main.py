#!/usr/bin/env python3
"""Drama Queen Houseplant — entry program.

Writes the plant's single dramatic line to /output/entry.txt.
Standard library only; nothing is read from outside the repo.
"""

from pathlib import Path

LINE = "I have drafted my will, left this pot to the cactus, and instructed the fern to tell the neighbours you only ever watered me out of guilt."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Gate: one line, 1-140 chars. Fail loudly here rather than
    # shipping a line the scorer would refuse.
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
