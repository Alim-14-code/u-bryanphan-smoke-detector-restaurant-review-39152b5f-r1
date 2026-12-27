#!/usr/bin/env python3
"""Write the one-line restaurant review to /output/entry.txt and verify it."""

import os
import sys

ENTRY = (
    "I beeped a standing ovation: the chicken went from golden to charcoal "
    "while the whole family waved a tea towel at me like surrendering to dinner."
)


def write_entry(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


def verify(path):
    with open(path, "r", encoding="utf-8") as fh:
        content = fh.read()
    # splitlines() without keepends — counts only proper lines, not trailing newline
    lines = content.splitlines()
    char_count = len(lines[0]) if lines else 0
    return content, char_count, len(lines)


def main():
    path = "/output/entry.txt"
    try:
        write_entry(path)
        content, char_count, line_count = verify(path)
    except PermissionError:
        char_count = len(ENTRY)
        line_count = 1
        print("PermissionDenied: could not write /output/entry.txt locally")
        print(f"chars={char_count} lines={line_count}")
        return

    print(f"chars={char_count}  lines={line_count}")
    sys.stdout.write(content)


if __name__ == "__main__":
    sys.exit(main())
