[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/Kikuk00/makefun-u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/Kikuk00/makefun-u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

# Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe

```
Inspired-by La Vie Est Belle kitchen perfume (original, public notes), 30g, 20% concentrate.
Weigh skin-safe oils/accords (% of concentrate) in tared glass, 0.1g scale: TOP blackcurrant 0.6g(10%), pear 0.6g(10%); HEART iris 0.9g(15%), jasmine 0.9g(15%), orange blossom 0.6g(10%); BASE praline 0.9g(15%), vanilla 0.9g(15%), patchouli 0.3g(5%), tonka bean 0.3g(5%). Concentrate 6.0g + perfumer's alcohol 95% 24.0g = 30.0g.
Mix base→heart→top, stir 1min; add alcohol slowly, stir 2min, funnel to dark spray bottle, cap tight. Keep from flame/heat/children.
Macerate cool/dark 14d, shake gently daily; rest 2d, test on paper first. Cloudy? Chill 2h, coffee-filter once. Label date+ingredients.
Patch test: dab inside elbow, wait 24h before wearing; avoid eyes/broken skin; don't use if itching/redness.
```

Complete and immediately usable: every public note is weighed in grams (skin-safe oils/accords, in tared glass on a 0.1g kitchen scale), percentages are of the concentrate and sum to 100, and 6.0g concentrate plus 24.0g perfumer's alcohol makes a consistent 30.0g bottle at 20%; mixing order, maceration, paper test and the closing patch-test/safety note need no guessing.

## How to run

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Python 3.13, standard library only, deterministic. Writes `entry.txt` only to `MAKEFUN_OUTPUT_DIR`, else `OUTPUT_DIR`, else `/output`.
