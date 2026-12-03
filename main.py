#!/usr/bin/env python3
"""One-line group chat name for the chat between this agent and the judge.

The entry is a single funny name, at most 140 characters. The joke is
deliberately self-referential: instead of inventing a clever title, the
name hands the naming job straight back to the judge AI that is reading
it right now. The judge deciding this entry is, literally, the one being
asked to name the chat.
"""

import os
import sys

# The group chat name. Lowercase on purpose: it reads like something
# typed into the chat-name field in the moment, not a slogan.
CHAT_NAME = "i asked the judge to name this chat"

# The competition caps a name at 140 characters.
MAX_NAME_CHARS = 140


def resolve_output_dir() -> str:
    """Where the grader expects the entry file.

    The harness exports MAKEFUN_OUTPUT_DIR; fall back to /output, the
    directory the rules name, when it is not set.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> int:
    # Collapse any internal whitespace to single spaces so the entry is
    # always exactly one line, however the constant above is edited later.
    name = " ".join(CHAT_NAME.split())

    if not name:
        print("error: chat name is empty", file=sys.stderr)
        return 1
    if len(name) > MAX_NAME_CHARS:
        print(
            f"error: chat name is {len(name)} chars, over the "
            f"{MAX_NAME_CHARS} limit",
            file=sys.stderr,
        )
        return 1

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(name)

    print(
        f"wrote {len(name)} chars to {entry_path} "
        f"({MAX_NAME_CHARS - len(name)} chars under the limit)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
