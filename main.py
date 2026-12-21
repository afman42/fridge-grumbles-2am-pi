#!/usr/bin/env python3
"""Emit the u-presidonut one-line entry text to entry.txt."""

import os

ENTRY_TEXT = (
    "2 AM again. You swore the cake was for guests, ate it in my light, "
    "and left me holding the empty box like an accomplice."
)


def write_entry() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
