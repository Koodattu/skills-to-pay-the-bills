# Game feel

Juice makes a mechanically correct action feel good. Add it after the
action works, attached to discrete events (hit, land, pickup, death).

## Contents

- Feedback by importance
- Screen shake: the trauma model
- Order of work
- Example stacks
- Camera feel
- Rules
- Accessibility settings

## Feedback by importance

Define small, medium, and large presets and assign each event one. A
footstep gets a sound; a heavy hit gets sound, flash, particles, shake, and
hit-stop. Juicing everything equally makes the big moments flat and causes
nausea.

| Tool | Use |
|---|---|
| Flash | Tint the hit sprite white for 1 to 3 frames, then tween back |
| Hit-stop | A brief pause on contact, once per impact; optionally only attacker and target |
| Screen shake | Trauma model below; impacts and explosions only |
| Squash and stretch, pop | Eased tween with overshoot on landing, pickups, UI pops |
| Knockback | Short clamped impulse away from the hit, with a brief control lockout |
| Particles | A short pooled burst at the contact point |
| Damage numbers | Rise, fade, and ease out, with a little random horizontal drift |
| Anticipation | A short wind-up before big actions and a settle after |

## Screen shake: the trauma model

Keep one `trauma` value from 0 to 1. Events add to it; it decays by about
1.0 to 1.5 per second. Shake amount is `trauma²`, so small events barely
move the screen and big ones hit hard, and shake always ends. Offset and
rotation are `max * shake * noise(t)`, sampled from smooth noise or summed
sines, never a new random value each frame (that buzzes). Starting ranges:
8 to 16 px offset, 0.05 to 0.12 rad roll, 0.15 trauma for a light hit, 0.8
for a heavy one.

## Order of work

Fix these in order; each depends on the one before:

1. **Response time:** the primary action shows a visible change within a
   frame or two (under about 50 ms locally). No juice hides a laggy
   control.
2. **The player's own motion:** acceleration, easing, overshoot.
3. **Contact feedback:** flash, squash, hit-stop at the moment of impact.
4. **Camera:** shake, kick, and zoom that amplify contact without hiding
   the field.
5. **Sound in sync:** the sound fires on the same frame as the visual.

## Example stacks

| Event | Stack |
|---|---|
| Pickup | Pop and fly to the counter, counter bump, pitch-varied chime, trauma 0.15 |
| Player hit | Hit-stop 70 ms, trauma 0.4, flash, HUD pulse, rumble |
| Enemy killed | Hit-stop 40 ms, trauma 0.3, flash, burst, pitch-varied boom |
| Dash or boost | FOV or zoom punch, stretch, whoosh, light rumble |
| Jump and land | Stretch on takeoff, squash and dust on landing, trauma 0.2 on hard landings |
| Explosion | Hit-stop 90 ms, trauma 0.7, short white flash, zoom punch, heavy rumble |

Starting points, not targets: tune per game.

## Camera feel

- Never lock the camera to its target: ease toward it by `1 - exp(-k * dt)`
  and look ahead in the direction of movement, more when moving fast.
- The camera reacts to events (trauma shake, a kick away from the hit, a
  zoom punch on the biggest moments); the HUD never shakes with it.
- A camera the player steers is theirs: event shake is fine because it
  returns exactly to where they left it, but never recenter, zoom, or swing
  it for them.
- Slow motion and long freezes only where the game holds a steady frame
  rate and the genre expects them (action, fighting). In browser and casual
  games they read as lag; make the big moment big with a zoom punch, shake,
  and one heavy sound instead.
- Narrow and portrait screens get their own camera distance or zoom.
- Scenery between the camera and the player fades out.

## Rules

- Ease every movement of effects and UI; linear motion reads robotic.
  Overshoot for pops, bounce and elastic only for cartoon styles.
- Effects never change the simulation: shake the camera offset, squash a
  visual child, not the collider.
- Effects never block input for long; a freeze or animation the player
  can't cancel costs responsiveness.
- Every effect returns to rest: shake decays, scale returns to 1, tints
  clear, even when interrupted by death, restart, or scene change.
- Overlapping hit-stops and slow-motion combine by a defined rule and
  restore the previous time scale.

## Accessibility settings

- Screen shake intensity, 0 to 100%.
- Reduce or disable flashing; never more than three large flashes in any
  one second.
- Reduce camera motion (no roll or zoom punches).
- Essential information survives with effects off and sound muted.

Sources: gamedev-skills/awesome-gamedev-agent-skills `game-feel` and its
`feedback-recipes.md` (Apache 2.0); Xyloforge/claude-game-skills
`game-detail-bar` (MIT); majidmanzarpour/threejs-game-skills `game-feel.md`
(MIT); our backup `game-feel`. Rewritten.
