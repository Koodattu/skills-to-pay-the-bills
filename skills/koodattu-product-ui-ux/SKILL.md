---
name: koodattu-product-ui-ux
description: Design and build interfaces people use, such as pages, components, forms, navigation, settings, app screens, dashboards, and landing pages, including layout, visual hierarchy, states, accessibility, and responsive behaviour. Use when building or changing anything a user sees or clicks in a web or app UI, reviewing or polishing a screen, picking a visual direction, or fixing layout, spacing, typography, color, focus, or mobile issues, even when the request only says "make a page" or "add a button".
metadata:
  version: "1.0.0"
---

# Product UI and UX

Covers how an interface is structured, looks, and behaves for the person
using it. Neighbouring skills own their overlap: `koodattu-animations`
(motion), `koodattu-ui-copy` (every visible string),
`koodattu-data-visualization` (charts inside the page),
`koodattu-game-development` (game HUDs and menus), and
`koodattu-software-engineering` (the logic behind the UI).

## Gotchas

- **Generated-look defaults.** When the brief leaves a choice open, models
  reach for the same things: a grid of identical icon-heading-text cards as
  the page structure, the big-number hero with small stats, an uppercase
  eyebrow label over every heading, `01 / 02 / 03` on content that isn't a
  sequence, gradient text, a colored bar down one side of a rounded box,
  emoji as icons, `→` appended to every link, one italic or colored accent
  word in a headline, monospace for small labels, pill-shaped buttons, cream
  background with a serif and terracotta accent, near-black with one acid
  accent. Each is fine when the brief asks for it; as a default it reads as
  machine-made.
- **Ignoring the design system.** New hex values, spacing numbers, and
  one-off buttons next to existing tokens and components. Find the
  project's tokens and components first and use them.
- **Happy path only.** The screen works with perfect data. Loading, empty,
  error, disabled, permission-denied, and very long content were never
  built.
- **Broken basics.** `outline: none` with no focus style, `div onClick`
  instead of a button, icon-only buttons with no accessible name, inputs
  without labels, placeholder text as the only label, zoom disabled.
- **Clipped overlays.** A dropdown or tooltip inside an `overflow: hidden`
  ancestor gets cut off. Use the native popover or `<dialog>`, a portal, or
  `position: fixed`.
- **Overflowing flex children.** Long text pushes a flex or grid item past
  its container until the child gets `min-width: 0`.
- **Modal first.** A modal for a task that needs no interruption. Inline
  editing, a panel, or a new page usually works better.
- **Judging code instead of pixels.** Spacing, wrapping, and contrast
  problems only show in the rendered page. Look at it.

## Core rules

1. **Name the surface's mode,** because it sets how much expression the
   design gets:
   - **Operate** (tools, dashboards, settings, admin): familiarity, density,
     and consistency come first; brand shows in precise details.
   - **Read** (docs, articles, help): comprehension and comfortable reading.
   - **Persuade** (landing, pricing, marketing): a distinct point of view
     and one clear action.
   - **Experience** (portfolio, showcase): the work leads, the interface
     recedes.

   Pick by the surface, not the product: a tool's landing page is Persuade.
2. **Work from the existing system.** Reuse the project's tokens,
   components, and patterns. Add a token only when the system lacks the
   value and it will be reused.
3. **Structure and states before decoration.** Settle the primary action,
   grouping, labels, and every state the feature can enter, then style.
4. **Accessibility is part of building, not a later pass:** semantic
   elements, keyboard paths, visible focus, accessible names, text contrast
   at least 4.5:1 (3:1 for large text and UI parts), and layouts that
   survive 200% zoom.
5. **Check the render** at a phone width and a desktop width with real
   content, using `koodattu-verify`.

## Routing

| Situation | Read |
|---|---|
| New page or surface, redesign, landing page, or "make it look better/less generic" | [references/direction.md](references/direction.md) |
| Hierarchy, spacing, typography, color, alignment, polish | [references/visual-craft.md](references/visual-craft.md) |
| Flows, forms, validation, loading/empty/error states, destructive actions | [references/flows-and-states.md](references/flows-and-states.md) |
| Writing web UI code: semantics, focus, forms, images, navigation, theming, hydration, touch | [references/web-checklist.md](references/web-checklist.md) |
| Reviewing or critiquing a UI | [references/review.md](references/review.md) |
