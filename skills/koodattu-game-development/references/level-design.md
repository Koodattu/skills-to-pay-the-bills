# Level design

For laying out levels, rooms, and worlds, pacing them, and guiding the
player.

## Build from the player's real metrics

Measure jump height and distance, run speed, dash length, and attack range
from the actual controller in the game, not from formulas. Gaps, ledges,
and corridors are sized from those numbers: comfortable, stretch, and
impossible on purpose. When the controller changes, recheck the levels.

## Blockout before art

Lay the level out in plain shapes and play it before any decoration. Art
on an unplayed layout is the most expensive thing to throw away.

## Teach, test, twist

- A new hazard or enemy first appears where meeting it is safe, then under
  light pressure, then combined with things the player knows.
- One idea per level or area, and it changes the rules (wind, darkness,
  rising water), not just the tiles.
- Alternate tension and rest; put a calm moment before a big fight and a
  reward after it.
- Optional harder routes carry better rewards.

## Guiding without walls

- Lead with light, contrast, landmarks, sightlines, and the shape of the
  space before invisible walls or arrows.
- Make exits and doors readable: lit and framed; locked ones look locked.
- Signpost irreversible moves (a one-way drop) before the player commits.
- Off-screen goals that matter get an edge-of-screen marker.

## Gating and soft-locks

- For keys, abilities, and switches, check order, not just connectivity:
  every gate's key must be reachable without passing that gate. Write a
  small check that walks the level graph with the player's abilities and
  confirms each goal is reachable in order.
- Two-way and one-way connections are recorded as such; a wrong direction
  passes the check on a broken level.
- Pits and falls cost some health and return the player to the last safe
  spot rather than ending the run, unless failure is the genre.
- Checkpoints sit before hard sections and feel like places (a shrine, a
  lantern that lights up).

## Generated levels

Generators give variety, not intent. Use authored rooms or chunks with
rules for how they connect, seed the generator so a level can be
reproduced, and validate every generated level (reachable exit, no
unwinnable state) before the player sees it.

Sources: gamedev-skills `level-design`, `procedural-gen` (Apache 2.0);
Xyloforge/claude-game-skills `game-detail-bar` genre guides (MIT).
Rewritten.
