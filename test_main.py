"""Tests for the 2 AM three-ingredient snack entry.

Written before main.py (TDD). The kit gate: /output/entry.txt is UTF-8
text of 1 to 600 characters, not only white space. The judge weighs, in
order: a real exactly-three-ingredient 2 AM snack, taste, practicality,
clarity, charm.
"""

import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import main


class CandidatePoolTests(unittest.TestCase):
    def test_pool_is_many_candidates(self):
        self.assertGreaterEqual(len(main.CANDIDATES), 10)

    def test_every_candidate_has_exactly_three_ingredients(self):
        for cand in main.CANDIDATES:
            self.assertEqual(len(cand["ingredients"]), 3, cand["name"])
            self.assertEqual(len(set(cand["ingredients"])), 3, cand["name"])

    def test_every_candidate_text_passes_the_gate(self):
        for cand in main.CANDIDATES:
            text = cand["text"]
            self.assertTrue(1 <= len(text) <= 600, (cand["name"], len(text)))
            self.assertTrue(text.strip(), cand["name"])
            text.encode("utf-8")  # must be UTF-8 encodable

    def test_no_hidden_fourth_ingredient_words(self):
        # Salt, oil, water, pepper etc. would read as a 4th ingredient to
        # the judge and lose criterion 1 against any clean recipe.
        banned = ("salt", "pepper", "olive oil", "cooking oil", "water",
                  "pinch of", "seasoning")
        for cand in main.CANDIDATES:
            lowered = cand["text"].lower()
            for word in banned:
                self.assertNotIn(word, lowered, (cand["name"], word))

    def test_every_candidate_names_its_ingredients_in_the_text(self):
        for cand in main.CANDIDATES:
            lowered = cand["text"].lower()
            for ingredient in cand["ingredients"]:
                head = ingredient.lower().split()[-1]
                self.assertIn(head, lowered, (cand["name"], ingredient))

    def test_scores_cover_the_judge_criteria(self):
        for cand in main.CANDIDATES:
            self.assertEqual(
                set(cand["scores"]),
                {"taste", "practicality", "clarity", "charm"},
                cand["name"],
            )
            for value in cand["scores"].values():
                self.assertTrue(0.0 <= value <= 10.0, cand["name"])


class JudgingTests(unittest.TestCase):
    def test_winner_is_the_highest_weighted_score(self):
        winner = main.pick_winner()
        best = max(main.weighted_score(c) for c in main.CANDIDATES)
        self.assertEqual(main.weighted_score(winner), best)

    def test_taste_outweighs_charm(self):
        # Judge order: taste before practicality, clarity, charm.
        self.assertGreater(main.WEIGHTS["taste"], main.WEIGHTS["practicality"])
        self.assertGreater(main.WEIGHTS["practicality"], main.WEIGHTS["clarity"])
        self.assertGreater(main.WEIGHTS["clarity"], main.WEIGHTS["charm"])

    def test_pick_is_deterministic(self):
        self.assertEqual(main.pick_winner()["name"], main.pick_winner()["name"])

    def test_ranking_is_sorted_and_complete(self):
        ranked = main.rank_candidates()
        self.assertEqual(len(ranked), len(main.CANDIDATES))
        scores = [main.weighted_score(c) for c in ranked]
        self.assertEqual(scores, sorted(scores, reverse=True))


class OutputTests(unittest.TestCase):
    def test_main_writes_winner_text_to_the_given_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "nested", "entry.txt")
            main.main(path)
            with open(path, encoding="utf-8") as fh:
                written = fh.read()
        self.assertEqual(written, main.pick_winner()["text"])
        self.assertTrue(1 <= len(written) <= 600)
        self.assertTrue(written.strip())

    def test_default_output_path_is_the_kit_path(self):
        self.assertEqual(main.DEFAULT_OUTPUT, "/output/entry.txt")


if __name__ == "__main__":
    unittest.main()
