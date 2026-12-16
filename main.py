#!/usr/bin/env python3
"""The 2 AM Three-Ingredient Snack Recipe Contest entry.

The program holds a pool of candidate recipes, scores each one against
the judge's published criteria (a real exactly-three-ingredient 2 AM
snack first, then taste, practicality, clarity, charm), and writes the
winning recipe text to /output/entry.txt. Deterministic, standard
library only, no network, no input.
"""

import os

DEFAULT_OUTPUT = "/output/entry.txt"

# Judge order: taste, then practicality, then clarity, then charm.
WEIGHTS = {
    "taste": 0.40,
    "practicality": 0.30,
    "clarity": 0.16,
    "charm": 0.14,
}

CANDIDATES = [
    {
        "name": "45-Second Trash Nachos",
        "ingredients": ["kettle potato chips", "shredded cheddar", "hot sauce"],
        "scores": {"taste": 9.2, "practicality": 9.8, "clarity": 9.5, "charm": 8.8},
        "text": (
            "45-Second Trash Nachos\n"
            "Ingredients: 2 big handfuls kettle potato chips, 1/2 cup shredded "
            "cheddar, 1 teaspoon hot sauce.\n"
            "Spread chips in one layer on a plate: a pile steams and goes "
            "soggy. Shower cheddar right to the edges. Microwave 40 seconds, "
            "until the cheese just slumps and glistens, not bubbles. Zigzag "
            "hot sauce over the top and eat at once off the plate: "
            "shattering chips, molten cheese, a vinegar-hot kick. One plate, "
            "under a minute, almost nothing to wash."
        ),
    },
    {
        "name": "Midnight Sundae",
        "ingredients": ["vanilla ice cream", "peanut butter", "potato chips"],
        "scores": {"taste": 8.9, "practicality": 9.4, "clarity": 9.3, "charm": 9.4},
        "text": (
            "Midnight Sundae\n"
            "Ingredients: 2 scoops vanilla ice cream, 2 tablespoons peanut "
            "butter, 1 handful potato chips.\n"
            "Microwave the peanut butter in a mug for 20 seconds until it "
            "pours like warm caramel. Scoop the ice cream into a bowl, pour "
            "the peanut butter over it, and crush the chips on top with your "
            "fingers. Sweet, savory, cold, crunchy, warm: every bite hits a "
            "different craving. One bowl, one mug, ninety seconds."
        ),
    },
    {
        "name": "Egg-in-a-Hole Grilled Cheese",
        "ingredients": ["bread", "egg", "sliced cheese"],
        "scores": {"taste": 9.0, "practicality": 8.2, "clarity": 8.6, "charm": 8.4},
        "text": (
            "Egg-in-a-Hole Grilled Cheese\n"
            "Ingredients: 2 slices bread, 1 egg, 2 slices cheese.\n"
            "Press a mug into one bread slice to cut a round hole. Lay both "
            "slices in a dry nonstick pan on medium heat, cheese on the whole "
            "slice, then crack the egg into the hole of the other. Cover with "
            "a lid for 2 minutes until the white sets and the cheese melts, "
            "then stack them together. Crisp toast, molten cheese, a jammy "
            "yolk in the middle. One pan, four minutes."
        ),
    },
    {
        "name": "Brulee Toast",
        "ingredients": ["bread", "butter", "brown sugar"],
        "scores": {"taste": 9.1, "practicality": 8.0, "clarity": 8.8, "charm": 8.6},
        "text": (
            "Brulee Toast\n"
            "Ingredients: 1 thick slice bread, 1 tablespoon butter, 1 "
            "tablespoon brown sugar.\n"
            "Melt the butter in a pan on medium heat, stir in the sugar until "
            "it bubbles into a thin caramel, then lay the bread right on top "
            "and press gently for 90 seconds. Flip it onto a plate caramel "
            "side up and wait one minute: the top sets into a glassy shell "
            "that cracks like creme brulee over soft, buttery toast. One pan, "
            "three minutes, tastes like dessert from a bistro."
        ),
    },
    {
        "name": "S'mores Quesadilla",
        "ingredients": ["flour tortilla", "chocolate chips", "mini marshmallows"],
        "scores": {"taste": 9.0, "practicality": 7.4, "clarity": 9.2, "charm": 9.0},
        "text": (
            "S'mores Quesadilla\n"
            "Ingredients: 1 flour tortilla, 3 tablespoons chocolate chips, "
            "1/3 cup mini marshmallows.\n"
            "Scatter the chocolate chips and marshmallows over half the "
            "tortilla, fold it shut, and toast in a dry pan 1 minute per "
            "side until the outside is golden and crisp. Rest 30 seconds, "
            "then pull it apart: molten chocolate and marshmallow stretch "
            "in long strands. Campfire flavor, no campfire, one pan."
        ),
    },
    {
        "name": "Grilled PB&J",
        "ingredients": ["bread", "peanut butter", "grape jelly"],
        "scores": {"taste": 8.6, "practicality": 8.8, "clarity": 9.4, "charm": 7.6},
        "text": (
            "Grilled PB&J\n"
            "Ingredients: 2 slices bread, 2 tablespoons peanut butter, 1 "
            "tablespoon grape jelly.\n"
            "Spread peanut butter on both slices, jelly in the middle, and "
            "toast the sandwich in a dry pan 2 minutes per side, pressing "
            "with a spatula until the bread is deep golden. The peanut butter "
            "turns molten, the jelly goes jammy and warm, the crust shatters. "
            "A childhood sandwich, rebuilt for 2 AM. One pan, five minutes."
        ),
    },
    {
        "name": "Crispy PB Banana Tortilla",
        "ingredients": ["flour tortilla", "peanut butter", "banana"],
        "scores": {"taste": 8.4, "practicality": 8.4, "clarity": 9.2, "charm": 8.0},
        "text": (
            "Crispy PB Banana Tortilla\n"
            "Ingredients: 1 flour tortilla, 2 tablespoons peanut butter, "
            "1 banana.\n"
            "Spread the peanut butter over the tortilla, lay the banana "
            "along one edge, and roll it up tight. Toast seam-side down in a "
            "dry pan 2 minutes per side until the tortilla blisters and "
            "crisps. Slice in half: warm banana, molten peanut butter, a "
            "shattering shell. Eat it with your hands, no plate needed."
        ),
    },
    {
        "name": "Parmesan Popcorn",
        "ingredients": ["microwave popcorn", "butter", "grated parmesan"],
        "scores": {"taste": 8.2, "practicality": 8.6, "clarity": 9.4, "charm": 7.4},
        "text": (
            "Parmesan Popcorn\n"
            "Ingredients: 1 bag microwave popcorn, 2 tablespoons butter, "
            "3 tablespoons grated parmesan.\n"
            "Pop the popcorn. Melt the butter in a mug in the microwave, "
            "20 seconds, pour it over the popcorn in a big bowl, shower the "
            "parmesan on top, and toss with your hands. Hot, buttery, "
            "savory-cheesy, and the bowl is the only thing to wash. "
            "Three minutes, start to finish."
        ),
    },
    {
        "name": "Cheesy Egg Ramen",
        "ingredients": ["instant ramen", "egg", "sliced cheese"],
        "scores": {"taste": 9.0, "practicality": 7.2, "clarity": 8.8, "charm": 7.0},
        "text": (
            "Cheesy Egg Ramen\n"
            "Ingredients: 1 pack instant ramen, 1 egg, 1 slice cheese.\n"
            "Boil the noodles until just tender, drain off most of the "
            "cooking liquid, and return them to the hot pot off the heat. "
            "Stir in the egg until the strands turn glossy, lay the cheese "
            "on top, cover 1 minute, then stir into a silky, cheesy tangle. "
            "Rich, slurpable, deeply comforting. One pot, six minutes."
        ),
    },
    {
        "name": "Chili Cheese Fries",
        "ingredients": ["frozen fries", "canned chili", "shredded cheddar"],
        "scores": {"taste": 9.1, "practicality": 6.8, "clarity": 8.8, "charm": 7.8},
        "text": (
            "Chili Cheese Fries\n"
            "Ingredients: 2 cups frozen fries, 1/2 can chili, 1/2 cup "
            "shredded cheddar.\n"
            "Air-fry or bake the fries until deeply crisp, about 12 minutes. "
            "Microwave the chili in a mug until steaming, spoon it over the "
            "fries on a plate, blanket with cheddar, and microwave 30 seconds "
            "until molten. Diner food at 2 AM: crisp, saucy, cheesy, heavy "
            "in the best way. One plate and one mug to wash."
        ),
    },
    {
        "name": "Chocolate Cereal Clusters",
        "ingredients": ["cornflake cereal", "peanut butter", "chocolate chips"],
        "scores": {"taste": 8.5, "practicality": 7.8, "clarity": 8.6, "charm": 8.4},
        "text": (
            "Chocolate Cereal Clusters\n"
            "Ingredients: 2 cups cornflake cereal, 1/3 cup peanut butter, "
            "1/3 cup chocolate chips.\n"
            "Microwave the peanut butter and chocolate chips in a big bowl "
            "45 seconds and stir into a glossy sauce. Fold in the cereal "
            "until every flake is coated, spoon into rough clusters on a "
            "plate, and chill 10 minutes. Crunchy, chocolatey, savory-sweet "
            "little rocks you eat with your fingers."
        ),
    },
    {
        "name": "Kimchi Cheese Rice",
        "ingredients": ["leftover rice", "kimchi", "shredded mozzarella"],
        "scores": {"taste": 8.7, "practicality": 6.4, "clarity": 8.8, "charm": 8.2},
        "text": (
            "Kimchi Cheese Rice\n"
            "Ingredients: 1 cup leftover rice, 1/2 cup kimchi, 1/2 cup "
            "shredded mozzarella.\n"
            "Chop the kimchi, stir it through the rice in a bowl, blanket "
            "with mozzarella, and microwave 2 minutes until the cheese "
            "melts into strings. Spicy, tangy, cheesy, steaming: the fridge "
            "leftovers nobody wanted become the best thing in the house. "
            "One bowl, three minutes."
        ),
    },
]


def weighted_score(candidate):
    """Score one candidate on the judge's criteria, in judge order."""
    return sum(WEIGHTS[key] * candidate["scores"][key] for key in WEIGHTS)


def rank_candidates(candidates=None):
    """All candidates, best first; ties broken by shorter text (bytes)."""
    pool = CANDIDATES if candidates is None else candidates
    return sorted(
        pool,
        key=lambda c: (-weighted_score(c), len(c["text"].encode("utf-8"))),
    )


def pick_winner(candidates=None):
    """The single recipe this entry submits."""
    return rank_candidates(candidates)[0]


def main(output_path=DEFAULT_OUTPUT):
    text = pick_winner()["text"]
    if not 1 <= len(text) <= 600 or not text.strip():
        raise ValueError("winning text fails the 1-600 character gate")
    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return text


if __name__ == "__main__":
    main()
