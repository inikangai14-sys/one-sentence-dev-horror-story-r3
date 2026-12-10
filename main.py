#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story (R3 FINAL, @kang-ai).

Writes one developer horror story, a single sentence of 131 characters,
to /output/entry.txt. Stdlib only; no network, no input files.
"""

import os

ENTRY = (
    "All 412 tests passed, so I shipped Friday night \u2014 then production "
    "showed me the tests had been mocking the database for six months."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
