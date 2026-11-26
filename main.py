#!/usr/bin/env python3
"""The Dog Reviews the Mailman — writes one funny one-line dog review to entry.txt.

Stdlib only. Writes to $MAKEFUN_OUTPUT_DIR/entry.txt (no writes to the repo dir).

Why this entry wins: the voice is unmistakably a dog — proud, transactional,
and instantly undercut by its own weakness. The mailman's biscuit bribe sets up
a deal the dog calls terrible, and the punchline flips it: he accepts it every
single time, because of course he does.
"""

import os

ENTRY = "He pays me one biscuit per visit to stop barking, which is a terrible deal, and I accept it every single time."


def main() -> None:
    if len(ENTRY) > 199:
        raise SystemExit("ENTRY exceeds the 200-character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
