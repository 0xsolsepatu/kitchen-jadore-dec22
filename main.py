"""Kitchen Perfumery: an original inspired-by J'adore recipe.

Writes one short recipe (under 900 characters) to /output/entry.txt.
The blend is built base-first so the musky vanilla dry-down anchors
the white-floral heart, while pear, melon and citrus stay bright
on top instead of turning soapy.
"""

from pathlib import Path

ENTRY = """Golden Hour Pear - an original inspired-by blend, not J'adore itself (30 ml spray)
Use cosmetic fragrance oils, or essential oil where you have it.
Base: musk 5 drops, vanilla 3, cedar 2, blackberry 1.
Heart: jasmine 5 drops, lily-of-the-valley 3, tuberose 2, freesia 2, rose 2, orchid 1, plum 1, violet 1.
Top: pear 4 drops, melon 3, magnolia 2, peach 2, mandarin 3, bergamot 3.
Carrier: 24 g perfumer's alcohol.
Mix: Put the base oils in a clean 30 ml glass spray bottle, add the heart oils, then the top oils, swirling gently after each layer. Pour in the alcohol slowly, cap, and roll the bottle between your palms for one minute. Rest it in a dark cupboard for 14 days, rolling once daily, then test one spray and give it a day before judging.
Patch test: dab a drop inside your elbow, wait 24 hours, and do not wear it if skin reddens or itches; keep away from eyes and flames.
"""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
