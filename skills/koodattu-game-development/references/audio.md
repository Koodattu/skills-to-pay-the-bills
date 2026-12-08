# Sound and music

For sound effects, UI sounds, ambience, music, and the mix.

## Make a sound list with every feature

Before building a feature, list the sounds it needs, then source them in
the same change. In the report, say which sounds are new, which are reused,
and which are stand-ins.

- **Gameplay:** each attack weight, impacts by material (flesh, wood,
  metal, stone, water), jump and land, footsteps by surface, hurt, death,
  pickups, reload and empty click, abilities, enemy wind-ups.
- **UI (the part agents skip):** button hover, press, back, denied; panel
  open and close in the game's material; tab switch, slider tick, toggle;
  coin gain small and big, count-up ticks, purchase, level up; star pops
  rising in pitch; new record; timer warning; low-health heartbeat; game
  over sting; rarity reveals that sound bigger per tier.
- **World:** an ambience bed per area and time of day (wind, fire, crowd,
  crickets) with occasional one-shots spaced out.

Each UI sound pairs with the UI motion of the same moment.

## Sourcing

In order of preference:

1. **The user's own or licensed sounds,** or CC0 packs (Kenney, Sonniss GDC
   bundles, Freesound filtered to CC0, OpenGameArt). The user downloads them
   or points you at a folder. Never scrape sites or get around their bot
   protection.
2. **Designed sounds** layered from synthesis and CC0 recordings.
3. **Generated stand-ins from code** (ZzFX or jsfxr in a browser, a small
   synth elsewhere), so nothing is silent while real sounds are missing.
   For a retro or arcade style, synthesized sound can be the final sound.

Record each file's source, author, license, and processing in an `AUDIO.md`
or similar.

## Sound design

- **Layer impacts:** a sharp transient (the click or crack), a body (the
  thump), and a tail (debris, ring-out). Big hits get a low layer.
- **Variation:** two or three variants per repeating sound, picked at
  random, plus a small pitch and volume jitter (a few percent). The same
  sample repeated reads as a machine gun.
- **Match the visual:** the sound's attack lands on the same frame as the
  impact; its length matches the visible effect.
- **Weight:** bigger events get lower, longer, louder sounds; frequent
  sounds are quieter and shorter.
- **Silence is a tool:** the biggest moment (a boss entrance) gets a beat
  of quiet before it.

## Music

- One track per mood or area; menus, shop, and boss get their own.
- Loop seamlessly: loop a section the song repeats, never across the
  intro or outro. Play the intro once, then loop the body.
- Duck music under menus, pause, dialogue, and big moments, and resume from
  the same position.
- Stream long music rather than decoding it into memory.
- When the user generates music with a tool, write prompts that give the
  game, what the player is doing, the mood, the tempo in BPM, and "instrumental,
  seamless loop", without listing instruments.

## Mix and playback

- Separate buses and volume sliders for music, SFX, and voice, stored with
  the settings. Sliders map to decibels on a curve, not linearly.
- Leave headroom: summed sounds clip the master. A limiter on the master
  bus.
- A global voice limit and a per-sound rate limit, so a crowd of hits
  doesn't crackle.
- Pause all audio when the game pauses or goes to the background.
- In a browser, audio starts only after a user gesture: unlock it on the
  first tap or key and resume the audio context when the tab returns.
  Loading sounds never blocks the game from starting.
- Ducking restores the player's chosen volume, not a hard-coded value.

Sources: Xyloforge/claude-game-skills `game-detail-bar`, `sfx-guide.md`,
`music-guide.md` (MIT); gamedev-skills `audio-design` (Apache 2.0);
owoevan-dev/sfx-skill (MIT); PlayableIntelligence/game-creator
`game-audio` (MIT per skill metadata). Rewritten.
