# Gameplay systems

## State and timing

- Model states explicitly (idle, running, jumping, stunned, dead) with
  defined transitions, instead of a pile of booleans. Check interrupted
  transitions: hit while dashing, death during a cutscene, pause mid-jump.
- Decide which clock each timer uses: game time (pauses, slows with
  hit-stop), unscaled time (UI, pause menus), or real time (network,
  analytics).
- Gameplay randomness comes from one seeded generator, never the engine's
  global one; cosmetic randomness uses a separate generator, so changing an
  effect never changes a drop.
- Menu and screen flow is a stack (push pause over game, pop to resume),
  not flags like `isPaused` and `inSettings`.

## Physics

- Physics moves and forces in the fixed step; render with interpolation.
- Fast small objects tunnel through thin colliders with discrete
  collision. Use continuous detection, thicker colliders, or raycasts for
  bullets.
- Keep mass ratios within about 1:10 between interacting bodies to avoid
  exploding stacks and jittery joints.
- Check collision layers in both directions: A scanning B doesn't mean B
  scans A.
- Let bodies sleep; check sleep thresholds when things twitch at rest.

## Input

- Map actions, not keys, and store bindings by physical key position so
  WASD works on AZERTY.
- Buffer jump and attack presses for a few frames, consume them once, and
  count the buffer in game time so hit-stop and pause don't expire it.
- Coyote time (a few frames of grace after leaving a ledge) for
  platformers.
- Rebinding handles conflicts and lets the player restore defaults.
- Menus consume input so gameplay actions don't fire behind them.

## Camera

- Follow with frame-rate independent smoothing, in the late update after
  the target moved. Following a physics body uses its interpolated
  position.
- Don't parent the camera to the player; it inherits every bump.
- Clamp the visible rectangle to level bounds, not the camera center.
- A deadzone keeps the camera from twitching with tiny movements.

## Saves

- A version field, migration code for old versions, atomic writes (temp
  file then rename), and a backup copy.
- Save plain data (ids, numbers, strings), not engine objects or node
  paths. Never load arbitrary objects from save files; that runs code.
- Write numbers in an invariant format; some locales write comma decimals.
- Autosave only at consistent points (not mid-combat), and never over a
  manual save slot.

## Multiplayer

- Server-authoritative state; clients send input and predict locally,
  then reconcile with the server.
- Validate every client message on the server (rate, range, ownership).
- Spawned networked objects need matching paths or ids on every peer.
- Test with artificial latency and packet loss, not only on localhost.

Sources: gamedev-skills/awesome-gamedev-agent-skills (`physics-tuning`,
`input-systems`, `camera-systems`, `save-systems`, `godot-multiplayer`;
Apache 2.0); our backup `game-development`. Rewritten.
