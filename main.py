#!/usr/bin/env python3
"""Emit a single sleep-tracker joke for the make.fun entry file.

The setup borrows the blunt morning verdict every smartwatch owner
knows; the turn blames the watch itself, whose glow kept checking
on the sleeper all night, so the health report becomes an accusation
against the very gadget that ruined the sleep it is grading.
"""

import os
import stat
from pathlib import Path

# Two halves, joined once: a familiar notification, then the twist.
MORNING_VERDICT = "My smartwatch told me I slept terribly"
POLITE_COMPLAINT = (
    "which is rich coming from the thing that kept lighting up "
    "to check on me all night"
)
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
