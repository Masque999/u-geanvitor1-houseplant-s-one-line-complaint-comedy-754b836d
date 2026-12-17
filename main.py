#!/usr/bin/env python3
"""Write the houseplant's one-line complaint to the output directory."""

import os
import sys


LINE = (
    "Day 7 without water: the cactus started a GoFundMe for me — "
    "he's now officially the most caring thing in this apartment."
)


def output_dir() -> str:
    """Return the directory the grader expects the entry in."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(line: str) -> None:
    """Check the line fits the gate: 1 to 160 characters, one line."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 160:
        raise ValueError(f"entry is {len(line)} characters, over the 160 limit")


def main() -> int:
    validate(LINE)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    payload = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise RuntimeError("read-back check failed: entry.txt differs")
    print(f"wrote {path} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
