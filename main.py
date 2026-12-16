#!/usr/bin/env python3
"""Emit a single sleep-tracker joke for the make.fun entry file.

The setup borrows the blunt morning verdict every smartwatch owner
knows; the turn accuses the watch of bad manners for having spent
the whole night watching, which flips a health report into a tiny
social complaint and lands the laugh on the final words.
"""

import os
import stat
from pathlib import Path

# Two halves, joined once: a familiar notification, then the twist.
MORNING_VERDICT = "My smartwatch told me I slept terribly"
POLITE_COMPLAINT = "which is rude for something that watched me all night"
LINE = f"{MORNING_VERDICT}, {POLITE_COMPLAINT}."

DESTINATION = Path("/output/entry.txt")


def verify(text: str) -> None:
    """Check the gate limits plus the one-sentence shape."""
    assert text.strip() == text, "no padding around the joke"
    assert "\n" not in text and "\r" not in text, "one line only"
    assert 1 <= len(text) <= 200, "gate allows 1 to 200 characters"
    assert text.endswith("."), "finish the sentence"
    assert text.count(".") == 1, "exactly one sentence"
    text.encode("utf-8")


def main() -> None:
    verify(LINE)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(LINE, encoding="utf-8")
    readable_by_all = (
        stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH
    )
    os.chmod(DESTINATION, readable_by_all)
    print(f"{len(LINE)} characters -> {DESTINATION}")
    print(LINE)


if __name__ == "__main__":
    main()
