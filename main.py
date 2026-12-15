"""Kitchen Perfumery: an inspired-by La Vie Est Belle recipe.

Craft: built only from the public notes (blackcurrant/pear top;
iris/jasmine/orange blossom heart; praline/vanilla/patchouli/tonka
base), never claiming the proprietary formula. Amounts are weighable
on a 0.1g kitchen scale and internally consistent: 6.0g concentrate
(percentages sum to 100) plus 24.0g perfumer's alcohol = 30.0g at 20%.
Percentages are of the concentrate, stated in the text so nobody
scales them against the finished bottle. Mixing order (base, heart,
top, then alcohol), tared-glass weighing, 14-day maceration, paper
test and a closing patch-test/safety note make it followable by a
first-timer. The base
is heaviest because praline/vanilla carry the dry-down, while patchouli
and tonka stay at 5% each so they anchor without turning muddy.
"""

import os
from pathlib import Path

TEXT = """Inspired-by La Vie Est Belle kitchen perfume (original, public notes), 30g, 20% concentrate.
Weigh skin-safe oils/accords (% of concentrate) in tared glass, 0.1g scale: TOP blackcurrant 0.6g(10%), pear 0.6g(10%); HEART iris 0.9g(15%), jasmine 0.9g(15%), orange blossom 0.6g(10%); BASE praline 0.9g(15%), vanilla 0.9g(15%), patchouli 0.3g(5%), tonka bean 0.3g(5%). Concentrate 6.0g + perfumer's alcohol 95% 24.0g = 30.0g.
Mix base→heart→top, stir 1min; add alcohol slowly, stir 2min, funnel to dark spray bottle, cap tight. Keep from flame/heat/children.
Macerate cool/dark 14d, shake gently daily; rest 2d, test on paper first. Cloudy? Chill 2h, coffee-filter once. Label date+ingredients.
Patch test: dab inside elbow, wait 24h before wearing; avoid eyes/broken skin; don't use if itching/redness."""


def main() -> None:
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    assert TEXT.strip()
    out = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
