# Testing games

For proving a game works and stays balanced. A game that compiles proves
nothing about how it plays.

## Determinism first

- All gameplay randomness (spawns, loot, damage rolls, layouts, AI choices)
  comes from one seeded generator passed to the code that needs it, never
  the global one (`Math.random()`, `UnityEngine.Random`, Godot's global
  `randf()`). Cosmetic randomness (particles, pitch jitter) uses a separate
  generator, so changing an effect never changes a drop.
- Save the seed and generator state with the game, so reloading can't
  re-roll a reward. Daily content seeds from the UTC date.
- Logic runs at a fixed step. Check that the same inputs at forced 30, 60,
  and 144 fps give the same jump height, path, and score within a small
  tolerance.

## Rule checks

A deterministic check file that grows with each feature: timing windows,
odds tables, payouts happening exactly once, save migration from every
released save version, fairness rules (no unwinnable states). Run it
headless (Node for web games, `godot --headless` with GUT or GdUnit4,
Unity Test Runner in batch mode).

## Bots

Bots that play the real rules (skilled, average, careless) over several
seeds, asserting ranges rather than exact values, with a comment explaining
each bound ("careless bot clears stage 1 in at most 8 of 10 seeds"). Bots
run faster than real time and catch balance drift.

## Automated walk and screenshots

Walk every menu and mode automatically at desktop sizes (1280×720,
1920×1080) and a phone size (844×390 landscape), with zero console errors,
saving a screenshot of each screen and state. Include failure paths: a
missing asset, an error thrown mid-play, a corrupt save.

## QA hooks

Cheats behind a QA flag or URL parameter (`?qa=1`): invincibility, jump to
a level, spawn a given enemy, start from a seed, show a performance overlay.
Document them and keep them out of release builds.

## The human check

Ask the user to play, or to watch someone new play, and report where they
stopped, guessed, or got frustrated. Agent self-play can't judge fun.

Sources: Xyloforge/claude-game-skills `game-detail-bar` (MIT);
majidmanzarpour/threejs-game-skills `threejs-qa-release` (MIT).
Rewritten.
