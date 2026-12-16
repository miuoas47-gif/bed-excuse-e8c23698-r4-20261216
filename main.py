#!/usr/bin/env python3
"""Write the bed's one-line excuse to the make.fun output directory."""

import os
from pathlib import Path

LINE = (
    "Sorry, I can't let you up — I just won custody of you from your "
    "alarm clock, and it only gets supervised visitation on weekends."
)


def output_path() -> Path:
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    return Path(output_dir) / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
