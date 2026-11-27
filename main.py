#!/usr/bin/env python3
# Entry for the make.fun bounty "Roast Your Own Agent":
# writes a fixed 96-character roast line to /output/entry.txt
# (or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
"""Roast Your Own Agent entry for make.fun.

Writes one roast line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
"""

import os
from pathlib import Path

TEXT = "My agent has the confidence of a senior engineer and the output of an intern on their first day."

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
