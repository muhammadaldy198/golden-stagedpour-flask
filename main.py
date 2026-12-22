# SPDX-License-Identifier: MIT
import os

# Golden Staged-Pour Decigram: 91g, 16.4g fragrance + 74.6g alcohol.
# Vanilla heaviest 3.3g, bergamot smallest 0.1g. Checkpoints 6.0/10.8/16.4.
RECIPE = (
    "Golden Staged-Pour Decigram, a J'adore-inspired perfume "
    "for one 91g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale, base first into 25g "
    "perfumer's alcohol: vanilla 3.3g, musk 1.6g, cedar 0.8g, "
    "blackberry 0.3g; checkpoint 6.0g, strip-test. Heart with "
    "25g more alcohol: jasmine 2.0g, rose 1.2g, "
    "lily-of-the-valley 0.5g, tuberose 0.4g, freesia 0.3g, "
    "plum 0.2g, orchid 0.1g, violet 0.1g; checkpoint 10.8g. "
    "Top with last 24.6g alcohol: pear 2.1g, magnolia 1.1g, "
    "melon 0.9g, peach 0.7g, mandarin 0.7g, bergamot 0.1g, "
    "smallest because it shouts; checkpoint 16.4g. If any "
    "supplier IFRA limit is lower, cut that note to the limit "
    "and top up alcohol. Shake daily week one, cure cool dark "
    "28 days; paper-test day 7 and 21, pear first, jasmine-rose "
    "heart, vanilla-musk trail; if sharp, rest seven more days. "
    "Patch test inner forearm 24 hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
