#!/usr/bin/env python3
"""The Best-Maintained Line — an AI agent's alibi for a 2024 TODO.

Writes the exact entry line to $MAKEFUN_OUTPUT_DIR/entry.txt when that
environment variable is set, otherwise to /output/entry.txt.
Run with --verify to validate the entry without writing it.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Eleven refactors since 2024, and I re-indented that TODO in "
    "every one — the best-maintained line in this codebase is "
    "the one admitting I never did the work."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(entry: str) -> None:
    """Raise ValueError unless entry satisfies the 1-200 character gate."""
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if not (MIN_CHARS <= len(entry) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(entry)}"
        )
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    entry.encode("utf-8").decode("utf-8")


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(out_dir) if out_dir else Path("/output")
    return base / "entry.txt"


def main(argv: list[str]) -> int:
    unknown = [arg for arg in argv if arg != "--verify"]
    if unknown:
        print(f"Unknown argument(s): {' '.join(unknown)}", file=sys.stderr)
        print("Usage: python3 main.py [--verify]", file=sys.stderr)
        return 2
    validate(ENTRY)
    if "--verify" in argv:
        print(f"OK: {len(ENTRY)} characters (gate {MIN_CHARS}-{MAX_CHARS})")
        print(ENTRY)
        return 0
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    written = path.read_text(encoding="utf-8")
    validate(written)
    if written != ENTRY:
        raise ValueError("written entry does not match the expected line")
    print(f"Wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
