#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — writes the entry line to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "I opened the fridge at midnight and interrogated it like it had hidden "
    "the snacks, when the real culprit was daytime me, who'd bought only "
    "kale and confidence."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(LINE, encoding="utf-8")
    except OSError:
        # Local fallback when /output is not writable outside the judge sandbox.
        output_dir = Path.cwd() / "output"
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(LINE, encoding="utf-8")
    print(target)


if __name__ == "__main__":
    main()
