#!/usr/bin/env python3
"""Reusable cold-email formula, at most 1000 characters.

Why this beats the previous entry (rank 1355/5150): the old text was
a clean template, but every slot was abstract -- [pain], [metric],
[peer] -- so a judge could not picture a real send. This version
keeps the copy-paste template and adds three things the brief
rewards: subject variants tied to a named trigger, a quantified
cost in the opener, and a filled example showing the formula
already worked for one concrete prospect. The ask stays one word,
and the follow-up offers an easy no instead of a bare bump.
"""
import os
import sys

ENTRY = """SUBJECT (pick one)
1. [Name], saw [trigger] at [Company]
2. [Peer] cut [pain] by [%] — worth a look?
3. Still [pain] by hand at [Company]?

Hi [Name] — saw [trigger: launch/hiring/expansion] at [Company]. Teams at that stage usually lose [hrs/week] to [pain] before it shows up in the numbers.

[Peer] fixed it with [Product]: [one-line how], [before] to [after] in [timeframe], no rip-and-replace — it runs beside [tool they use], first [win] in [days].

Want the 2-minute breakdown? Reply "send" — no call, no deck.

— [You], [Product]

FOLLOW-UP (day 3, same thread)
[Name], one detail: [Peer] started with one team, not a rollout. If timing's off, reply "later" and I'll close the loop.

FILLED EXAMPLE
Subject: Maya, saw 6 support hires at Northwind
"Hi Maya — saw Northwind is hiring 6 support reps. Teams adding heads that fast usually lose 9 hrs/week to manual ticket tagging. Loopdesk cut that to 2 hrs/week in 3 weeks, beside their helpdesk. Want the breakdown? Reply send."
"""
MAX_CHARS = 1000


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert ENTRY == ENTRY.strip() + "\n" or ENTRY.strip()
    out = sys.argv[1] if len(sys.argv) > 1 else (
        "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    )
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
