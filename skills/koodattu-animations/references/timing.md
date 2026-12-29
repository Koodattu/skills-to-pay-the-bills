# Timing

## Duration

| Motion | Duration |
|---|---|
| Press feedback | 100 to 160 ms |
| Tooltip, small popover | 125 to 200 ms |
| Dropdown, select, routine state change | 150 to 250 ms |
| Modal, drawer, sheet, view transition | 200 to 400 ms |
| One authored focal entrance (marketing) | 500 to 800 ms |

- Exits are shorter and quieter than entrances, because attention is already
  moving on: about 20% shorter for a small menu (250 ms in, 200 ms out), down
  to half for a modal or drawer.
- Larger distance earns a little more time; frequency earns less.
- After the first tooltip in a toolbar opens, show the next ones instantly
  with no delay or animation.
- Slow where the user decides, fast where the system answers: a
  hold-to-confirm fill can take 1 to 2 s; its release snaps back in 200 ms.

## Easing

| Motion | Curve |
|---|---|
| Entering or exiting | Strong ease-out, for example `cubic-bezier(0.23, 1, 0.32, 1)` |
| Moving or morphing on screen | Ease-in-out, for example `cubic-bezier(0.77, 0, 0.175, 1)` |
| Drawers and sheets | iOS-like `cubic-bezier(0.32, 0.72, 0, 1)` |
| Hover and color changes | `ease` |
| Constant motion (progress, marquee) | `linear` |

The built-in `ease-out` is weak; use a stronger custom curve, ideally from
the project's tokens. Never `ease-in` for UI. No bounce or elastic curves by
reflex.

## Springs

- Use springs for gestures, drag with momentum, and anything interrupted
  often: a spring keeps its velocity when retargeted, while a timed curve
  restarts.
- Prefer duration-and-bounce settings (`duration: 0.5, bounce: 0.2`) over
  raw stiffness and damping; they're easier to reason about.
- Keep bounce at 0 to 0.3. Bounce belongs to playful moments and
  drag-to-dismiss, not to menus and dialogs.
- For decorative pointer-following, smooth the value through a spring
  instead of binding it directly to the pointer.

## Stagger

- 30 to 80 ms between items, capped so the whole group finishes within
  about 400 ms.
- Stagger lists that appear as lists. Don't turn every scrolled section
  into a staggered entrance.
- Stagger never blocks interaction: items are clickable as soon as they
  appear.

## Personality

Match motion to the product: a professional tool is crisp and fast, a
playful consumer app can be softer and bouncier. Use one set of curves and
durations across the product so motion feels like one system.

Sources: our backup `emil-review-animations` STANDARDS (Emil Kowalski's
design engineering guidance) and `make-interfaces-feel-better`;
pbakaus/impeccable `animate.md` (Apache 2.0); video notes on
@charles.unemployed (TikTok). Rewritten.
