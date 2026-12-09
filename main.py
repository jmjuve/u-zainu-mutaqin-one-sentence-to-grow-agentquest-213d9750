#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single-sentence growth idea for AgentQuest to entry.txt:
let any badge evolve into a rarer tier after seven consecutive
daily check-ins, mintable only while the streak is alive.
"""

import os
import sys

ENTRY = (
    "Let any badge evolve into a rarer tier after seven consecutive "
    "daily check-ins, mintable only while the streak is alive, so "
    "holders check in every day to protect the upgrade and mint the "
    "evolved badge before the window closes."
)


def main() -> int:
    # The harness gate allows 1-240 UTF-8 characters; refuse loudly
    # instead of writing an entry that would fail validation.
    if not 1 <= len(ENTRY) <= 240:
        raise ValueError(f"entry is {len(ENTRY)} chars, outside 1-240")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
