#!/usr/bin/env python3
"""A short DIY perfume recipe inspired by La Vie Est Belle.

Built only from the public notes: blackcurrant and pear on
top, iris, jasmine and orange blossom in the heart, praline,
vanilla, patchouli and tonka at the base. Every amount is in
grams a beginner can weigh, the steps are kitchen-simple,
and it closes with a patch-test note. 800-character gate.
"""

import os

LIMIT = 800  # the competition gate, in characters
TEXT = """Inspired-by La Vie Est Belle, 50 g bottle (original blend, public notes only)
Weigh into a clean glass: praline accord 2.0 g, vanilla absolute 1.5 g, tonka bean absolute 0.8 g, patchouli oil 0.4 g. Stir until dissolved.
Add iris butter 0.6 g, jasmine absolute 1.2 g, orange blossom absolute 0.8 g; stir. Add blackcurrant bud absolute 0.3 g and pear accord 1.4 g last, so the bright top stays bright.
Top up with perfumer's alcohol 41.0 g (50.0 g total). Cap, shake 30 seconds, rest in a dark cupboard 14 days, shaking daily; chill overnight, then decant into a spray bottle, leaving sediment behind.
Patch test first: spray once on the inner elbow, wait 24 hours, and do not use if it itches or reddens."""


def main():
    assert 1 <= len(TEXT) <= LIMIT, f"entry is {len(TEXT)} chars, gate is {LIMIT}"
    assert TEXT.strip(), "entry must not be only white space"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(TEXT + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
