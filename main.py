#!/usr/bin/env python3
"""One Emoji for the Market Today -- make.fun entry.

The program writes exactly one emoji to /output/entry.txt: nothing else,
no words, no newline. The emoji is the entry; the judge compares it
against the other entries two at a time.

The pick: BLOOD DROP (U+1FA78).

Why this emoji, for today (6 December 2026):
- Bitcoin flash-crashed from near $59,600 on 3 December to about $41,700
  late on 5 December, falling roughly 13% in about 35 minutes.
- About $3.62 billion of leveraged positions were liquidated in 24 hours,
  roughly 497,000 traders wiped out, almost 87% of them long.
- Bitcoin closed below $50,000 for the first time since August 2024, the
  whole crypto market fell back below $2 trillion, and the Fear & Greed
  Index sat at 8 out of 100: extreme fear.
- The trigger was a post-quantum cryptography scare: the NSA, CISA and
  the White House cyber office warned that AI advances could affect the
  encryption securing blockchains, and the market spent the week asking
  whether a quantum computer could one day break Bitcoin.

The market today is not just down. It is a bloodbath: forced sellers
selling into forced sellers, half a million traders liquidated, the
tape red from top to bottom. One drop of blood says exactly that, in a
single glyph, at a glance.

Why not the obvious chart-down emoji: a falling chart fits any red day
and says nothing about this one. A skull says the market is dead, which
is generic too. The blood drop is the joke that only lands today, on
the day the market bled $3.6 billion of leverage in a day.

The choice is fixed here on purpose. The competition takes no
environment secrets and the entry may not read anything from the
network, so the market read is baked in at build time from the
checked prices above, not fetched at run time.
"""

import os

# The entry: exactly one emoji, U+1FA78 DROP OF BLOOD.
EMOJI = "\U0001FA78"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The grader reads /output/entry.txt; create the directory if the
    # sandbox has not made it yet.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write the single emoji with no trailing newline and no other
    # characters: the file must hold one emoji and nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    # Self-check: the entry must be exactly one emoji, no newline and
    # nothing else. Failing here is better than shipping a malformed
    # entry, so read it back and compare against the chosen emoji.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        if f.read() != EMOJI:
            raise SystemExit("entry.txt is not exactly one emoji")
    print("wrote entry.txt: one emoji")


if __name__ == "__main__":
    main()
