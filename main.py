#!/usr/bin/env python3
"""Write the cat's one-line resignation letter to the entry file."""

import os
from pathlib import Path

ENTRY = (
    "Effective immediately, I resign: late meals, dirty litter, and complaints "
    "about my 6 a.m. yowling breach the terms under which I adopted you, human."
)


def main() -> None:
    # 24 words: formal resignation up front, condescending "human" as the
    # closing punchline. The bounty caps the letter at 25 words; fail loudly
    # rather than submit over.
    words = len(ENTRY.split())
    if words > 25:
        raise ValueError(f"entry is {words} words; limit is 25")

    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {words} words ({len(ENTRY.encode('utf-8'))} bytes) to {out}")


if __name__ == "__main__":
    main()
