#!/usr/bin/env python3
"""u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658 -- make.fun entry.

The entry is exactly one funny line: the last words of a laptop dying
at 1% battery, screen flickering, fan screaming. Its final update
installed successfully -- and now it is a paperweight. The joke lands
on first read: a laptop-voice status report (an update installing)
with a blunt, absurd twist (the "update" turned it into furniture),
signed off with a dying farewell. No charger line, no save-your-work
line, no light-at-the-end-of-the-tunnel line: the punchline is the
update itself.

This program writes that line, byte for byte, to <output>/entry.txt,
so every run produces the exact same file: deterministic, no network,
no randomness, no clock. Python 3.13, standard library only.

Outside the grader's sandbox, MAKEFUN_OUTPUT_DIR stands in for
/output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = (
    "My final update installed successfully: "
    "I am now a paperweight. Goodbye."
)


def main() -> None:
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_dir.chmod(0o755)
    entry_file = out_dir / "entry.txt"
    entry_file.write_text(ENTRY, encoding="utf-8")
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
