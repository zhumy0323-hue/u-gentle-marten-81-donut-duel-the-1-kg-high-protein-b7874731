"""Write one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt: exact amounts, timed steps with temperatures, two
glazes, and three fail-proof tips. At most 1000 characters.
"""

from pathlib import Path

RECIPE = """1 KG HIGH-PROTEIN DONUTS
Flour 1000g, instant yeast 12g, sugar 90g, salt 10g, eggs 2 (100g), warm milk 420ml (35C), soft butter 80g.
1. Mix flour, yeast, sugar and salt. Add eggs and milk; rest 20 min so the strong flour relaxes. Knead 10 min, add butter, knead 8 min to windowpane.
2. Proof 60 min at 28C until doubled. Roll 1.5cm thick, cut 8cm rings, rest 30 min.
3. Fry at 175C, 60-75s a side, until golden. Drain on a rack.
Glaze A: 150g icing sugar + 40ml milk + vanilla. Glaze B: 120g dark chocolate + 30ml cream, melted.
Tips: 1) Hold oil at 175C: cooler soaks grease, hotter burns the outside and leaves the middle raw. 2) Poke test: a dent that springs back slowly means ready; over-proofed rings collapse in the oil. 3) Fry a few at a time so the oil stays hot, and glaze while just warm so it sets instead of sliding off. Makes about 24 rings, soft inside with a crisp golden crust."""

def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 1000
    # characters, not only white space: the full recipe, ending in "\n".
    text = RECIPE + "\n"
    assert 1 <= len(text) <= 1000 and text.strip(), "recipe out of gate"
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8")

if __name__ == "__main__":
    main()
