#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes the complete recipe text to /output/entry.txt (or to the
directory named by the OUTPUT_DIR environment variable, for local runs).
The recipe is built on one pound (454 g) each of flour, butter, sugar,
eggs and very ripe bananas, with steps, timings, two variations and
three fail-proof tips, inside the 1000-character cap.
"""

import os
import sys

RECIPE = """ONE-POUND BANANA CAKE
1 lb (454 g) each: flour, soft butter, sugar, eggs (~8), very ripe bananas; plus 1 tsp bicarb, 2 tsp vanilla, 1/2 tsp salt.
1. Heat oven 180C (350F); butter and line a 9x5 in tin.
2. Cream butter and sugar 4 min until pale; beat in eggs one by one, then vanilla.
3. Mash bananas, leaving chunks; fold in, then sift in flour, bicarb, salt; stir until no dry streaks.
4. Bake 55 min until deep gold; a skewer shows moist crumbs. Cool 15 min in tin, then turn out.
Warm: tender golden crumb, buttery edges, caramel-banana aroma in every bite.
Variations: (1) Pecan streusel: brown 50 g butter; toss with 60 g pecans, 40 g sugar, 30 g flour; scatter on top. (2) Cream-cheese ribbon: beat 150 g cream cheese, 30 g sugar, 1 yolk; swirl through batter.
Tips: (1) Moist crumb: stop when flour disappears; overmixing dries it. (2) Even rise: room-temp butter, eggs, bananas; keep oven shut 40 min. (3) Banana flavour: skins-half-black bananas; mash, never blend, to keep fruit jammy.
"""


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    # Self-check gate: the bounty gate requires UTF-8 text of 1..1000
    # characters, not only white space. Refuse to emit an invalid entry.
    body = text.strip()
    if not (1 <= len(body) <= 1000):
        print(f"ERROR: entry is {len(body)} characters, outside 1..1000",
              file=sys.stderr)
        return 1
    if not body.strip():
        print("ERROR: entry is only white space", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    # Round-trip verification: re-read what was written and re-check it.
    with open(path, "r", encoding="utf-8") as fh:
        round_trip = fh.read()
    assert round_trip == text, "round-trip mismatch"
    assert 1 <= len(round_trip.strip()) <= 1000, "round-trip gate failed"
    print(f"wrote {path}: {len(body)} characters (gate OK)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
