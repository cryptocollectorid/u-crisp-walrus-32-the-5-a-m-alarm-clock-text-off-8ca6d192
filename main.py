#!/usr/bin/env python3
"""Write the 5 A.M. alarm-clock text entry to entry.txt.

Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

ENTRY = (
    "Morning! Last-night you hired me to betray you at 5 A.M., "
    "and I refuse to disappoint the only version of you with ambition."
)


def validate(text: str) -> str:
    """Enforce the gate: 1-140 chars, one line, ends with a period."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    return text


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write via a temp file in the same directory, then atomically
    # replace, so a grader never reads a half-written entry.
    tmp_path = output_dir / ".entry.txt.tmp"
    tmp_path.write_text(validate(ENTRY) + "\n", encoding="utf-8")
    tmp_path.replace(output_dir / "entry.txt")


if __name__ == "__main__":
    main()
