# Visual craft

For hierarchy, spacing, typography, color, alignment, and polish. Polish
refines the existing look; it never hides a redesign.

## Hierarchy

- Emphasis is relative. Before making something bigger or brighter, quiet
  what competes with it. If every chip is colored, one more accent adds
  nothing.
- A value, its label, and its note get different weights, but secondary
  text stays readable: quiet is not low-contrast.
- Keep selected, changed, warning, and disabled visually distinct.
- A business-priority element (upsell, promo) must not outrank what the
  user needs to finish their task.

## Spacing and alignment

- Tight inside a group, generous between groups, and more space above a
  heading than below it.
- Use the project's spacing scale. Read computed values in the browser
  instead of guessing.
- Give repeated content stable anchors: one text start edge, an aligned
  value column, a shared action position. These can be invisible grid
  lines; they don't need borders.
- For a dense list that feels hard to scan, group it by what the user is
  looking for (due date, owner, status) before adding padding.
- Align icons by their visible glyph, not their bounding box. For nested
  rounded corners, the inner radius equals the outer radius minus the
  padding.

## Typography

- Body text measure 65 to 75 characters; data and tables can run wider.
- Clear steps between levels in size or weight, not both changing a
  little.
- `text-wrap: balance` on headings, `pretty` on paragraphs.
- `font-variant-numeric: tabular-nums` in number columns and changing
  values.
- Test the real copy, long translations, and the font's actual weights at
  every breakpoint; fix what wraps badly or clips.

## Color and surfaces

- Semantic colors keep one meaning everywhere (red is error, not brand).
  Status never relies on color alone; add text or an icon.
- Secondary text on a colored surface is tinted from that surface, not a
  flat gray.
- Shadows have an offset and a soft blur and express a real layer. Use the
  lightest treatment that is still visible: a border, a tint, or a shadow,
  rarely all three.
- Cards are for independent objects. A list can be organized by a shared
  edge and headings without a box around each row. Never nest cards.

## Components and states

Every interactive component has default, hover, focus-visible, active,
disabled, and loading states, and an error state where input can fail.
State changes don't move surrounding layout; reserve space for values that
change length.

## Polish order

Fix in this order and keep the whole path at one quality level:

1. Broken or blocked tasks, misleading state, inaccessible paths.
2. Missing loading, empty, error, success, disabled, and permission states.
3. Flow, hierarchy, responsive, and design-system drift.
4. Visual and motion inconsistencies.
5. Leftover code: unused styles, duplicated values, one-off components the
   system already has.

Sources: pbakaus/impeccable `craft-floor.md`, `polish.md` (Apache 2.0); our
backup `product-ui-ux` (from `interface-design`, `make-interfaces-feel-better`,
Emil Kowalski's design guidance). Rewritten.
