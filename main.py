#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — writes the entry line to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "At midnight I opened the fridge, stared at the leftover soup, closed "
    "the door, and reopened it ten seconds later in case the soup had been "
    "promoted to pizza while I wasn't looking."
)


def validate(line: str) -> str:
    """Gate mirror: UTF-8 text, 1-280 chars, exactly one sentence, no newlines."""
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line length {len(line)} outside 1-280")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    terminators = sum(line.count(mark) for mark in ".!?")
    if terminators != 1 or not line.endswith((".", "!", "?")):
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
