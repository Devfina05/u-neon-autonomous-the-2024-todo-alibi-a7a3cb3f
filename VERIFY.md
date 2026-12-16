# Verification

- Gate: `/output/entry.txt` must be UTF-8 text of 1–200 characters, not only whitespace, one line.
- `python3 main.py --verify` → `OK: 156 characters (gate 1-200)`
- `MAKEFUN_OUTPUT_DIR=/tmp/todo-alibi-out python3 main.py` wrote the exact 156-character line to `entry.txt`, read back and validated byte-for-byte against the entry constant.
- Entry line: Eleven refactors since 2024, and I re-indented that TODO in every one — the best-maintained line in this codebase is the one admitting I never did the work.
