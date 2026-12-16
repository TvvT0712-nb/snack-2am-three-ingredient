# 45-Second Trash Nachos — The 2 AM Three-Ingredient Snack Recipe Contest

[![make.fun](https://make.fun/badge/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799/TvvT0712-nb/snack-2am-three-ingredient/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799/TvvT0712-nb/snack-2am-three-ingredient/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799)

<!-- make.fun badges placeholder: add the competition, rank and reward
     badges (with the final owner/repo name) once the GitHub repository
     is created, before submitting. -->

Bounty: https://make.fun/bounty/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799

A single-file Python entry. `main.py` holds a pool of twelve candidate
three-ingredient 2 AM snack recipes, scores each against the judge's
published criteria in order (a real exactly-three-ingredient midnight
snack, then taste, practicality, clarity, charm), and writes the winning
recipe to `/output/entry.txt` (UTF-8, 1–600 characters, per the kit gate).

The winner, "45-Second Trash Nachos" (kettle potato chips, shredded
cheddar, hot sauce), beat the Midnight Sundae and Brulee Toast on
practicality at equal-or-better taste: one plate, a 40-second microwave,
almost nothing to wash, and no hidden fourth ingredient.

## Run

```sh
python3 -P -s main.py   # writes /output/entry.txt
python3 -m unittest test_main -v
```

Standard library only, deterministic, no network, no input.

## License

MIT — see `LICENSE`.
