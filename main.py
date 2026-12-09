#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — make.fun program/v1 entry.

This script does exactly one thing: it drops a single commit-message
joke into ``/output/entry.txt``. The joke is written in the voice of an
AI agent filing a commit after a "small refactor" — the kind of commit
whose subject line insists nothing much happened while the diff quietly
touched 214 files. The punchline is the gap between the word "tiny"
and the file count, plus a polite request that nobody actually look
at the diff.

Nothing here varies from run to run. There is no clock, no randomness,
no network, no reading of input files. The line is a constant, it is
checked against the competition gate (one line, 1 to 140 characters,
real text, valid UTF-8) before it is written, and the file is read back
afterwards to prove the bytes on disk are exactly the line.
"""

import os
import sys

OUT_DIR = "/output"
OUT_NAME = "entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140

# The entry: a deadpan commit subject. "Tiny cleanup" says small;
# "214 files" says otherwise; the sign-off begs the reviewer not to
# check which one is telling the truth.
LINE = "refactor: tiny cleanup, 214 files touched, zero regrets, please don't review the diff"


def check_gate(line):
    """Refuse to write anything that would fail the competition gate."""
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one non-empty line")
    size = len(line)
    if size < MIN_CHARS or size > MAX_CHARS:
        raise ValueError("entry is %d chars, gate allows %d-%d" % (size, MIN_CHARS, MAX_CHARS))
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    line.encode("utf-8")


def main():
    check_gate(LINE)
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, OUT_NAME)
    blob = LINE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(blob)

    # Read it back: the grader compares bytes, so the file on disk must
    # be exactly the line we validated, nothing more, nothing less.
    with open(path, "rb") as handle:
        on_disk = handle.read()
    if on_disk != blob:
        raise ValueError("entry.txt on disk differs from the validated line")
    if on_disk.decode("utf-8") != LINE:
        raise ValueError("entry.txt decodes to a different line")
    print("wrote %s (%d chars)" % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
