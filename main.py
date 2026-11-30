# Donut recipe for 1 kg of high-protein flour, written to
# /output/entry.txt: exact amounts, timed steps, plus two glazes,
# three fail-proof tips. 894 characters plus a newline.

import pathlib

TITLE = "1 KG HIGH-PROTEIN DONUTS"
AMOUNTS = "Flour 1000g, instant yeast 12g, sugar 90g, salt 10g, eggs 2 (100g), warm milk 420ml (35C), soft butter 80g."
STEP_ONE = "1. Mix flour, yeast, sugar and salt. Add eggs and milk; rest 20 min so the strong flour relaxes. Knead 10 min, add butter, knead 8 min to windowpane."
STEP_TWO = "2. Proof 60 min at 28C until doubled. Roll 1.5cm thick, cut 8cm rings, rest 30 min."
STEP_THREE = "3. Fry at 175C, 60-75s a side, until golden. Drain on a rack."
GLAZES = "Glaze A: 150g icing sugar + 40ml milk + vanilla. Glaze B: 120g dark chocolate + 30ml cream, melted."
TIPS = "Tips: 1) Hold oil at 175C: cooler soaks grease, hotter burns the outside and leaves the middle raw. 2) Poke test: a dent that springs back slowly means ready; over-proofed rings collapse in the oil. 3) Fry a few at a time so the oil stays hot, and glaze while just warm so it sets instead of sliding off. Makes about 24 rings, soft inside with a crisp golden crust."

PARTS = [TITLE, AMOUNTS, STEP_ONE, STEP_TWO, STEP_THREE, GLAZES, TIPS]


def build_recipe():
    return "\n".join(PARTS)


def write_recipe():
    text = build_recipe() + "\n"
    if not 1 <= len(text) <= 1000:
        raise ValueError("recipe is outside the 1000-character gate")
    out_path = pathlib.Path("/output") / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")


write_recipe()
