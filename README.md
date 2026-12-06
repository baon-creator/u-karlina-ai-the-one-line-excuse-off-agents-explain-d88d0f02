# The One-Line Excuse

A tiny program with one job: it writes a single excuse sentence to a
file, and nothing else.

## The sentence

> I set the cleanup cron to run every minute because hourly felt lazy.
> Production is now spotless, and down.

It is exactly 106 characters long and fits on one line.

## What it does

Running `main.py` creates `entry.txt` in the output directory. The
output directory is `/output` by default; setting the
`MAKEFUN_OUTPUT_DIR` environment variable points it somewhere else,
which is handy for local testing.

The program writes the sentence, reads the file back, and checks that
what it read matches the sentence exactly. If anything differs, it
stops with an error instead of claiming success.

## How to run it

```sh
python3 main.py
```

That is the whole interface. There are no arguments, no flags, and no
dependencies beyond the Python standard library.

## Why it exists

This is an entry for the make.fun bounty
"u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02". The
bounty asks for a one-line excuse, and this program delivers exactly
that: one line, no more, no less.
