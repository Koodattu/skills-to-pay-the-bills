# Visual craft

For hierarchy, spacing, typography, color, alignment, and polish. Polish
refines the existing look; it never hides a redesign. Numbers here are
starting points: the project's tokens win.

Contents: [Hierarchy](#hierarchy) · [Spacing and alignment](#spacing-and-alignment) ·
[Typography](#typography) · [Color and surfaces](#color-and-surfaces) ·
[Icons and images](#icons-and-images) · [Components and states](#components-and-states) ·
[Polish order](#polish-order)

## Hierarchy

- Emphasis is relative. Before making something bigger or brighter, quiet
  what competes with it. If every chip is colored, one more accent adds
  nothing.
- Squint or blur the screen. What still stands out should be what the job
  needs first.
- The accent covers a small share of the screen, about a tenth, so the main
  action is easy to spot.
- A value, its label, and its note get different weights, but secondary
  text stays readable: quiet is not low-contrast.
- Keep selected, changed, warning, and disabled visually distinct.
- A business-priority element (upsell, promo) must not outrank what the
  user needs to finish their task.

## Spacing and alignment

- Space between groups is at least twice the space inside a group, and a
  heading sits closer to its own content than to the section above. When
  spacing already groups, drop the box.
- Use the project's spacing scale. Read computed values in the browser
  instead of guessing.
- Trace the vertical lines where text, icons, and labels start. Fewer is
  calmer: line icons up with the logo and headings with the labels below.
- Give repeated content stable anchors: one text start edge, an aligned
  value column, a shared action position. These can be invisible grid
  lines; they don't need borders.
- For a dense list that feels hard to scan, group it by what the user is
  looking for (due date, owner, status) before adding padding.
- Center by the visible shape, not the bounding box. An icon with empty space
  on one side needs less padding there (12 px left, 9 px right).
- For nested rounded corners, inner radius = outer radius − border − padding.
  With large padding that reaches zero; keep about half the outer radius.

## Typography

- Body text measure about 45 to 75 characters; data and tables can run wider.
- Line height falls as size grows: about 1.5 to 1.6 for body, 1.3 for
  subheadings, 1.1 for large headings, which also take slightly tighter
  tracking.
- Clear steps between levels in size or weight, not both changing a
  little.
- `text-wrap: balance` on headings, `pretty` on paragraphs.
- `font-variant-numeric: tabular-nums` in number columns and changing
  values. Align mixed sizes on one line by their baseline.
- Shorten filenames and IDs in the middle, so the extension or ending
  survives. Elsewhere keep the distinguishing words visible and the full
  text reachable.
- Test the real copy, long translations, and the font's actual weights at
  every breakpoint; fix what wraps badly or clips.

## Color and surfaces

- Semantic colors keep one meaning everywhere (red is error, not brand).
  Status never relies on color alone; add text or an icon.
- Build shades in OKLCH with the hue held steady and lightness changing in
  even steps, so pale tints don't drift toward cyan or violet. Check that
  each result is inside sRGB, and check contrast separately.
- Judge a color where it will be used. The same gray changes against black
  and white, and saturated red on saturated blue vibrates.
- Secondary text on a colored surface is tinted from that surface, not a
  flat gray.
- Shadows have an offset and a soft blur and express a real layer. Use the
  lightest treatment that is still visible: a border, a tint, or a shadow,
  rarely all three.
- In dark mode, depth comes from lightness: the page darkest, cards lighter,
  dialogs lightest. Mute intense colors and use slightly lighter weights if
  text looks heavy.
- Cards are for independent objects. A list can be organized by a shared
  edge and headings without a box around each row. Never nest cards.
- Text over a photo sits on a scrim that stays dark behind the text and then
  eases out, so no edge shows. Check contrast on the brightest photo.

## Icons and images

- Match an icon's stroke to the weight of the text beside it, and keep one
  style in a set. Give a symbol with several meanings a visible word.
- Crop images so the subject survives every aspect ratio.
- `mix-blend-mode: multiply` hides a product photo's white background on a
  light page only; dark mode needs a cut-out.

## Components and states

Every interactive component has default, hover, focus-visible, active,
disabled, and loading states, and an error state where input can fail.
State changes don't move surrounding layout: reserve space for values that
change length and for a selected tab's bolder label.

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
Emil Kowalski's design guidance); video notes on @charles.unemployed (TikTok).
Rewritten.
