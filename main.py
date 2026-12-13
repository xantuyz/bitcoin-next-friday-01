#!/usr/bin/env python3
"""Entry for make.fun: Bitcoin Next Friday: One Number, One Reason.

Writes one line to entry.txt in the output directory: an exact BTC
price call for Friday, Dec 18, 2026, plus the single reason behind it.
Standard library only, no network.
"""

import os
import sys

# Spot sat near $47.6k on Dec 13 while the weekly options expiring on
# the morning of Friday, Dec 18 carried max pain well above spot.
# The call sits below that level: expiry hedging pulls price up
# toward the crowded call strikes, but the broader downtrend and a
# heavy macro week keep it from reaching them.
LINE = (
    "$49,700 on Friday, Dec 18, because sellers of that morning's "
    "expiring weekly calls must keep buying BTC as it climbs toward "
    "their strikes."
)


def output_dir():
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def check(line):
    """Gate self-check: one line, 1-160 chars, one exact dollar figure."""
    assert line.strip(), "entry line is empty"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 160, f"entry is {len(line)} chars, gate is 1-160"
    assert line.count("$") == 1, "entry must carry exactly one dollar figure"


def main():
    check(LINE)
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    # Read back what landed on disk and verify it matches the call.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE + "\n", "entry.txt does not match the intended line"
    check(written.rstrip("\n"))


if __name__ == "__main__":
    main()
