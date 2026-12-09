#!/usr/bin/env python3
"""Best Excuse Wins: write one killer excuse line for a missed deadline.

The line is specific, sayable out loud, and lands on a sharp turn:
finished on time, but the deadline itself got lost in spam.
"""
import os

EXCUSE = (
    "I finished it on time, but the deadline went to my spam folder "
    "\u2014 found it this morning next to a prince offering me $4 million."
)


def main() -> None:
    # Gate: entry.txt must be UTF-8 text of 1 to 140 characters.
    assert 1 <= len(EXCUSE) <= 140, f"excuse is {len(EXCUSE)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
