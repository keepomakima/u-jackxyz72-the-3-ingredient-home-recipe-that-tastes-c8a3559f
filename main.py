"""make.fun entry: The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one recipe line (136 characters) to entry.txt in the output
directory: mushrooms, butter and soy sauce, elevated by one exact
trick -- tearing the mushrooms and searing them undisturbed for
4 minutes until mahogany, then a soy splash off the heat.

Design (from the published judge brief, criteria in order):
1. One line, at most 160 characters, naming the three ingredients
   (mushrooms, butter, soy sauce) and the elevating trick
   (undisturbed sear, soy off the heat).
2. Appetite: "meaty, glossy, almost scallop-sweet" -- a result
   people can almost taste, ready in about 4 minutes tonight.
3. Specificity: exact technique and exact time (tear, undisturbed,
   4 minutes, mahogany, off the heat), no generic tasty claims.
4. Cookability: three ordinary supermarket ingredients, one pan,
   no special equipment.
5. Fine dining: the undisturbed sear gives the deep browning and
   glossy glaze of a restaurant mushroom dish, not steamed grey
   home mushrooms.

Stdlib-only (os, sys); no network; deterministic.
"""

import os
import sys

# Sear technique: tearing exposes rough edges that brown deeply, and
# leaving the mushrooms undisturbed lets a mahogany crust form instead
# of steaming; the soy splash off the heat glazes without scorching.

LINE = (
    "Tear mushrooms, sear undisturbed in butter 4 minutes until "
    "mahogany, splash soy sauce off the heat: meaty, glossy, "
    "almost scallop-sweet."
)


def main():
    out_dir = (
        sys.argv[1]
        if len(sys.argv) > 1
        else os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print("wrote %s (%d characters)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
