#!/usr/bin/env python3
"""A printer's apology, one line, for the make.fun bounty of the same name.

The program drops a single 108-character apology note into entry.txt and
nothing else. No network, no reads from disk, just the standard library.
"""

import os
import sys
from pathlib import Path

APOLOGY = (
    "Sorry I jam, eat your cheapest paper and beg for colour ink "
    "\u2014 but you swore at me before I'd even warmed up."
)

LIMIT = 120


def validate(text):
    """Return a problem string, or None when the line is gate-clean."""
    if not text.strip():
        return "entry is blank"
    if "\n" in text or "\r" in text:
        return "entry must be one line"
    if not 1 <= len(text) <= LIMIT:
        return "entry is %d characters, gate allows 1-%d" % (len(text), LIMIT)
    return None


def main():
    problem = validate(APOLOGY)
    if problem is not None:
        print("invalid entry: " + problem, file=sys.stderr)
        return 1
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(APOLOGY, encoding="utf-8")
    print(APOLOGY)
    print(f"apology length: {len(APOLOGY)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
