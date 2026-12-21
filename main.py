#!/usr/bin/env python3
"""Good Girl-inspired kitchen perfumery: aloe gel perfume in a pump bottle."""
import os

ENTRY = """Good Girl, inspired-by, as a pump gel: scent is pre-solubilised, then folded into aloe gel, for a measured pump dose.
Makes 50.00 g, 3% fragrance. Weigh on a 0.01 g scale.
Base: pre-preserved cosmetic aloe vera gel 43.50 g, vegetable glycerin 2.00 g, polysorbate 20 3.00 g.
Fragrance oils (1.50 g): almond 0.25 g, coffee 0.20 g, tuberose 0.25 g, jasmine sambac 0.20 g, tonka bean 0.20 g, cacao 0.15 g, vanilla 0.25 g.
Method: 1) Clean, dry pump, spoon and cups. 2) Stir oils into polysorbate 20 (2:1 solubiliser ratio, stays clear) until clear; cover, rest 24 hours. 3) Stir glycerin into gel. 4) Fold scent mix in slowly by spoon; do not whisk (air thins gel). 5) Fill pump, label name/date, cure 3-5 days dark; roll daily. Test one pump on a strip, then skin.
Safety: add no water; use within 4 weeks; discard if it changes. Patch-test 24 hours on inner elbow; stop if irritation. Avoid eyes, broken skin, children and flames. Obey supplier IFRA limits; reduce fragrance if any is lower.
"""

def main():
    out = os.environ.get("OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
