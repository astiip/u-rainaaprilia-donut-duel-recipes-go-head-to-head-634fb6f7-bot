#!/usr/bin/env python3
"""Donut Duel entry: writes one complete donut recipe to /output/entry.txt.

Standard library only. Run: python3 main.py
"""

import os

RECIPE = """Stop scrolling - this is the donut that made my neighbours knock twice in one week: fluffy inside, crisp and golden outside, with a vanilla glaze that sets like glass.

DOUGH (12 donuts): 400 g bread flour, 7 g instant yeast, 50 g caster sugar, 6 g fine salt, 2 medium eggs (about 100 g), 180 ml warm whole milk (38C), 60 g unsalted butter, softened, 1 tsp vanilla extract.
GLAZE: 150 g icing sugar, 30 ml whole milk, 1/2 tsp vanilla extract, a pinch of salt.

1. Mix flour, yeast, sugar and salt. Add eggs, warm milk and vanilla; knead 8 minutes until smooth.
2. Knead in the butter a little at a time, 5 more minutes, until soft and elastic.
3. Cover and prove 60-90 minutes in a warm place until doubled in size.
4. Roll to 1.5 cm thick. Cut 12 rings (8 cm cutter, 3 cm hole). Rest 30-45 minutes until puffy.
5. Fry in oil at 175C, 60-90 seconds per side, until deep golden. Drain 2 minutes.
6. Whisk the glaze until smooth. Dip each warm donut, then rest 10 minutes to set. Eat the same day."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {len(RECIPE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
