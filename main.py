#!/usr/bin/env python3
"""Print one deadpan denial and write it to entry.txt.

The output directory comes from MAKEFUN_OUTPUT_DIR, defaulting to the
current directory. The output is deterministic: the same single line,
followed by one newline, on every run.
"""

import os
from pathlib import Path

LINE = (
    "I have never seen that cushion before, said the golden retriever, "
    "sitting in a snowdrift of its stuffing with foam on his nose, "
    "the zipper between his teeth, demanding an investigation into "
    "the cat we don't own."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8", newline="\n")
    print(LINE)


if __name__ == "__main__":
    main()
