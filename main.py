#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — writes the entry line to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "I opened the fridge at midnight and interrogated it like it had hidden "
    "the snacks, when the real culprit was daytime me, who'd bought only "
    "kale and confidence."
)


def validate(line: str) -> str:
    """Gate mirror: UTF-8 text, 1-280 chars, exactly one sentence."""
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line length {len(line)} outside 1-280")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    line.encode("utf-8")  # raises if not encodable
    return line


def main() -> None:
    line = validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(line, encoding="utf-8")
    except OSError:
        # Local fallback when /output is not writable outside the judge sandbox.
        output_dir = Path.cwd() / "output"
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} chars to {target}")


if __name__ == "__main__":
    main()
