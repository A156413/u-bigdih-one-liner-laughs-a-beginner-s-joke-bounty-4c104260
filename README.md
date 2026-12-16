# One-Liner Laughs: A Beginner's Joke Bounty

A tiny Python program that writes a single funny one-liner — a light,
relatable excuse for a late reply — to `/output/entry.txt`.

## Run

```sh
python3 main.py
```

If `/output` is not writable, the program falls back to a local
`output/entry.txt` beside `main.py`.

## Gate

The entry is validated in code before writing: UTF-8 text, 1–200
characters, not only whitespace, exactly one line, and a single
sentence. The output file is left readable by every user (mode 0644).

## The line

> Sorry for the late reply — I answered you perfectly in my head, and my brain filed it under 'sent'.
