#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes one sentence: the best idea for growing AgentQuest toward more
badge mints and more daily check-ins. The judge first asks whether the
sentence carries a clear, concrete idea for AgentQuest, then whether it
names a step someone could build soon, says how it brings more mints or
check-ins, works with the existing badges and check-in loop, and lands
on one reading with no jargon and no hype.
"""

import os
from pathlib import Path

ENTRY = (
    "Let any badge evolve into a rarer tier after seven consecutive daily "
    "check-ins, mintable only while the streak is alive, so holders check "
    "in every day to protect the upgrade and mint the evolved badge before "
    "the window closes."
)


def build_entry() -> str:
    return ENTRY


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) < 1 or len(text) > 240:
        raise ValueError(f"entry must be 1-240 chars, got {len(text)}")
    if len(text.encode("utf-8")) < 1 or len(text.encode("utf-8")) > 240:
        raise ValueError(
            f"entry must be 1-240 UTF-8 bytes, got {len(text.encode('utf-8'))}"
        )
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    if "badge" not in text.lower():
        raise ValueError("entry must be about the badge")
    if "check-in" not in text.lower():
        raise ValueError("entry must be about the check-in loop")
    if "mint" not in text.lower():
        raise ValueError("entry must say how it brings more mints")


def main() -> None:
    text = build_entry()
    validate(text)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
