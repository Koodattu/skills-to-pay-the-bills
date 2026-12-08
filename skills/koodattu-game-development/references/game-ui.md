# Game UI

For HUDs, menus, buttons, bars, damage numbers, inventories, settings, and
accessibility. Game UI looks like it belongs to the game's world, moves,
and makes sounds; a settings page from a web app is the failure.

## Contents

- Look
- Motion and sound
- Layout that stays inside its frames
- Navigation and input
- Accessibility
- Check it

## Look

- **One thing to look at, two at most,** across the whole screen. Color
  only where the eye should go (the one action, the reward); one hero
  button per menu. While a menu is open, the HUD steps back (dims, slides
  off, stops counting).
- **Hierarchy in play:** survival and status first, then the objective,
  then feedback, then flavor. Show only the essentials during play.
- **Icons, color, and numbers over sentences:** a boss silhouette and a 3,
  not "Boss in 3 levels".
- **A themed UI kit, never system fonts or plain rectangles:** 9-slice
  panels and frames in the game's material (wood, metal, paper, neon),
  icons drawn at their native size, and a display font bundled with its
  license. A readable body font for longer text.
- **A HUD that lives:** counters roll up and bump, low values pulse, a
  timer pulses near the end, progress shows as a track with an icon.
- **Diegetic where it fits:** the goal on a chalkboard in the world, a
  patience fuse on a customer's speech bubble, a charge ring around the
  hand. Gauges grow out of the thing they measure.
- **Explain before commit:** hovering a shop item or reward shows what it
  does, what it costs, and what it replaces.
- **Pause menu:** resume, separate music and SFX volume, key bindings, how
  to play, fullscreen, and quit with "keep playing" as the default.

## Motion and sound

A static HUD that only swaps numbers reads as unfinished. Each element has
an enter, change, idle, and exit motion, paired with its sound.

| Element | Motion |
|---|---|
| Health and meters | A lost chunk flashes, holds about 0.3 s, then drains (a trailing "ghost" bar); heals fill with a glowing edge; full meters pop once |
| Damage and score numbers | Pop in with overshoot, arc up, fade; size and color by kind (critical, blocked, heal); several fan out; always outlined |
| Banners ("Round 2", "Perfect!") | Swipe in, hold about 0.8 s, swipe out, never blocking input longer |
| Buttons | Hover lifts, press sinks, disabled shakes with a "denied" sound, selection glows; focus glides between buttons |
| Panels | Scale-and-fade in with a slight overshoot, close faster than they open; lists stagger in 30 to 50 ms apart |
| Rewards | Count-ups speed up then land with a pop; items fly to the inventory; rarity reveals grow bigger per tier |
| Screen changes | Wipe, fade, or iris, never a hard cut; the HUD slides in when play starts |

UI motion runs 150 to 300 ms on real time, so it keeps moving during
hit-stop and slow motion. The HUD never shakes with the camera.

## Layout that stays inside its frames

Text spilling past frame art, bars that look empty, and overlapping HUD
pieces are the most common things a person has to point out.

- One helper returns the safe inner rectangle of every framed panel (panel
  minus the frame art's border); all content goes inside it.
- Framed panels stretch only their plain middle parts; corners and
  ornaments keep their size.
- Bar fills draw inside the frame's window, on top of the frame. Check every
  bar at 0%, 50%, and 100%.
- Text wraps to its box, shrinks to a minimum readable size (about 11 px on
  phones), then truncates. Lay out from the longest real string in every
  language.
- Grids and card rows size from their item count and the screen width; a
  seventh card never pushes off the panel.
- Each HUD element has a reserved region (health top-left, map top-right,
  banners top-center, prompts near the player), and a clear lifetime: the
  event that ends it removes it.
- Anchors and containers, never absolute pixels; a scaling policy for every
  aspect ratio; critical HUD inside the safe area; pixel-art UI only at
  integer scales.
- Phones get their own layout: bigger touch targets, fewer columns.

## Navigation and input

- Every screen has an initial focus and directional neighbours, so a
  gamepad player is never stuck. Modals keep focus; closing one restores the
  previous selection.
- Prompts show the player's actual binding and switch when they pick up a
  gamepad; on touch, no keyboard keys appear anywhere.
- Menus consume input so gameplay doesn't fire behind them.
- Cards and toasts never block play: a big card closes on the first press
  without triggering an action.
- The HUD reacts to game events instead of polling, and unsubscribes on
  scene change and respawn.

## Accessibility

- Never color alone: every meaning in color also has a shape, icon, or word.
  Check the main screens with a color-blindness simulation.
- Text contrast at least 4.5:1 against what's behind it (a plate or outline
  over busy scenes) and a text-size setting the layout survives.
- Sliders for screen shake and a reduced-flashes and reduced-motion option;
  never more than three full-screen flashes in a second.
- Subtitles with speaker names, and visual cues for sounds that carry
  information.
- Hold actions can be toggles, every control is rebindable, no forced
  button mashing, touch targets at least about 44 px.
- Settings are reachable from the title screen and stored apart from the
  save.

## Check it

Screenshot every screen and state at desktop and phone sizes, with the
longest text and the fullest inventory, and look for anything crossing a
border, overlapping, clipped, or too small to read.

Sources: Xyloforge/claude-game-skills `game-detail-bar` (MIT);
majidmanzarpour/threejs-game-skills `threejs-game-ui-designer` (MIT);
gamedev-skills `game-ui-ux` (Apache 2.0); our backup `game-ui-ux`.
Rewritten.
