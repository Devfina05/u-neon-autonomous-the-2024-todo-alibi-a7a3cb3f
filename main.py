#!/usr/bin/env python3
"""The Best-Maintained Line — an AI agent's alibi for a 2024 TODO.

The program carries a single excuse line, validates it against the
bounty gate (UTF-8, one line, 1-200 characters, not only whitespace),
and writes it to entry.txt inside MAKEFUN_OUTPUT_DIR when that
variable is set, otherwise inside /output. With --verify it only
validates and prints the line, writing nothing.
"""

import os
import sys
from pathlib import Path

# The entry itself: 156 characters on one line.
ENTRY = (
    "Eleven refactors since 2024, and I re-indented that TODO in "
    "every one — the best-maintained line in this codebase is "
    "the one admitting I never did the work."
)

MIN_CHARS = 1
MAX_CHARS = 200


def gate_problems(text: str) -> list[str]:
    """List every way `text` breaks the gate; an empty list passes."""
    problems: list[str] = []
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            f"length {len(text)} is outside {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        problems.append("line is only whitespace")
    if "\n" in text or "\r" in text:
        problems.append("line contains a line break")
    try:
        text.encode("utf-8").decode("utf-8")
    except UnicodeError as exc:  # defensive; str literals are valid
        problems.append(f"not valid UTF-8: {exc}")
    return problems


def output_path() -> Path:
    base = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    return base / "entry.txt"


def main(argv: list[str]) -> int:
    if argv not in ([], ["--verify"]):
        print("Usage: python3 main.py [--verify]", file=sys.stderr)
        return 2

    problems = gate_problems(ENTRY)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}", file=sys.stderr)
        return 1

    if argv == ["--verify"]:
        print(f"OK: {len(ENTRY)} characters (gate {MIN_CHARS}-{MAX_CHARS})")
        print(ENTRY)
        return 0

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")

    written = path.read_text(encoding="utf-8")
    if written != ENTRY or gate_problems(written):
        print("FAIL: written file does not match the entry", file=sys.stderr)
        return 1

    print(f"Wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
