# Game design

For what the player does and why it's fun: the loop, the options, the
challenge, the rewards, and the first minutes.

## Contents

- The core
- Options, enemies, and areas
- Progression, economy, and balance
- Difficulty and failure
- Teaching the player
- Pitching and specs

## The core

- **The core verb:** the one thing the player does most (jump, shoot, match,
  build, catch). It must feel good alone, in an empty room, before anything
  is built around it.
- **The core loop:** two to four steps the player repeats (fight, loot,
  upgrade, fight harder). Write it down. Every feature either feeds the
  loop or gets cut.
- **The fantasy:** what the player should feel (a nimble thief, a
  shopkeeper getting rich, a wizard bending physics). Art, sound, and
  feedback all serve it.
- **Hooks:** the one or two things that make this game this game and not
  the genre default. If the hook can be removed without anyone noticing,
  it isn't one.

## Options, enemies, and areas

- **Every player option does something new:** each ability, card, tower,
  unit, or tool gets its own verb (a turret, a decoy, a dash that leaves a
  trap, a wave that bounces off walls). An element swap or a bigger number
  isn't a new option. Keep a list of the verbs in use and check new ones
  against it.
- **Characters and classes differ in how they play,** not just in stats:
  a passive rule, a starting set, and a reason to pick each. If players only
  enjoy one, give the others depth (a combo, a payoff), not bigger numbers.
- **Enemies and obstacles each have a job and a warning:** the rusher, the
  shield that must be flanked, the sniper that punishes standing still. A
  recolor needs a real behaviour change.
- **Everything has a hook:** a readable silhouette, a signature color, some
  personality, one surprising detail. Generic archetypes fall flat.
- **Each area or level introduces one idea that changes the rules** (ice
  floors, darkness, a rising tide), with its own enemies, hazards, art, and
  music.
- **Big moments change the rules partway,** like a boss phase or a final
  round with a twist, not just more health.
- **Items and upgrades change how you play:** a rule, not +x%. They're
  visible in the world, come in levels, and the strongest cost the most.
- **Rarity tiers** use fixed colors everywhere (common, uncommon, rare,
  legendary) plus a shape or label. Legendaries are strange rather than
  bigger, truly rare, and arrive with a shimmer, a sound, and a banner.

## Progression, economy, and balance

- **Score rewards skill:** variety, precision, risk, and speed raise it;
  repetition and idling don't. End with a rank or medals.
- **Model the economy before tuning by feel.** Write a small simulator that
  plays the real rules with weak, average, and strong bots and prints what
  matters (pass rate, money over time, when each upgrade is owned). Tune
  against target times.
- **Scale costs and demands with progress** so nothing becomes free late.
- **Never take away earned progress.** Prefer optional risk the player
  chooses (a bonus for speed, double or nothing) over mechanics that
  confiscate winnings.
- **Choices over handouts:** a reward is a pick of two or three, each shown
  with what it does and what it replaces.
- **Goals are told up front:** a goal card at the start, progress in the
  pause menu.
- A harder mode or an assist mode keeps its own records.

## Difficulty and failure

- Introduce, test, twist: a new threat first appears where it's safe, then
  under light pressure, then combined with known ones.
- Alternate tension and calm; a boss follows a breather.
- Failure costs a bounded, recoverable amount, the retry is instant, and
  the fail screen names the cause with one fitting tip.
- Warnings match the real timing, and the same danger always looks and
  sounds the same.

## Teaching the player

- Control within one or two presses of the title screen; any intro is short
  and skippable.
- Teach one verb at a time by needing it, where failing costs nothing.
  Never two new things at once.
- Prompts sit in the world next to where they matter, show the player's
  actual binding, disappear once done, and return if the player is stuck.
- New things are introduced when first met, later in the game too.
- Tutorials happen once per player, are skippable for returning players,
  and a how-to-play page lives in the pause menu.
- Check it from a fresh save: real control within seconds, every
  first-time prompt shown exactly once. Then ask the user to watch someone
  new play and note where they stop or guess.

## Pitching and specs

For a design question, give two or three concrete pitches (one line each:
verb first, or genre plus twist) with a recommendation, before building
anything. A feature spec lists: the rules, the formulas with their
variables, edge cases, tuning values, which systems it touches, and how to
test it.

Sources: Xyloforge/claude-game-skills `game-detail-bar` (MIT);
Donchitos/Claude-Code-Game-Studios `brainstorm`, `design-review` (MIT);
majidmanzarpour/threejs-game-skills `threejs-gameplay-systems` (MIT).
Rewritten.
