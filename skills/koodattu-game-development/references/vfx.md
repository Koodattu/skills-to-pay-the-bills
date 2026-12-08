# Visual effects

For particles, impacts, explosions, spells, trails, shields, pickups, and
shader effects. Shake, hit-stop, and squash belong to game feel, not here.

## Timing: every signature effect has beats

1. **Anticipation:** energy gathers where the effect starts (a glow in the
   hand, particles sucked inward, a muzzle charge).
2. **Telegraph:** for anything dangerous, a readable shape showing where it
   will land (a ring, a lane, a cone), lasting as long as the real wind-up.
3. **Impact:** the peak. A one- to three-frame flash, the biggest shape,
   paired with hit-stop and the sound's attack on the same frame.
4. **Sustain:** what lingers (fire, smoke, a shockwave expanding).
5. **Dissipate:** it fades, slows, and settles; debris lands and stops.

Small routine effects (a pickup, a footstep puff) can skip the telegraph
and sustain, but still have a start, a peak, and a fade. Nothing just
appears and disappears.

## Shape, value, and color

- **Shape and value first.** An effect must read as a clear dark-to-bright
  shape with glow turned off. Bloom on top of a mushy shape is still mush.
- **Three values per effect:** a dark rim or backing, a mid body, a hot
  bright core. This reads on both light and dark backgrounds.
- **Distinct silhouettes:** different abilities use different shapes
  (lines, cones, rings, branching tendrils, shards). A spinning glowing
  circle or a burst of dots is the generated default, not an effect.
- **Layer three to five parts** for signature effects: a backing shape,
  the main shape, debris or sparks, a flash, a lingering trace.
- **One color language:** a power-up or element recolors trails, flashes,
  sparks, and UI accents together; danger always uses the same color.

## Tied to the world

- Effects start at the real contact point, muzzle, blade edge, or hand,
  and trails follow the moving part.
- Particles obey the world: debris falls and stops, sparks bounce, liquid
  fades rather than pops, splashes only where something meets water.
- Flashes and magic briefly light their surroundings; in dark scenes they
  are the light.
- Soft particles fade where they meet geometry instead of clipping in a hard
  line (depth fade in 3D).
- Idle life: dust motes, drifting light, embers, things passing in the
  background keep a still scene alive.

## Readability and budget

- Effects never cover the next threat or the player's character for long.
  Enemy effects stay readable inside a crowd of player effects (different
  color, outline, or layer).
- Cap particles and floating numbers and drop the oldest when over the cap
  (a few hundred particles, a few dozen numbers on phones).
- Pool effect objects; never create and destroy per hit.
- Pre-render glows and soft shapes once and stamp them, instead of blurring
  every frame.
- Reduced-motion and reduced-flash settings tone effects down without hiding
  information.

## Shader effects

Common effects and their core idea, to build in the engine's shader
language:

| Effect | Idea |
|---|---|
| Hit flash | Mix the sprite color toward white by a uniform for a few frames |
| Dissolve | Discard pixels where a noise texture is below a threshold; glow at the edge |
| Outline | Sample neighbours' alpha (2D) or draw an inflated back-face shell (3D) |
| Rim light | Fresnel term (`1 - dot(normal, view)`) added as emission |
| Shockwave | Distort screen UVs along an expanding ring |

Guard shader math against NaN (`pow` of negatives, normalizing a zero
vector); one bad pixel can black out the whole screen through bloom.

Sources: majidmanzarpour/threejs-game-skills `threejs-aaa-vfx-builder`,
`threejs-gameplay-systems` (MIT); Xyloforge/claude-game-skills
`game-detail-bar` (MIT); gamedev-skills `shader-programming` (Apache 2.0).
Rewritten.
