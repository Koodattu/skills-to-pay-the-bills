# Web checklist

Concrete rules for web UI code. Apply the sections the change touches.
Prefer the project's accessible component library when it has the pattern.

Contents: [Semantics and accessibility](#semantics-and-accessibility) ·
[Focus](#focus) · [Forms](#forms) · [Layout and content](#layout-and-content) ·
[Images, fonts, performance](#images-fonts-performance) ·
[Theming and locale](#theming-and-locale) · [Touch and input](#touch-and-input) ·
[Server rendering](#server-rendering)

## Semantics and accessibility

- `<button>` for actions, `<a href>` for navigation (keeps Ctrl+click and
  middle-click). No click handlers on `div` or `span`.
- Icon-only buttons get an accessible name; decorative icons get
  `aria-hidden="true"`. An accessible name contains the visible label, so
  voice control can match it.
- Images get `alt`, empty for decorative ones. Meaningful video gets
  captions.
- Headings in order, landmarks (`header`, `nav`, `main`), and a skip link
  past repeated navigation.
- Async messages (toasts, inline validation) are announced with
  `aria-live="polite"`.
- Focusing a field or changing its value never navigates or submits by
  itself.
- Users can extend a time limit and pause anything that moves on its own.
- Never disable zoom (`user-scalable=no`, `maximum-scale=1`).

## Focus

- Visible focus on every interactive element, using `:focus-visible`. Never
  remove `outline` without a replacement.
- Sticky headers and footers don't cover the focused element or an anchor
  link's target (`scroll-margin` or `scroll-padding`).
- Modals: accessible name, focus moved in on open, focus contained, the
  background inert, Escape closes, focus returns to the trigger. Use
  `<dialog>` or the library's dialog; `aria-modal` alone traps nothing.

## Forms

Labels linked with `for`/`id` or wrapping; checkbox and radio labels share
the hit area; `spellcheck="false"` on emails, codes, and usernames;
`autocomplete` and a meaningful `name` on every input. Field text is at least
16 px on phones, or iOS zooms in on focus. Set the keyboard with `type`,
`inputmode`, and `enterkeyhint`; codes sent by SMS use
`autocomplete="one-time-code"`.

## Layout and content

- Flex and grid children holding text get `min-width: 0` so they can
  shrink; long text wraps, truncates with the full value available, or
  clamps.
- Fix the element that overflows. `overflow-x: hidden` on the page hides
  clipped controls instead of fixing them.
- Full-bleed layouts respect `env(safe-area-inset-*)`. App shells use
  `100dvh`, which follows the mobile browser bars. It ignores the on-screen
  keyboard by default, so check that the active field and the main action stay
  reachable with the keyboard open.
- Set breakpoints where the content stops fitting. Phones keep every feature;
  reorder instead of removing.
- Links stacked in a menu have no dead zone between them: put the visual gap
  inside the next link's clickable area.
- Overlays escape clipping containers (popover API, `<dialog>`, portal).

## Images, fonts, performance

- `<img>` gets `width` and `height` (or `aspect-ratio`) to stop layout
  shift. Lazy-load below-the-fold images; prioritize the main above-fold
  one.
- Self-hosted or preloaded critical fonts with `font-display: swap`.
- Don't read layout (`getBoundingClientRect`, `offsetHeight`) during
  render; batch reads before writes.
- Virtualize lists when measured rendering is slow, keeping keyboard
  navigation and find-in-page in mind.
- Shared pages get a title, a description, and a 1200 × 630 Open Graph image.
- Short looping media as muted `<video>`, not GIF.

## Theming and locale

- Apply the saved theme before first paint, so the page doesn't flash.
- Dark themes set `color-scheme: dark` on `<html>` so native inputs and
  scrollbars follow; `<meta name="theme-color">` matches the background.
- Native `<select>` gets explicit background and text colors (Windows dark
  mode).
- Dates, numbers, and currency through `Intl` or the i18n library, never
  hand-built strings. Brand names and code get `translate="no"`.

## Touch and input

- Hover effects behind `@media (hover: hover) and (pointer: fine)`; touch
  taps fire false hovers. Give touch its own pressed state, especially when
  the browser's tap highlight is removed.
- Small icons get a hit area of about 44 px through padding or a
  pseudo-element, without overlapping the neighbour's.
- `touch-action: manipulation` on controls; `overscroll-behavior: contain`
  in drawers and modals.
- Every drag, swipe, or pinch action has a click and keyboard
  alternative.
- `autofocus` only for the single primary input on desktop.

## Server rendering

The first client render matches the server: guard dates, time zones,
random values, and browser-only APIs. Controlled inputs need `onChange`,
or use `defaultValue`. Don't silence hydration warnings to hide a
mismatch.

Sources: vercel-labs/web-interface-guidelines (MIT); our backup
`product-ui-ux`; WCAG 2.2; video notes on @charles.unemployed (TikTok).
Rewritten.
