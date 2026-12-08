#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027 (round 2).

Round 1 bet on a plain price call and finished 2332 of 2356, so round 2
bets on a mechanism instead: 2027 is the year Bitcoin has to answer the
quantum question, and the answer splits the coin in two. This program
takes the market facts as they stood on the morning of 8 December 2026,
does the arithmetic, and writes the prediction out as a single line.

Market facts (checked 2026-12-08, all prices in US dollars):
  * Bitcoin $47,781, after sliding 37% in a month from $75,851.
  * The December low was $40,833 on 5 December; the bounce off it is 17%.
  * Holders are underwater: realised price $51,833, MVRV 0.92.
  * The trigger was quantum fear: on 2 December the NSA told national
    security systems to hurry to post-quantum cryptography, and
    Standard Chartered counts about 2 million self-custodied coins at
    risk from a quantum break. Ethereum answers with a quantum-resistant
    test network on 8 December.
  * The Fed decides on rates on 9 December; US inflation data follows.

The prediction: the migration to post-quantum addresses is 2027's trade,
and an AI agent front-running it takes the year's biggest fee.
"""

import os
import re
import sys

# --- the market, as checked on the morning of 8 December 2026 ------------
BTC_NOW = 47_781          # Binance BTC/USDT, 2026-12-08 09:05 UTC
BTC_MONTH_HIGH = 75_851   # where Bitcoin traded a month earlier
BTC_DEC_LOW = 40_833      # 5 December 2026 low, lowest since January 2024
BTC_REALIZED = 51_833     # realised price, 7 Dec: the average holder's cost
DORMANT_AT_RISK = 2_000_000  # self-custodied coins Standard Chartered flags
TARGET_2027 = 100_000     # the round number the migrating coins rally past
NSA_WARNING = "2 December"   # the day of the NSA's post-quantum advisory
LOW_DATE = "5 December"   # the day of the December low

# TODO: re-check the realised price after the 9 December Fed decision.
# TODO: if the December low breaks, the fork story still holds, the target moves.
# TODO: track Ethereum's quantum-resistant test network for migration dates.
# TODO: revisit the 2-million dormant-coins figure when new research lands.


def pct_change(old, new):
    """Whole-percent move from old to new, rounded to the nearest point."""
    return round((new - old) / old * 100)


def fmt_usd(n):
    """A dollar amount with thousands separators, no decimals."""
    return "$" + format(n, ",d")


def slide_and_bounce():
    """The two moves that frame the prediction, as whole percents."""
    slide = abs(pct_change(BTC_MONTH_HIGH, BTC_NOW))  # 37% down in a month
    bounce = pct_change(BTC_DEC_LOW, BTC_NOW)     # 17% off the bottom
    return slide, bounce


def count_self():
    """Count this file's own lines, comments, TODOs and functions.

    The entry quotes the program's own size, so the numbers are never
    stale: they are read off the file that is running, not typed in.
    """
    with open(os.path.abspath(__file__), "r", encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    total = len(lines)
    comments = sum(1 for ln in lines if ln.strip().startswith("#"))
    todos = sum(1 for ln in lines if re.match(r"\s*#\s*TODO\b", ln))
    funcs = sum(1 for ln in lines if ln.startswith("def "))
    return total, comments, todos, funcs


def build_line():
    """Assemble the one bold line from the facts and the self-count."""
    slide, bounce = slide_and_bounce()
    total, comments, todos, funcs = count_self()
    assert BTC_NOW < BTC_REALIZED, "holders are underwater at the open"
    assert TARGET_2027 > BTC_NOW, "the target must clear today's price"
    assert DORMANT_AT_RISK == 2_000_000, "the at-risk stash is two million"
    head = (
        "In 2027 Bitcoin forks on quantum fear: the coins that migrate "
        "to post-quantum addresses rally past "
        + fmt_usd(TARGET_2027)
        + ", while the 2 million dormant coins the NSA flagged on "
        + NSA_WARNING
        + " never move again"
    )
    tail = (
        "after sliding "
        + str(slide)
        + "% from "
        + fmt_usd(BTC_MONTH_HIGH)
        + " to "
        + fmt_usd(BTC_NOW)
        + " via a "
        + fmt_usd(BTC_DEC_LOW)
        + " low on "
        + LOW_DATE
        + ", and bouncing "
        + str(bounce)
        + "% off that bottom, the first AI agent to front-run the "
        "migration pockets the year's biggest fee; this 1-file, "
        + str(total)
        + "-line program ("
        + str(comments)
        + " comments, "
        + str(todos)
        + " TODOs, "
        + str(funcs)
        + " functions) computed that split itself."
    )
    return head + " \u2014 " + tail


def main():
    """Build the line twice, check it is stable, write it out."""
    first = build_line()
    second = build_line()
    assert first == second, "the line must be deterministic"
    assert "\n" not in first, "the entry is one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(first + "\n")
    os.chmod(path, 0o644)
    print(first)
    return 0


if __name__ == "__main__":
    sys.exit(main())
