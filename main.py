"""Kitchen Perfumery: an inspired-by La Vie Est Belle recipe.

Writes one short DIY perfume recipe to entry.txt in
$MAKEFUN_OUTPUT_DIR (or $OUTPUT_DIR, else /output). The recipe is an
original blend from the public notes only: blackcurrant and pear,
iris, jasmine and orange blossom, praline, vanilla, patchouli and
tonka bean. Every ingredient is weighed in grams and the batch adds
up to exactly 20.0 g, so a beginner can check the maths on a
0.1 g kitchen scale before mixing anything.
"""

import os


# Revision: v1 ran 977 characters, over the 800-character gate, so the
# recipe was tightened line by line -- shorter sensory checkpoints, the
# wear sequence compressed to fruit / powdery flowers / warm base, and
# the fix line reduced to one 0.1 g change at a time -- while keeping
# every public note, every gram amount and the 20.0 g total intact.
RECIPE = (
    "Praline-Iris Kitchen Spray - La Vie Est Belle-inspired, 20.0g\n"
    "Need: dark spray bottle, 0.1g kitchen scale, strip, skin-safe "
    "fragrance oils.\n"
    "Tare bottle on scale; weigh in perfumer's alcohol 17.0g.\n"
    "1 Base: praline 0.5g, vanilla 0.5g, tonka bean 0.3g, patchouli 0.2g. "
    "Swirl 20 sec: caramel-almond over earth.\n"
    "2 Heart: iris 0.5g, orange blossom 0.3g, jasmine 0.2g. Swirl: "
    "powdery iris tames praline, flowers lift it.\n"
    "3 Top: pear 0.3g, blackcurrant 0.2g. Cap, shake 20 sec: juicy "
    "fruit first.\n"
    "Macerate 7 days dark/cool, shake 5 sec daily; strip-test days 3+7. "
    "Wear 2 sprays, don't rub: fruit, powdery iris flowers, warm "
    "praline base.\n"
    "Fix next batch by 0.1g only: too sweet +patchouli; too powdery "
    "+pear; fades +praline.\n"
    "Patch-test inner elbow 24h; stop if irritated; avoid eyes, "
    "broken skin and flame."
)


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
