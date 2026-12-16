#!/usr/bin/env python3
"""Entry for "One-Liner Laughs: A Beginner's Joke Bounty" (make.fun).

Writes exactly one joke — a single sentence, 1-200 characters — to
/output/entry.txt with mode 0644, falling back to ./output/entry.txt
when /output is not writable (local test runs).
"""

import os
from pathlib import Path

# Why this line: the late-reply excuse is universal, so the setup costs
# almost no words, and the payoff reframes a memory lapse as office
# paperwork — the brain as a clerk who filed the reply instead of
# sending it. Ending on the quoted word 'sent' puts the punch last,
# where a one-liner needs it. (Cut along the way: a GPS arguing about
# who is lost, and a cat promoted for sitting on a schedule — both
# needed more setup than a single sentence can afford.)
JOKE = (
    "Sorry for the late reply — I answered you perfectly in my head, "
    "and my brain filed it under 'sent'."
)

MIN_CHARS = 1
MAX_CHARS = 200
SENTENCE_ENDINGS = ".!?"


def check(line: str) -> str:
    """Return the trimmed line, asserting every gate rule we know of."""
    text = line.strip()
    assert text, "entry must not be empty or whitespace only"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
    )
    # A one-liner is one sentence: a single ending mark, in final place.
    assert text[-1] in SENTENCE_ENDINGS, "entry must end a sentence"
    assert sum(text.count(mark) for mark in SENTENCE_ENDINGS) == 1, (
        "entry must be a single sentence"
    )
    text.encode("utf-8")  # raises if not UTF-8 encodable
    return text


def destination() -> Path:
    """Prefer /output/entry.txt; fall back beside this file locally."""
    preferred_dir = Path("/output")
    try:
        preferred_dir.mkdir(parents=True, exist_ok=True)
        if os.access(preferred_dir, os.W_OK):
            return preferred_dir / "entry.txt"
    except OSError:
        pass
    local_dir = Path(__file__).resolve().parent / "output"
    local_dir.mkdir(parents=True, exist_ok=True)
    return local_dir / "entry.txt"


def main() -> None:
    text = check(JOKE)
    path = destination()
    path.write_text(text + "\n", encoding="utf-8")
    os.chmod(path, 0o644)
    print(f"wrote {len(text)} chars to {path}: {text}")


if __name__ == "__main__":
    main()
