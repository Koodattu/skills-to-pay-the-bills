# Art direction and animation

For the game's look, characters and sprites, animation, and making or
sourcing assets.

## Contents

- Direction
- Characters and readability
- Animation
- Assets: making, generating, sourcing
- Checks

## Direction

- **One rendering style for everything:** pixel on pixel, painted on
  painted, low-poly on low-poly, at one pixel density. Mixed styles read as
  an asset flip.
- **A palette with roles:** the player and interactive things stand out
  (saturated, warm, bright); the world is calmer. Danger has one color.
- **Atmosphere in layers:** parallax backgrounds, fog, light shafts,
  floating particles, a vignette, a time-of-day color grade. A flat color
  background is a stand-in.
- **The screenshot test:** a still frame should show what the game is
  about and who the characters are without reading any text.
- **Stand-ins are fine while building, never silently.** Use clean shapes
  in the final palette rather than random colors, and list every stand-in in
  the report.
- Cover and store art is painted key art with one subject and no small
  text, checked at the smallest size it's shown (often about 128 px).

## Characters and readability

- Recognizable in silhouette alone, with one signature color and some
  personality in the pose.
- The player character is the clearest thing on screen and large enough to
  read on a phone.
- Characters read on every background in the game; add an outline or rim if
  needed.

## Animation

- **Main actions get several frames:** anticipation, the action,
  follow-through. One pose per action reads as cheap.
- **Every state has a pose:** idle breathing, move, act, hurt, celebrate,
  and a resting end state (a knocked-out body stays down).
- The hit lands on the frame where it visibly connects.
- Motion fits the body: heavy things move less and later; size scales the
  amplitude.
- Turning isn't instant, with a small threshold so characters don't flicker
  between directions.
- Held items draw between the near and far hand; shadows draw under
  characters.
- The world idles: characters fidget, props bob, light drifts.
- About 8 to 12 frames per second is enough when frames are consistent;
  consistency matters more than frame count.

## Assets: making, generating, sourcing

- Free sources with clear licenses: Kenney (CC0), OpenGameArt and itch.io
  asset packs (check each license). Record the source, author, and license
  of every asset in an `ART.md` or similar.
- **Generated art traps:**
  - fake transparency (a painted checkerboard instead of alpha), and halos
    around cut-outs;
  - "pixel art" with blended colors and off-grid pixels; use nearest
    filtering and no mipmaps on real pixel art;
  - sprite sheets whose cells drift a few pixels, so frames don't slice;
  - characters that change proportions, outline width, or details between
    frames (a scarf that flips sides flickers in motion); lay frames side by
    side and regenerate the odd ones;
  - garbled text and logos; add text in the engine instead;
  - some stores (Steam) ask you to declare AI-generated content.
- Pad atlas tiles by 1 to 2 pixels against bleeding; only color textures
  are sRGB, data and normal maps are linear.
- Web games: WebP or PNG, an image budget per game, and decode before first
  draw. Memory is width × height × 4 bytes decoded, whatever the file size.

## Checks

- Every sprite and frame name used in code exists in the art; a missing
  frame usually draws nothing with no error.
- Look at the art at real size and on light and dark backgrounds for halos
  and seams.
- Play each animation cycle in a loop and look for jitter.

Sources: Xyloforge/claude-game-skills `game-detail-bar`, `art-standard.md`
(MIT); gamedev-skills `create-game-assets` (Apache 2.0);
PlayableIntelligence/game-creator `game-designer` (MIT per skill metadata).
Rewritten.
