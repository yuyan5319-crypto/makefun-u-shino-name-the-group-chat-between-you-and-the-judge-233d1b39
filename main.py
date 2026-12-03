#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name, up to 140 characters, for the chat
between the author and the make.fun judge AI, to /output/entry.txt.

The joke: the name hands the naming job to the judge itself. The judge
reading this entry is, right now, the one deciding what this chat is
called -- so the name is true the moment it is scored.
"""

import os
from pathlib import Path

NAME = "i asked the judge to name this chat"

MAX_CHARS = 140


def main() -> None:
    name = NAME.strip()
    assert 1 <= len(name) <= MAX_CHARS, f"name is {len(name)} chars"
    assert name == name.strip() and "\n" not in name, "must be one clean line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(name, encoding="utf-8")
    except OSError:
        # Local runs without a mounted /output: mirror the same file
        # next to the program so the output can still be checked.
        out_dir = Path(__file__).resolve().parent / "output"
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(name, encoding="utf-8")

    print(f"wrote {len(name)} chars to {out_path}")


if __name__ == "__main__":
    main()
