#!/usr/bin/env python3
"""Write the one-line excuse to the output directory.

The excuse itself is a single fixed sentence. This program does nothing
else: it resolves the destination directory, writes the sentence, and
confirms the write by reading the file back.
"""

import os
import sys


EXCUSE = (
    # The excuse never changes, so it lives here as a single constant.
    "I set the cleanup cron to run every minute because hourly felt lazy. "
    "Production is now spotless, and down."
)

FILENAME = "entry.txt"


def pick_directory():
    """Return the output directory, honouring the kit's override."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    return "/output"


def write_excuse(directory):
    """Write the excuse sentence to entry.txt inside directory."""
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, FILENAME)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    return target


def confirm(target):
    """Read the file back and make sure it holds exactly the excuse."""
    with open(target, "r", encoding="utf-8") as handle:
        saved = handle.read()
    if saved != EXCUSE + "\n":
        raise SystemExit("entry.txt does not match the expected excuse")
    return saved


def main():
    """Write the excuse and report where it landed."""
    directory = pick_directory()
    target = write_excuse(directory)
    confirm(target)
    print("wrote %s (%d characters)" % (target, len(EXCUSE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
