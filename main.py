#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes a single wallet-voiced Yelp review (at most 199 characters) to
entry.txt in the grader's output directory. The line pairs a one-star
rating and a "would not be sat on again" opener with two concrete
spending specifics a wallet would know first-hand: a January gym
membership visited only by direct debit, and a 2:13 a.m. impulse-buy
candle ironically named "Savings". It closes fond rather than cruel,
with the wallet admitting it is mostly receipts now.
"""

import os

LINE = (
    "★☆☆☆☆ Would not be sat on again: five years funding a $39/mo "
    "January gym he visits only by direct debit, plus a 2:13 a.m. "
    "$61 candle called 'Savings.' I love him, but I'm mostly "
    "receipts now."
)


def candidate_dirs():
    """Output directories to try, most preferred first."""
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(env_dir)
    dirs.append("/output")
    dirs.append(os.path.dirname(os.path.abspath(__file__)))
    return dirs


def write_entry():
    """Write LINE to entry.txt in the first directory that accepts it.

    Each attempt is isolated in its own try/except OSError so a
    read-only or missing location simply falls through to the next
    candidate. The output directory itself is never removed or
    altered beyond ensuring it exists; only entry.txt is written,
    with mode 0644. Returns True on the first successful write.
    """
    for directory in candidate_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(LINE)
            try:
                os.chmod(path, 0o644)
            except OSError:
                pass
            return True
        except OSError:
            continue
    return False


def main():
    # Gate self-check: one line, 1 to 199 characters, not only space.
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 199
    assert LINE.strip()
    write_entry()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
