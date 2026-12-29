---
name: koodattu-product-ui-ux
description: Design and build interfaces people use, such as pages, components, forms, navigation, settings, app screens, dashboards, and landing pages, including what a screen puts first, flows, layout, visual hierarchy, states, accessibility, and responsive behaviour. Use when building or changing anything a user sees or clicks in a web or app UI, deciding how a screen or flow should be organised, reviewing or polishing a screen, picking a visual direction, or fixing layout, spacing, typography, color, focus, or mobile issues, and when a UI feels generic, cluttered, confusing, or takes too many taps, even when the request only says "make a page" or "add a button".
metadata:
  version: "2.0.0"
---

# Product UI and UX

Covers how an interface is organised, looks, and behaves for the person
using it. Neighbouring skills own their overlap: `koodattu-animations`
(motion), `koodattu-ui-copy` (every visible string),
`koodattu-data-visualization` (charts inside the page),
`koodattu-game-development` (game HUDs and menus), and
`koodattu-software-engineering` (the logic behind the UI). Reworking a whole
existing app is `/koodattu-app-redesign`, which only the user can start.

Work in this order: the job, the structure, the behaviour, the look. Each one
can't repair the one before it.

## Gotchas

Decisions that go wrong before any styling:

- **Polishing a structure nobody chose.** The first layout that came to mind
  gets built, then refined for weeks. Nobody asked whether another
  organisation would do the job better.
- **A limit without a ranking.** "Show four, hide the rest" sorted by newest
  shows four finished tasks and hides the one still open. Wherever a list is
  capped, collapsed, or cut off, decide which items earn the visible places.
- **Twins with different consequences.** "Use last set" fills in a form and
  "Log again" saves a record. An action that commits must look and read
  differently from one that prefills.
- **An unstated destination.** A repeat button on yesterday's page that adds
  to today. When an action lands somewhere other than the view in front of
  the user, the control says where.
- **Organised by input format or database.** The user arrives with an
  intention ("dinner tonight") and gets a list of file types or tables.

Looks that go wrong:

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
- **The tasteful house look.** Off-white page, white rounded cards, green-black
  text, one muted accent. It passes every review and makes all of one
  person's apps look like the same product.
- **Costume.** Asked for personality, the model dresses every surface. The
  subject matter carries the character; the frame around it stays plain.
- **Ignoring the design system.** New hex values, spacing numbers, and
  one-off buttons next to existing tokens and components. Find the
  project's tokens and components first and use them.

Builds that go wrong:

- **Happy path only.** Loading, empty, error, disabled, permission-denied,
  and very long content were never built.
- **Broken basics.** `outline: none` with no focus style, `div onClick`
  instead of a button, icon-only buttons with no accessible name, inputs
  without labels, placeholder text as the only label, zoom disabled.
- **Modal first.** A modal for a task that needs no interruption. Inline
  editing, a panel, or a page usually works better.
- **Clipped overlays.** A dropdown or tooltip inside an `overflow: hidden`
  ancestor gets cut off. Use the native popover or `<dialog>`, a portal, or
  `position: fixed`.
- **Overflowing flex children.** Long text pushes a flex or grid item past
  its container until the child gets `min-width: 0`.
- **Judging code instead of pixels.** Spacing, wrapping, and contrast
  problems only show in the rendered page. Look at it.

## Core rules

1. **Match the effort to the change.** A local defect gets a direct fix. A
   change to what comes first, what is grouped, or how the main action works
   gets the comparison in [references/structure.md](references/structure.md)
   before any code.
2. **Name the surface's mode,** because it sets how much expression the
   design gets:
   - **Operate** (tools, dashboards, settings, admin): familiarity, density,
     and consistency come first; brand shows in precise details.
   - **Read** (docs, articles, help): comprehension and comfortable reading.
   - **Persuade** (landing, pricing, marketing): a distinct point of view
     and one clear action.
   - **Experience** (portfolio, showcase): the work leads, the interface
     recedes.

   Pick by the surface, not the product: a tool's landing page is Persuade.
3. **Work from the existing system.** Reuse the project's tokens,
   components, and patterns. Add a token only when the system lacks the
   value and it will be reused.
4. **Structure and states before decoration.** Settle the primary action,
   grouping, labels, and every state the feature can enter, then style.
5. **Spend novelty on content, not controls.** Tabs, back, search, forms, and
   gestures work the way users already know.
6. **Accessibility is part of building, not a later pass:** semantic
   elements, keyboard paths, visible focus, accessible names, text contrast
   at least 4.5:1 (3:1 for large text and UI parts), and layouts that
   survive 200% zoom and a 320 px width.
7. **Check the render** at a phone width and a desktop width with real
   content, using `koodattu-verify`. Do the main task in it, not only look.

When two goals conflict, prefer them in this order: safety, honesty, and
access; finishing the main task; clarity; consistency with the product; speed
for regulars; looks. A shorter path that makes a mistake likelier loses.

## Routing

| Situation | Read |
|---|---|
| New screen or flow, reorganising one, choosing between layouts, "confusing", "too many taps" | [references/structure.md](references/structure.md) |
| New look, redesign, landing page, "make it look better/less generic" | [references/direction.md](references/direction.md) |
| Hierarchy, spacing, typography, color, alignment, dark mode, polish | [references/visual-craft.md](references/visual-craft.md) |
| Forms, validation, loading/empty/error states, long tasks, destructive or bulk actions, consent | [references/flows-and-states.md](references/flows-and-states.md) |
| Lists, tables, search, filters, AI features, shared editing, or users in several countries | [references/lists-ai-shared.md](references/lists-ai-shared.md) |
| Writing web UI code: semantics, focus, forms, images, navigation, theming, hydration, touch | [references/web-checklist.md](references/web-checklist.md) |
| Reviewing or critiquing a UI | [references/review.md](references/review.md) and [references/principles.md](references/principles.md) |
