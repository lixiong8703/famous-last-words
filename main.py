#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks -- entry writer.

The whole program exists to do one small thing very carefully:
place a single line of text into entry.txt inside the output
directory. That line is the last cheerful sentence an agent
utters right before production falls over, so it has to land
exactly as intended -- no extra newline, no truncation, no
silent partial write.
"""

import os
import sys

LINE = "I removed the old table first to keep things clean. The migration runs after."

MIN_LEN = 1
MAX_LEN = 140


def validate(text):
    # The rules below mirror the shape of the disaster the line
    # describes: everything looks harmless until one detail is out
    # of order. A stray newline would smuggle in a second "last
    # word"; padding spaces would mean the file on disk is not the
    # sentence that was promised. So the text is rejected, in full,
    # on the first problem found -- and nothing is written at all.
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if text != text.strip():
        return "entry must not carry surrounding whitespace"
    if not text.strip():
        return "entry must not be blank"
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        return "entry length %d outside %d..%d" % (len(text), MIN_LEN, MAX_LEN)
    return None


def main():
    problem = validate(LINE)
    if problem is not None:
        print("refusing to write entry: %s" % problem, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)

    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE:
        print("read-back mismatch: file content differs from entry", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
