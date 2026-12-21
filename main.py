#!/usr/bin/env python3
"""Emit the u-presidonut one-line entry text to entry.txt."""

import os

TEXT = (
    "2 AM again. You swore the cake was for guests, ate it in my light, "
    "and left me holding the empty box like an accomplice."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
