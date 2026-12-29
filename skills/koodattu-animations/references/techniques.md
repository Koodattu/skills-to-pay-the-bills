# Techniques

Contents: [Pick the mechanism](#pick-the-mechanism) ·
[Enter and exit](#enter-and-exit) ·
[Connect one state to the next](#connect-one-state-to-the-next) ·
[Popovers, toasts, drawers](#popovers-toasts-drawers) ·
[Press and icon swaps](#press-and-icon-swaps) ·
[Expanding content](#expanding-content) · [Gestures](#gestures) ·
[Performance](#performance)

## Pick the mechanism

| Need | Use |
|---|---|
| Interactive state (hover, toggle, open/close) | CSS transitions; they retarget when interrupted |
| One-shot sequence (first load, loading loop) | CSS keyframes |
| Entry without JavaScript | A transition plus `@starting-style` |
| Dynamic values or sequencing from JS | Web Animations API (`element.animate`) or the project's motion library |
| Continuity between two views or states | View Transitions API or shared-element (layout) animation |
| Motion tied to scroll position | Scroll-driven animations, only when scroll carries the meaning, with a static fallback |

CSS animations keep running smoothly while the main thread is busy;
JavaScript-driven frames stutter during loading and heavy rendering.

## Enter and exit

- Animate the content in meaningful chunks (title, body, actions) rather
  than one big container.
- Exits move a short fixed distance (about 8 to 12 px) in the direction the
  element goes, not its full height.
- Elements already in their default state don't animate on first page
  load. In Motion (Framer Motion), `AnimatePresence initial={false}` does
  this; check a full refresh afterwards.
- Unmounting elements need an exit-aware wrapper (`AnimatePresence`, a
  transition group, or keeping the element mounted and toggling state);
  otherwise the exit never plays.
- An exiting element must stop receiving clicks and focus
  (`pointer-events: none`, `inert`) while it fades.

## Connect one state to the next

- Keep the part both states share. A search icon widens into the field, a
  loading ring closes into the tick, a project card grows into its detail
  page (a shared layout ID or View Transitions).
- Neighbours share one moving element: a single tooltip or selection highlight
  slides along the row instead of one fading out and another in. When the
  highlight passes under text, clip a second, `aria-hidden` copy of the label
  in the selected color so the color changes exactly at the edge.
- A step forward slides one way and a step back slides the other.
- Pause unrelated transitions while the color theme switches; otherwise every
  surface fades at its own speed.

## Popovers, toasts, drawers

- Popovers scale from about 0.95 at their trigger's side
  (`transform-origin`); most component libraries expose a CSS variable for
  it.
- Position toasts and drawers with percentage translates
  (`translateY(100%)`), which follow the element's own size.
- Toasts added in quick succession use transitions, so each new one
  retargets the stack instead of restarting.

## Press and icon swaps

- Press feedback: `scale(0.97)` on `:active` with a short ease-out
  transition. Give buttons a way to opt out where it distracts.
- Swapping icons (copy → check, play → pause): crossfade both with opacity,
  a small scale (about 0.25 to 1), and a light blur, with no bounce. Keep
  both in the DOM when there's no motion library.
- A rejected input can shake briefly (a few pixels, under 300 ms) beside its
  written error, never instead of it.
- A crossfade that shows two overlapping states can be blended with a
  brief `filter: blur(2px)`; keep blur small, it's expensive in Safari.

## Expanding content

Animate height with `grid-template-rows: 0fr` to `1fr`, with
`interpolate-size: allow-keywords` where supported, or a measured FLIP
transform. Avoid animating `height` from a hard-coded pixel value.

## Gestures

- Dismiss on velocity, not only distance: a quick flick
  (above about 0.11 px/ms) should be enough.
- Past a natural edge, the element moves less the further it's dragged
  (rubber-banding) instead of stopping dead.
- While held, the element follows the pointer exactly. On release, pass its
  velocity to the spring.
- Show where it will land: a gap opens at the drop position, a slider snaps to
  the nearest setting, a carousel stops on a whole card.
- Capture the pointer when the drag starts; ignore extra touch points
  during a drag; disable text selection while dragging.
- Every gesture has a button or keyboard alternative.
- Test gestures on a real phone against the dev server.

## Performance

- Don't drive many children's transforms through a CSS variable on the
  parent; that recalculates style for every child. Set `transform` on the
  element itself.
- In Motion (Framer Motion), independent transforms like `x` and `scale`
  animate through CSS variables, which aren't hardware-accelerated. When
  frames drop under load, animate a full `transform` string instead
  (motion.dev/docs/react-performance, checked 2026-11-30).
- `will-change` only on elements about to animate, removed afterwards.
- Stop decorative loops when offscreen or the tab is hidden, and pause
  autoplaying motion longer than 5 seconds on request.
- Animate SVG through a wrapping `<g>` with
  `transform-box: fill-box; transform-origin: center`.

Sources: our backup `emil-design-eng`, `emil-review-animations`,
`make-interfaces-feel-better` (ideas, rewritten);
pbakaus/impeccable `animate.md` (Apache 2.0);
vercel-labs/web-interface-guidelines (MIT); video notes on
@charles.unemployed (TikTok). Rewritten.
