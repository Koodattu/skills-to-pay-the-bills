---
name: koodattu-animations
description: Motion in user interfaces, covering whether to animate, easing, duration, springs, enter and exit transitions, gestures, scroll and view transitions, performance, and reduced motion. Use when adding, changing, reviewing, or fixing any animation, transition, hover or press effect, drawer, toast, modal open/close, page transition, drag or swipe gesture, or loading motion, or when a UI feels janky, sluggish, or "not smooth".
metadata:
  version: "1.0.0"
---

# Animations

Covers motion in any web or app UI. Layout and visual design are
`koodattu-product-ui-ux`; game feel effects (hit-stop, screen shake,
juice) are `koodattu-game-development`.

## Gotchas

- **Animating frequent actions.** Keyboard shortcuts, command palettes, and
  list navigation used many times a day should respond instantly. Motion
  there reads as lag.
- **`ease-in` on UI.** It starts slow, at the exact moment the user is
  watching. Entering and exiting elements use a strong ease-out.
- **Too slow.** Most UI motion belongs between 150 and 300 ms. A 400 ms
  dropdown feels broken next to a 180 ms one.
- **Keyframes for interactive state.** Keyframe animations restart from
  zero when interrupted; a toggle clicked twice jumps. Use transitions (or
  springs) for anything the user can reverse mid-motion.
- **`scale(0)` entrances.** Nothing real appears from a point. Start from
  `scale(0.95)` or so, with `opacity: 0`.
- **Popovers scaling from the center.** A menu grows from its trigger: set
  `transform-origin` to the trigger side. Centered modals are the
  exception.
- **`transition: all`.** It animates properties you didn't intend, now or
  after the next CSS change. List the properties.
- **Layout properties.** Animating `width`, `height`, `top`, `left`, or
  margins forces layout every frame. Use transforms, FLIP, or
  `grid-template-rows: 0fr → 1fr` for expanding content.
- **Hover moving the hovered element.** The element slides from under the
  pointer and flickers at the edge. Move a child instead, and gate hover
  motion behind `@media (hover: hover) and (pointer: fine)`.
- **Entrance on every section.** Fade-and-rise on each block and a lift on
  every card is the generated default. One authored moment beats many.
- **Hidden by default.** Content that starts at `opacity: 0` and waits for
  JavaScript stays invisible when the script fails. The default state is
  visible.

## Core rules

1. **Give each animation a job:** feedback on an action, explaining a state
   change, keeping spatial continuity, or directing attention once. No job,
   no animation.
2. **Match motion to frequency:** none for actions done hundreds of times a
   day, light for frequent ones, standard for occasional ones (modals,
   drawers, toasts), and room for delight only in rare moments
   (onboarding, a first success).
3. **Default to transform and opacity.** Clip-path, filter, and blur are
   fine in bounded regions when measured smooth on the target device.
4. **Respect reduced motion.** Under `prefers-reduced-motion: reduce`,
   remove movement and keep opacity and color changes that carry meaning.
   Reduced means gentler, not none.
5. **Use what the project has.** Its motion tokens, its animation library,
   or plain CSS. Don't add a library for one effect.
6. **Check it moving.** Watch it at normal speed and slowed down (DevTools
   animation panel), click it repeatedly, interrupt it, and try it with
   reduced motion on. A static screenshot proves nothing about motion.

## Routing

| Situation | Read |
|---|---|
| Choosing duration, easing curve, spring settings, stagger | [references/timing.md](references/timing.md) |
| Building enter/exit, popovers, toasts, drawers, icon swaps, gestures, view or scroll transitions; fixing jank | [references/techniques.md](references/techniques.md) |
