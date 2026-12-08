# Game performance

- Measure with VSync off and the engine's profiler, on a release build,
  on the target device. Editor and debug builds lie.
- Find whether the frame is CPU-bound or GPU-bound before optimizing;
  CPU work does nothing for a GPU-bound frame and the reverse.
- Look at frame time spikes, not average FPS. A smooth 60 with a 100 ms
  hitch every few seconds feels worse than a steady 50.
- First-use hitches usually come from shader or pipeline compilation, or
  loading. Warm up shaders and preload assets on a loading screen.
- Pool objects that spawn often instead of creating and freeing them.
  Avoid allocations in the per-frame update (strings, closures, new
  arrays).
- Phones throttle after a few minutes. Test for 10 minutes, not 1.
- Batch draw calls: sprite atlases, instancing, fewer materials. In Unity
  URP and HDRP the SRP Batcher replaces GPU instancing for most cases.
- On web, cap the device pixel ratio (about 1.5 on phones, 2 on desktop)
  and pause the loop when the tab is hidden.
- Cull everything off screen (characters, pickups, particles, numbers)
  and update far objects less often.
- Use a spatial grid for collision, separation, and targeting; checking
  every object against every other is 45,000 pairs at 300 objects.
- Warm up one-time costs (decoding art, compiling shaders, decoding sounds,
  filling pools) behind a loading screen, and check from a fresh start that
  the first hit, first enemy type, and first boss don't hitch.
- Load the menu first and the game behind it, so a working title screen
  shows within a second or two on a phone.
- Report frame times (median, 99th percentile, worst), not FPS; FPS is
  capped at the refresh rate and hides headroom.
- In a browser canvas, paint static layers once and reuse them, pre-render
  glows instead of using `shadowBlur` every frame, and cache outlined text.

Sources: gamedev-skills/awesome-gamedev-agent-skills
`performance-optimization` (Apache 2.0); Xyloforge/claude-game-skills
`game-detail-bar` (MIT). Rewritten.
