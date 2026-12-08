# Genre recipes

Rules that only apply to one kind of game, on top of everything else. Read
the sections that fit; a game can mix several.

## Contents

- Platformer
- Action combat
- Roguelike and roguelite
- Sim, economy, idle
- Tower defense
- Card games and deckbuilders
- Puzzle

## Platformer

- Coyote time (a jump still works a few frames after leaving a ledge) and a
  jump buffer (a press just before landing counts). Zero coyote time when a
  jump fires, or double jumps sneak in.
- Variable jump height from how long the button is held; fall faster than
  you rise; a ceiling bump ends the upward phase.
- Landing has weight: squash, dust, a sound scaled by fall height, a small
  camera dip on big drops.
- The camera rests on the floor the player last stood on, eases between
  floors, looks ahead in the facing direction, and shows what's below over
  pits.
- Moving platforms carry the player by adding their movement, without
  flinging them when they leave.

## Action combat

- Every enemy attack has a wind-up that reads before it lands (pose, glow,
  sound), with one telegraph style used by every enemy.
- Ground telegraphs track the target until about 70% of the wind-up, then
  lock, so dodging is fair.
- Hit-stop scaled per move and per target (about 0.02 to 0.16 s), a flash
  on the victim, knockback, and a camera kick away from the hit.
- Damage numbers: bigger for crits, small and grey for blocked hits.
- The basic attack is a real combo (two or three hits and a heavier
  finisher); skills have slots with jobs (basic, movement, skill,
  signature).
- Off-screen and dark-area threats give tells (eyes, dust, a sound from that
  side).

## Roguelike and roguelite

- Floors from rooms with purposes: combat, shop, treasure, rest, elite,
  boss. Seeded, so the same seed gives the same floor.
- Rewards are a pick of two or three; replacing an item drops the old one
  instead of destroying it.
- Each stage is a new place with its own enemies, hazards, art, and music.
- Meta-progression gives options and knowledge, not just raw power that
  makes early stages trivial.
- Runs end fairly: deaths come from things the player could see and react
  to.

## Sim, economy, idle

- Goals per day or season told up front, with progress visible.
- Demands grow with the player's gear so nothing becomes free.
- Missing a goal costs a streak or bonus, never money already earned.
- Customers and timers show their patience visibly (a fuse that changes
  color).
- Upgrades come in visible levels; the strongest cost the most.
- Simulate the economy with weak, average, and strong bots before tuning
  by feel.

## Tower defense

- Tune enemy health growth and income growth together, against waves.
- Every tower has an enemy type that counters it, so no single tower wins.
- Validate the path after every placement in maze-building modes; never let
  the player sever the path.
- Default targeting to "first" (closest to the exit), not "closest to the
  tower".
- Wave spacing in game time, not frames.

## Card games and deckbuilders

- Cards are data, read by one effect interpreter.
- Move cards between zones atomically and by identity, never by value.
- Cap trigger resolution depth so A-triggers-B-triggers-A can't loop
  forever; resolve triggers in a defined order.
- Shuffle with Fisher-Yates from a seeded generator separate from visual
  randomness, so replays and undo stay exact.

## Puzzle

- Resolve match cascades in a loop until nothing matches.
- Decide special pieces before clearing, from the match shape.
- Undo restores the random state too, or players undo for better refills.
- Detect no-moves states and reshuffle without changing piece counts.
- Generated levels are checked by a solver, or generated backwards from a
  solved state.

Sources: Xyloforge/claude-game-skills genre guides (MIT); gamedev-skills
genre skills `platformer`, `roguelike`, `tower-defense`, `card-game`,
`puzzle` (Apache 2.0). Rewritten.
