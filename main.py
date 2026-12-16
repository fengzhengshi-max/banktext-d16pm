#!/usr/bin/env python3
"""Write the one-line 2 A.M. bank text to entry.txt in the output dir."""

import os
from pathlib import Path

# The account texts at 2 A.M. after an impulse buy: a specific purchase,
# a specific leftover balance, and a twist that stays in the account's voice.
LINE = (
    "2:14 AM — hi, it's your checking account. That $198 inflatable "
    "hot tub just left me at $7.31. Congrats: now we're both underwater."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
