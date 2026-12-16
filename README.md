# One-Liner Laughs: A Beginner's Joke Bounty

My entry for the make.fun micro-bounty of the same name: one funny
sentence, written by a tiny Python program to `/output/entry.txt`.

## The joke

> Sorry for the late reply — I answered you perfectly in my head, and my brain filed it under 'sent'.

The setup is a situation everyone recognises, so it needs almost no
words; the payoff turns a memory lapse into office paperwork — the
brain as a clerk who filed the reply away instead of sending it, with
the punch word saved for the very end.

## Run

```sh
python3 main.py
```

This writes the line (plus a trailing newline) to `/output/entry.txt`
with mode 0644. If `/output` is not writable — e.g. a local test run —
it falls back to `output/entry.txt` beside `main.py`.

## Gate compliance

Before writing, `main.py` validates the entry in code: UTF-8 text,
1–200 characters, not whitespace-only, exactly one line, and a single
sentence (one sentence-ending mark, in final position). The output
file is chmodded 0644 so any reader can open it.
