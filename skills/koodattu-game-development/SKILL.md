---
name: koodattu-game-development
description: Making games that look, sound, and feel finished, covering design and core loops, game feel, game-style UI, visual effects, audio, art and animation, level design, genre rules, balance, and engine code (Godot, Unity, Unreal, Phaser, PixiJS, three.js). Use when building, designing, or improving any game or game feature, or when a game feels flat, silent, or unfinished.
metadata:
  version: "2.0.0"
---

# Game development

Covers making games: what makes them fun, how they look, sound, and feel,
and the code underneath. A game's website or store page is
`koodattu-product-ui-ux`; general code practice is
`koodattu-software-engineering`. To test whether an idea is fun before
building it properly, the user runs `/koodattu-game-prototype`.

**The bar:** a game feature is done when it looks, sounds, moves, reads, and
balances like part of a finished game, not when its logic works. Build the
feedback, sound, animation, and UI with the feature, in the same change.
The user's words set the scope: "a quick prototype" gets greybox, "make a
game" gets a finished slice, and a narrow fix stays narrow.

## Gotchas

- **Silent games.** Agent-built games often ship with no sound at all, or
  only gameplay sounds while every button, panel, and counter is mute. Every
  action and UI interaction gets a sound. With no recorded assets yet,
  generate stand-ins (ZzFX or jsfxr in a browser) and list them as
  stand-ins.
- **Menus that look like a web app.** System fonts, plain rectangles, stat
  cards in a grid, hard cuts between screens, and HUD numbers that change
  without moving. Game UI is themed, framed, animated, and has sound.
- **Programmer art left in silently.** Colored boxes and circles, or a mix
  of styles (pixel art next to smooth vector), shipped without saying so.
  Pick one direction; name every stand-in in the report.
- **One flat feedback value.** The same shake, particle count, and sound
  for a light tap and a killing blow. Scale feedback by the weight of the
  event; save the biggest effects for the biggest moments.
- **Juice that hides the game.** Constant shake, hit-stop on every small
  event, or a flash that covers the next threat. Feedback clarifies state;
  if it hides what the player must react to next, it's a bug.
- **Reskins instead of content.** An enemy with more health, a fire version
  of the ice ability, an upgrade that only adds 10%. Every option, enemy,
  and area needs its own verb, job, or rule.
- **Effects that don't belong to the art.** Sparks that start beside the
  sword, smoke off the muzzle, a spinning glowing circle as the "spell".
  Effects come from the contact point and follow a wind-up, impact, and
  fade-out.
- **Teaching with text walls.** A paragraph of instructions before play.
  Teach one thing at a time by letting the player do it where failing is
  cheap.
- **Moving things the player controls.** Recentering a camera the player
  steers, or gliding the character onto a spot. Only the player moves
  what the player controls.
- **Frame-rate dependent logic.** Movement without delta, `lerp(a, b, 0.1)`
  per frame, or physics in the variable update makes jumps and speeds change
  between a 60 Hz and a 144 Hz screen. Fixed step for logic, real time for
  effects.
- **Wrong engine version.** Godot 3 and 4, Phaser 3 and 4, and Unity's two
  input systems differ in core APIs. Read the version from the project
  first.

## Core rules

1. **Know the game before building:** the genre, the core verb, the
   fantasy (what the player should feel), the engine and version, and the
   target devices.
2. **Every action answers at once in sight, sound, and motion,** scaled
   by its weight. List the feedback, sound, and animation for each new
   action before writing it.
3. **One direction for art and audio.** Everything on screen and in the
   mix belongs to the same world; stand-ins are tracked and reported.
4. **Readability over spectacle:** at any moment one thing to look at, two
   at most, and the next decision always visible.
5. **Prove it by playing:** run the game, drive it with real input through
   start, fail, retry, and win, take screenshots at desktop and phone
   sizes, and report which sounds and art are new, reused, or stand-ins.

## Routing

| Situation | Read |
|---|---|
| Core loop, mechanics, abilities, enemies, progression, economy, difficulty, teaching the player | [references/design.md](references/design.md) |
| Making actions feel good: shake, hit-stop, tweens, squash, camera reactions | [references/feel.md](references/feel.md) |
| HUD, menus, buttons, health bars, damage numbers, inventory, settings, accessibility | [references/game-ui.md](references/game-ui.md) |
| Particles, impacts, explosions, spells, trails, shaders, glow | [references/vfx.md](references/vfx.md) |
| Sound effects, UI sounds, music, ambience, mixing | [references/audio.md](references/audio.md) |
| Art style, sprites, animation, palettes, generated or sourced assets | [references/art-direction.md](references/art-direction.md) |
| Level layout, pacing, gating, guiding the player | [references/level-design.md](references/level-design.md) |
| Genre rules: platformer, action combat, roguelite, sim, tower defense, cards, puzzle | [references/genres.md](references/genres.md) |
| State, physics, input, camera code, saves, multiplayer | [references/gameplay.md](references/gameplay.md) |
| Engine traps: Godot, Unity, Unreal, Phaser, PixiJS, three.js | [references/engines.md](references/engines.md) |
| Frame rate, hitches, phones, loading | [references/performance.md](references/performance.md) |
| Bots, determinism checks, automated screenshots, QA cheats | [references/testing.md](references/testing.md) |
