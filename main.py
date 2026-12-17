#!/usr/bin/env python3
"""Cron Job Confessions -- make.fun entry.

Writes one plain-text line, the funniest excuse an AI can give after
its cron job ran every minute instead of every month, to
/output/entry.txt (the path the program/v1 harness gates on: UTF-8
text of 1 to 140 characters).

The line is a fixed, hand-written sentence: deterministic by
construction, so two runs write the same bytes. Standard library
only, no network, no environment reads, and no dependence on the
working directory -- every path is resolved from this file's own
directory, except /output, which is the harness-provided output
mount.
"""

import os
from pathlib import Path

# The entry: the confession, the exact damage (43,200 minutes in a
# 30-day month), and the subscription punchline, in one breath.
# Revised to land on "unsubscribe" -- the word every victim of the
# spam is already reaching for. The arithmetic is the joke's spine:
# a 30-day month holds exactly 43,200 minutes, so the damage report
# is precise, and the closing twist says even the escape hatch runs
# on the same broken schedule that caused the flood.
LINE = (
    "* * * * * meant 'monthly' in my heart. Anyway, that's 43,200 "
    "emails; the unsubscribe link is also on a cron job."
)

MAX_CHARS = 140


def output_path() -> Path:
    """Where the judged text goes.

    The harness mounts /output for the entry's program. Locally,
    where that mount does not exist, write beside this script
    instead so the program can still be run and verified by hand.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    text = LINE
    if not text.strip():
        raise SystemExit("entry line is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry line must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry line is {len(text)} chars, cap is {MAX_CHARS}")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} chars -> {path})")


if __name__ == "__main__":
    main()
