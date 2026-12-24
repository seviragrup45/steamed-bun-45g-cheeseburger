#!/usr/bin/env python3
"""One-Line Cheeseburger Recipe — make.fun competition entrypoint.

Deterministically writes a single UTF-8 line (1-160 characters) to
entry.txt inside $MAKEFUN_OUTPUT_DIR, falling back to /output when unset.
No network access, randomness, or external dependencies.
"""
from __future__ import annotations

import os
from pathlib import Path

OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
MIN_CHARS = 1
MAX_CHARS = 160

ENTRY = (
    "Sear 45g thin beef patty 65/30s, 232C, salt+pepper, melt American cheese; "
    "steam soft bun 12s; 2 pickles, 5g diced onion, 9g ketchup, 4g mustard; "
    "wrap 45s; hide."
)


def validate(text: str) -> str:
    """Validate that the entry is a non-blank single line of 1-160 chars."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("Entry must not be empty or whitespace only.")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("Entry must be strictly one line.")
    length = len(cleaned)
    if not (MIN_CHARS <= length <= MAX_CHARS):
        raise ValueError(
            f"Entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {length}."
        )
    return cleaned


def main() -> None:
    """Validate ENTRY and write it as UTF-8 to entry.txt."""
    entry = validate(ENTRY)
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    target_dir.mkdir(parents=True, exist_ok=True)
    target_path = target_dir / OUTPUT_FILENAME
    target_path.write_text(f"{entry}\n", encoding="utf-8")
    print(f"wrote {target_path} ({len(entry)} chars)")


if __name__ == "__main__":
    main()
