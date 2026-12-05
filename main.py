#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

A zero-dependency Python 3 program. It holds one fixed line -- the
resignation letter of an alarm clock that has finally had enough of the
owner who keeps hitting snooze -- checks it against the bounty gate
(1 to 199 characters, exactly one line, not only whitespace), and writes
it, with no trailing newline, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). No time, no randomness, no network, no input.
"""

import os
import sys

LINE = (
    "I resign, effective 6 a.m. tomorrow, my last ring. Nine years on time, "
    "nine years slapped silent for doing my job. The snooze button inherits "
    "my post; it does nothing, and you love it for that."
)

MIN_CHARS = 1
MAX_CHARS = 199


def _validate(line):
    """Mirror the bounty gate: 1-199 chars, one line, not only whitespace."""
    if not isinstance(line, str):
        raise ValueError("line must be text")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError("line must be %d-%d characters, got %d" % (MIN_CHARS, MAX_CHARS, len(line)))
    if line != line.strip():
        raise ValueError("line must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    line.encode("utf-8")


def main():
    _validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        raw = f.read()
    if raw != data:
        raise RuntimeError("entry.txt did not round-trip byte for byte")
    if raw.endswith(b"\n") or raw.endswith(b"\r"):
        raise RuntimeError("entry.txt must not end with a newline")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
