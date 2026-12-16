# Reverse-optimisation log — snack-2am

Judge criteria (kit RULES, in order): exactly-three-ingredient 2 AM snack;
taste; practicality (plausibly at home, short steps, little cleanup);
clarity for a half-awake person; charm. Gate: /output/entry.txt UTF-8,
1–600 chars. Tie-break: fewer bytes. Blind round, no board visible
(3,936 submissions at research time), so the bar is the published brief.

## Round 1 — pool and local judge
Twelve original candidates written and scored (taste .40, practicality
.30, clarity .16, charm .14). Ranking: Trash Nachos 9.372 > Midnight
Sundae 9.184 > Brulee Toast 8.652 > Grilled PB&J 8.648 > Egg-in-a-Hole
Grilled Cheese 8.612 > S'mores Quesadilla 8.552 > PB Banana Tortilla
8.472 > Parmesan Popcorn 8.400 > Cereal Clusters 8.292 > Chili Cheese
Fries 8.180 > Cheesy Egg Ramen 8.148 > Kimchi Cheese Rice 7.956.
Ramen/kimchi/chili-fries lose on practicality and cleanup; s'mores on
marshmallow plausibility; brulee on stove time and caramel-pan cleanup.

## Round 2 — attack the winner
- Hidden fourth ingredient check found "salty" in three rival texts
  (contains "salt"); reworded to "savory" so no text can be misread as
  naming a fourth ingredient. A test now bans salt/pepper/oil/water/
  seasoning words in every candidate.
- Winner tightened 509 → 461 chars (bytes tie-break) keeping quantities,
  the single-layer anti-soggy technique, the 40-second cue, and the
  sensory close.

## Round 3 — head-to-head re-check, fresh eyes
- Vs Midnight Sundae: nachos win taste (molten savory + heat beats
  sweet at 2 AM) and practicality (one plate vs bowl + mug); sundae
  wins charm only, the last criterion.
- Vs Brulee Toast: taste near-tied; nachos win practicality by a wide
  margin (no stove, no burn risk, no caramel pan to scrub).
- Consistency fix: name says 45-Second, microwave step is 40 seconds,
  so the close now reads "under a minute" instead of "one minute".
- Tried and rejected: adding "eat with your fingers" (words, no gain);
  raising hot sauce to a tablespoon (less realistic as a drizzle);
  renaming to One-Minute (weaker hook, same claim).
- Fresh round after these changes found no further improvement:
  exactly three named ingredients, universal 2 AM pantry items, one
  plate, 40-second microwave, plain steps, memorable name, 465 bytes.
