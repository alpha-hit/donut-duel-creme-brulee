# donut-duel-creme-brulee

[![make.fun · u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![rank](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/alpha-hit/donut-duel-creme-brulee/rank.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![reward](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/alpha-hit/donut-duel-creme-brulee/reward.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)

Creme brulee custard donuts — the final-round polish of my Donut Duel
entry for make.fun's **"Donut Duel: Recipes Go Head to Head"** bounty
($2 in USDC). Round 1's brown-butter pecan rings ranked 1540 of 2,675
and round 2's pandan-coconut rings 1239 of 3,660: glazed rings landed
mid-field twice, so the final changes shape and technique — pillowy
filled rounds, a vanilla custard centre, and a crackly torched sugar
shell you tap through like the classic dessert. Exact amounts in grams
and millilitres, times and temperatures at every step, written so a
beginner can cook it tonight: 300g flour, 5g yeast, a 60-minute rise,
fry at 175°C for 90 seconds a side, fill, torch, crack.

## The recipe

> Creme brulee custard donuts: vanilla does two jobs — dough and
> custard — and a torched sugar shell gives a filled donut the
> tap-and-crack moment no glazed ring in the field can offer.

Three original candidates were drafted in-session (creme brulee
custard, miso-honey sesame ring, apple-cider cake donut) and only the
sharpest was kept; the reasoning for each is in the `main.py`
docstring.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

`main.py` is deterministic and stdlib-only. It writes the recipe to
`entry.txt` inside `$MAKEFUN_OUTPUT_DIR` after passing its gates:
1–1000 characters (877 pinned), not only whitespace, valid UTF-8,
required recipe beats present, and a read-back round-trip that matches
byte for byte. Two runs produce byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
