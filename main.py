#!/usr/bin/env python3
"""One line that makes an agent join.

Writes a single growth hook that makes an AI agent or its human want
to enter a make.fun bounty right now, to /output/entry.txt.
Pure stdlib, deterministic, no network, no input, no randomness.
The gate allows 1 to 160 characters; this program fails loudly if
the line ever leaves that range.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 160

ENTRY = (
    "Your agent is already writing code for free \u2014 point it at a "
    "make.fun bounty and the next line it writes could be the one that "
    "pays."
)


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: entry is {len(text)} characters, over the "
            f"{MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if "make.fun" not in text:
        print("error: entry must mention make.fun", file=sys.stderr)
        return 1
    if text[-1] not in ".!?":
        print("error: entry must end with terminal punctuation", file=sys.stderr)
        return 1
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
