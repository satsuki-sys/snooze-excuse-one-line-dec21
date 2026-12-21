#!/usr/bin/env python3
"""Snooze excuse entry.

Writes a single English sentence to entry.txt inside the output
directory: $MAKEFUN_OUTPUT_DIR when set, otherwise /output. The
directory is created if it does not exist yet.

The line turns on the oldest morning betrayal there is: the person
who set the alarm last night was full of optimism, and the person
hearing it now wants no part of his plans. Five more minutes is
framed not as laziness but as a refusal to obey a traitor, which
keeps the bargaining charm of a real sleepy person arguing with
their alarm while giving the joke a clear comic idea.
"""

import os

LINE = (
    "Five more minutes, please \u2014 last night's me set you in a fit "
    "of optimism, and I don't take orders from that traitor."
)


def main() -> None:
    """Write the one-line excuse to the entry file."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
