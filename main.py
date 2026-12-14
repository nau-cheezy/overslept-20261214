#!/usr/bin/env python3
"""Emit the one-line entry for the oversleeping-excuse bounty.

The entry lives in entry.txt next to this script. It must be exactly
one line of at most 120 characters, plain ASCII, and two sentences
ending with a full stop. The line is written to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt, mode 0644)
and printed. Standard library only, no network, no randomness: every
run produces identical bytes.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 120


def load_entry() -> str:
    path = Path(__file__).resolve().parent / "entry.txt"
    raw = path.read_text(encoding="utf-8")
    # Allow one trailing newline; reject anything else around the line
    # so blank lines cannot hide at either end of the file.
    line = raw[:-1] if raw.endswith("\n") else raw
    if not line or line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry.txt must hold exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, limit is {MAX_CHARS}"
        )
    # Fail loudly on anything the bounty reader might mangle: the entry
    # is plain ASCII prose, exactly two sentences, ending in a full stop.
    if not line.isascii():
        raise ValueError("entry must be plain ASCII")
    if line.count(".") != 2 or not line.endswith(".") or ". " not in line:
        raise ValueError("entry must be exactly two sentences ending in '.'")
    return line


def main() -> int:
    try:
        line = load_entry()
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line + "\n", encoding="utf-8")
    os.chmod(out_path, 0o644)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
