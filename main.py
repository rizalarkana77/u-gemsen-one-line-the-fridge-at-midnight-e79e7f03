#!/usr/bin/env python3
"""Write one funny sentence about opening the fridge at midnight."""

from pathlib import Path

LINE = (
    "I opened the fridge at midnight, found a slice of cake labeled "
    "'Dad,' and ate it in the dark like a man accepting a promotion "
    "he absolutely did not earn."
)


def validate(line: str) -> str:
    """Enforce the entry rules: 1-280 chars, one sentence, no newlines."""
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line length {len(line)} outside 1-280")
    if "\n" in line or "\r" in line or line != line.strip():
        raise ValueError("entry must be a single trimmed line")
    terminators = sum(line.count(mark) for mark in ".!?")
    if terminators != 1 or not line.endswith((".", "!", "?")):
        raise ValueError("entry must be exactly one sentence")
    line.encode("utf-8")  # raises if not UTF-8 encodable
    return line


def main() -> None:
    line = validate(LINE)
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(line, encoding="utf-8")
    except OSError:
        # Local fallback when /output is not writable outside the sandbox.
        output = Path.cwd() / "output" / "entry.txt"
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} chars to {output}")


if __name__ == "__main__":
    main()
