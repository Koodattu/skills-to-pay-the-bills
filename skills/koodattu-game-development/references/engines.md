# Engine traps and checks

Check the project's engine version first. The items below were checked
against Godot 4.7, Unity 6.3 LTS, Phaser 3 and 4, PixiJS 8, and three.js
r183 and later (source dated 2026-11-30); the Unreal items name no version. For other versions, and
for anything not listed, the official docs for the installed version
decide.

## Godot 4

- Godot 3 code doesn't run: `instance()` is `instantiate()`, signals
  connect with `signal.connect(callable)`, `yield` is `await`.
- `$Path` breaks when nodes move; unique names (`%Name`) survive moves
  within a scene.
- `queue_free()`, not `free()`, for nodes other code may still use this
  frame.
- `add_child()` can run the child's `_ready()` before returning; set
  initial state before adding it.
- `@onready` values are null when code runs before `_ready()` or the path
  is wrong.
- Code after `await` silently never runs if the emitting object is freed.
- `emit()` doesn't check arguments against the signal; mismatches fail at
  runtime. Groups are global to the scene tree; `call_group` ignores nodes
  without the method.
- JSON turns every number into a float (`3` loads as `3.0`).
- Headless checks: `godot --headless --check-only` parses one script
  without autoloads; a test runner must call `quit(1)` on failure, since
  script errors don't change the exit code.

## Unity

- `?.` and `??` don't detect destroyed objects (Unity overrides `==`); use
  explicit `== null` checks.
- Renaming a serialized field wipes saved values unless it has
  `[FormerlySerializedAs("old")]`. Move scripts with their `.meta` files.
- Physics in `FixedUpdate`, not `Update`. Order among objects' `Awake` or
  `Start` isn't guaranteed.
- Coroutines stop when the GameObject is deactivated; `async` methods keep
  running after destroy unless cancelled with `destroyCancellationToken`.
- New Input System: actions must be enabled; button presses are events
  (`performed`), not `ReadValue`. Mixing it with `UnityEngine.Input` throws.
- Mobile defaults to 30 FPS; set `Application.targetFrameRate`.

## Unreal (C++)

- Missing `.generated.h` or UHT errors: the include must be last and the
  module set up correctly. Unresolved externals: add the module to
  `Build.cs`.
- Raw `UObject*` members without `UPROPERTY` get garbage collected.
- `CreateDefaultSubobject` only in constructors; `NewObject` at runtime.
- Header changes need a full rebuild, not Live Coding.

## Phaser

- Assets load in `preload`; a scene instance is reused on restart, so reset
  state in `init` or `create`, not the constructor.
- Scene operations are queued; state read right after `start` is stale.
  Run a HUD as a parallel scene with `launch`.
- Phaser 3 snippets can run wrongly on Phaser 4 (effects, masks, render
  textures changed).

## PixiJS 8

- `await app.init()` before using the canvas or screen.
- The ticker callback receives the `Ticker`; use `ticker.deltaTime`.
- Objects ignore clicks until `eventMode = 'static'`; dragging needs
  `pointermove` on the stage.

## three.js

- A black canvas usually means the camera is inside the object or the
  material needs lights.
- On resize, update `camera.aspect` and call `updateProjectionMatrix()`
  as well as resizing the renderer.
- Cap pixel ratio at about 2; higher melts phones.
- `THREE.Clock` is deprecated since r183; use `THREE.Timer`.

Sources: gamedev-skills/awesome-gamedev-agent-skills engine skills
(Apache 2.0, commit 93d39af, 2026-11-30). Rewritten.
