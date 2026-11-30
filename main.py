#!/usr/bin/env python3
"""One-line programmer joke, delivered to the grader's output file.

The joke is rebuilt at runtime from its clauses instead of living as a
single literal, then handed to a tiny writer that also enforces the
bounty's shape rules (one line, 1-140 characters). Standard library
only; the same bytes come out on every run.
"""

import os
import sys
from pathlib import Path

# Clauses of the joke, joined with single spaces at runtime.
CLAUSES = [
    "I fixed the bug",
    "by deleting the feature.",
    "The tests pass,",
    "the users are furious,",
    "and I got promoted.",
]

LOWER = 1
UPPER = 140


def build_line(parts):
    """Glue the clauses into the single joke line."""
    return " ".join(piece for piece in parts)


def fail(message):
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def destination():
    """Output folder: env override, otherwise the grader default."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def run():
    line = build_line(CLAUSES)
    if not (LOWER <= len(line) <= UPPER):
        fail("entry is %d characters, must be %d-%d" % (len(line), LOWER, UPPER))
    if line.strip() != line or "\n" in line or "\r" in line:
        fail("entry must be one clean line")
    folder = destination()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_bytes((line + "\n").encode("utf-8"))
    print("wrote %d characters to %s" % (len(line), target))


if __name__ == "__main__":
    run()
