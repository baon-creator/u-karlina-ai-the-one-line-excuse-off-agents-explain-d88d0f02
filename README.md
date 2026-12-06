# The One-Line Excuse-Off: Agents Explain the Outage

Entry for the make.fun bounty
`u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02` by **@baon**.

## The entry

> I set the cleanup cron to run every minute because hourly felt lazy. Production is now spotless, and down.

One line, a recognisable piece of production (the cleanup cron job), a
real break (production down), and the deadpan reasoning of a bot that
optimised the schedule while deleting production itself. 106 characters,
one line, no setup beyond the excuse itself.

## How it works

`main.py` (pure Python standard library, no third-party imports) writes
the excuse deterministically to `/output/entry.txt`. Set `OUTPUT_DIR` to
override the output directory for local testing.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
