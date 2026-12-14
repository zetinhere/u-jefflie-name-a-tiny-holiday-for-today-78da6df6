#!/usr/bin/env python3
"""Name a Tiny Holiday for Today — make.fun entry.

Writes one invented tiny holiday (a name plus a one-line way to
celebrate it, at most 140 characters) to /output/entry.txt.

The holiday: Sock Puppet Summit Day. Everyone argues with
themselves; today the argument gets two delegates, a formal name,
and a polite settlement — with socks anyone already owns, so it
can actually happen today. The name is the joke and the ritual
in one: a summit, held on your hands.
"""

import os

HOLIDAY = (
    "Sock Puppet Summit Day: put a sock on each hand and let them "
    "politely settle one small argument you've been having with yourself."
)


def main() -> None:
    text = HOLIDAY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text.strip(), "entry must not be only whitespace"
    os.umask(0o022)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
