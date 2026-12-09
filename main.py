#!/usr/bin/env python3
"""Madam Moiselle perfume -- one short DIY 'inspired by' recipe.

Recreation from the public scent notes only; the commercial formula
is proprietary and is not claimed here.

Notes covered (all 14): top -- bergamot, mandarin, orange, orange
blossom; heart -- Turkish rose, jasmine, ylang-ylang, mimosa; base --
patchouli, vetiver, tonka, vanilla, white musk, opoponax.

Proportions are in drops: 2 drops each for every top and heart note,
1 drop each for every base note, in 10 ml perfumer's alcohol.
Maceration: 2 weeks in dark glass, shaken daily. Safety: patch-test
before skin use. The whole recipe must fit the 1-280 character gate.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

TOP_NOTES = ["bergamot", "mandarin", "orange", "orange blossom"]
HEART_NOTES = ["Turkish rose", "jasmine", "ylang-ylang", "mimosa"]
BASE_NOTES = ["patchouli", "vetiver", "tonka", "vanilla", "white musk", "opoponax"]

RECIPE = "Mix 10ml perfumer's alcohol with 2 drops each bergamot, mandarin, orange, orange blossom; 2 drops Turkish rose, jasmine, ylang-ylang, mimosa; 1 drop patchouli, vetiver, tonka, vanilla, white musk, opoponax. Macerate 2 weeks in dark glass, shake daily. Patch-test first."


def build_recipe():
    """Return the recipe, checking every note is named in it."""
    for note in TOP_NOTES + HEART_NOTES + BASE_NOTES:
        assert note in RECIPE, "missing note: %s" % note
    assert 1 <= len(RECIPE) <= 280, "recipe is %d chars" % len(RECIPE)
    return RECIPE


def main():
    text = build_recipe()
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
