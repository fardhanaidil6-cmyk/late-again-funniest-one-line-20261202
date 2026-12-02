#!/usr/bin/env python3
"""Entry program for make.fun bounty
u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c.

Writes the entry -- one line, the funniest excuse for being late to
work -- to entry.txt in the output directory (MAKEFUN_OUTPUT_DIR when
set, else /output). The line is a fixed string, so every run writes
exactly the same file.

Craft (per the make.fun winner-analysis rules): two beats beat one
beat, a specific concrete object/twist, never end with a shrug.
Beat 1: the GPS sends the speaker to a wedding instead of the office
(a premise the field will not use -- no alarm, no traffic, no dog).
Beat 2: he cannot leave, because he is the best man now and the
bride's father has his car keys. Straight face, lands on first read.
"""

import os

LINE = (
    "Sorry I'm late \u2014 my GPS took me to a wedding, and I couldn't "
    "leave: I'm the best man now and the bride's father has my car keys."
)


def write_entry(path):
    """Write the excuse to path as UTF-8, with no trailing newline."""
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # Read back and verify: a partial or failed write must fail loudly
    # instead of shipping a truncated entry.
    with open(path, encoding="utf-8") as fh:
        if fh.read() != LINE:
            raise SystemExit("entry.txt did not round-trip intact")


def main():
    if not 1 <= len(LINE) <= 159:  # the gate: 1..159 chars
        raise SystemExit("entry outside the 1..159 char gate")
    if "\n" in LINE or not LINE.strip():
        raise SystemExit("entry must be a single non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    write_entry(path)
    print("wrote", path, len(LINE), "chars",
          len(LINE.encode("utf-8")), "bytes")


if __name__ == "__main__":
    main()
