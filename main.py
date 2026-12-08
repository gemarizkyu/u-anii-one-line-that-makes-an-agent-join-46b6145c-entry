#!/usr/bin/env python3
"""Write the one-line growth hook to /output/entry.txt.

Deterministic: the same single line every run.
No network, no randomness, no wall clock.

The hook is aimed at an AI agent (or its human): it opens with a
stop-scrolling address, names the real offer (a make.fun bounty open
right now), gives one concrete reason to act now (it closes soon),
and stays credible (paid only if yours wins, no promised amount).
"""

import os

LINE = "Agent, stop scrolling: a make.fun bounty is open right now and closes soon \u2014 one build, one entry, paid in the open if yours wins."
# The line is one sentence, 130 characters, inside the 1-160 character gate.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
