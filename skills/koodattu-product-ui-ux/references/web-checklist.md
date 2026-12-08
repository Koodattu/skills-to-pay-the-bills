# Web checklist

Concrete rules for web UI code. Apply the sections the change touches.
Prefer the project's accessible component library when it has the pattern.

## Semantics and accessibility

- `<button>` for actions, `<a href>` for navigation (keeps Ctrl+click and
  middle-click). No click handlers on `div` or `span`.
- Icon-only buttons get an accessible name; decorative icons get
  `aria-hidden="true"`.
- Images get `alt`, empty for decorative ones. Meaningful video gets
  captions.
- Headings in order, landmarks (`header`, `nav`, `main`), and a skip link
  past repeated navigation.
- Async messages (toasts, inline validation) are announced with
  `aria-live="polite"`.
- Never disable zoom (`user-scalable=no`, `maximum-scale=1`).

## Focus

- Visible focus on every interactive element, using `:focus-visible`. Never
  remove `outline` without a replacement.
- Sticky headers and footers don't cover the focused element
  (`scroll-margin` or `scroll-padding`).
- Modals: accessible name, focus moved in on open, focus contained, the
  background inert, Escape closes, focus returns to the trigger. Use
  `<dialog>` or the library's dialog; `aria-modal` alone traps nothing.

## Forms

Labels linked with `for`/`id` or wrapping; checkbox and radio labels share
the hit area; `spellcheck="false"` on emails, codes, and usernames;
`autocomplete` and a meaningful `name` on every input.

## Layout and content

- Flex and grid children holding text get `min-width: 0` so they can
  shrink; long text wraps, truncates with the full value available, or
  clamps.
- Fix the element that overflows. `overflow-x: hidden` on the page hides
  clipped controls instead of fixing them.
- Full-bleed layouts respect `env(safe-area-inset-*)`. Test full-height
  layouts with mobile browser chrome and the on-screen keyboard (`dvh`
  units).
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
- Short looping media as muted `<video>`, not GIF.

## Theming and locale

- Dark themes set `color-scheme: dark` on `<html>` so native inputs and
  scrollbars follow; `<meta name="theme-color">` matches the background.
- Native `<select>` gets explicit background and text colors (Windows dark
  mode).
- Dates, numbers, and currency through `Intl` or the i18n library, never
  hand-built strings. Brand names and code get `translate="no"`.

## Touch and input

- Hover effects behind `@media (hover: hover) and (pointer: fine)`; touch
  taps fire false hovers.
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
`product-ui-ux`. Rewritten.
