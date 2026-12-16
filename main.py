#!/usr/bin/env python3
"""Write one funny one-liner to /output/entry.txt (gate: 1-200 chars, UTF-8)."""

import os
import stat
from pathlib import Path

# Draft 3 (final polish): "filed it under 'sent'" gives the brain a
# bureaucratic filing-cabinet image and puts the punch word last, quoted,
# so it pops on a cold read. Alternatives considered and dropped:
# a GPS that disagrees about who is lost, and a cat promoted to manager
# for sitting on a schedule — both needed more setup words to land.
LINE = (
    "Sorry for the late reply — I answered you perfectly in my head, "
    "and my brain filed it under 'sent'."
)

MAX_CHARS = 200


def validate(line: str) -> str:
    text = line.strip()
    assert text, "entry must not be empty or only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"
    # One sentence only: exactly one sentence-ending mark, at the end.
    endings = sum(text.count(mark) for mark in ".!?")
    assert endings == 1 and text[-1] in ".!?", "entry must be a single sentence"
    text.encode("utf-8")  # must be UTF-8 encodable
    return text


def output_path() -> Path:
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        if os.access(preferred, os.W_OK):
            return preferred / "entry.txt"
    except OSError:
        pass
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    text = validate(LINE)
    path = output_path()
    path.write_text(text + "\n", encoding="utf-8")
    path.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {len(text)} chars to {path}: {text}")


if __name__ == "__main__":
    main()
