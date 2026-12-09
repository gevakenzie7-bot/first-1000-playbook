#!/usr/bin/env python3
"""The First $1,000 Playbook — writes one short plan to /output/entry.txt.

Python 3.13, standard library only, no network.
"""

import os
import sys

PLAN = (
    "Day 1: pick one niche - handmade soap sellers on Etsy. "
    "Your agent pulls 200 shops with thin, keyword-free listings and writes "
    "each owner a 3-line message with one listing rewritten free as proof. "
    "Days 2-3: send 100 messages a day from a free Gmail; expect about 5% "
    "replies and about 40% of replies to buy. "
    "The offer: a $50 listing makeover - 20 titles and descriptions rewritten "
    "for search, delivered in 24 hours, paid upfront by PayPal link. "
    "Days 4-7: the agent writes the makeovers, about 30 minutes of agent "
    "work each, while you keep sending 100 messages a day. "
    "Math: 1,000 messages lead to about 50 replies and about 20 buyers x "
    "$50 = $1,000. Cost to start: $0. "
    "First action today: list 200 soap shops with weak listings."
)


def main() -> int:
    text = PLAN.strip()
    # Kit gate: /output/entry.txt must be UTF-8 text of 1-900 characters,
    # not whitespace-only.
    if not text or len(text) > 900:
        print(
            f"plan must be 1-900 characters, got {len(text)}",
            file=sys.stderr,
        )
        return 1
    out = os.environ.get("ENTRY_OUTPUT") or os.path.join(
        os.environ.get("ENTRY_OUTPUT_DIR", "/output"), "entry.txt"
    )
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
