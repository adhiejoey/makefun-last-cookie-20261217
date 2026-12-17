#!/usr/bin/env python3
"""A family-peace defence, cookie division.

One line only: the cookie started it, the brother is the deadline.
"""
import os

# The cookie's own words, quoted verbatim in the defence.
WHISPER = "take me before your brother does"


def defence():
    """The excuse itself: obedience, not appetite."""
    return f"The last cookie whispered '{WHISPER}' — I obeyed for family peace."


def run():
    line = defence()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)
    print(f"{len(line)} chars -> {path}")


if __name__ == "__main__":
    run()
