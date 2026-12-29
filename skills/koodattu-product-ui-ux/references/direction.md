# Visual direction

For a new surface, a redesign, a landing page, or a request to make
something look better or less generic. A local fix doesn't reopen the
product's identity.

## Refine or redesign

Decide which one the request is:

- **Refine** keeps the current identity, behaviour, copy, and everything
  outside the request. Improve the observed weakness with the smallest set
  of changes.
- **Redesign** keeps the product's content, function, routes, analytics
  hooks, field names, and accessibility, and replaces the look. Don't polish
  the old look halfway; commit to the new direction.

Ask before replacing factual copy or adding claims. Never invent logos,
testimonials, metrics, or customer names to make a draft look credible;
mark placeholder content as placeholder.

## Ground it in the subject

Distinct design comes from the subject: its industry, materials,
vocabulary, audience, and the job the page does. A toy store for children
and a trading dashboard should look nothing alike. Write down the subject,
the audience, and the one thing the page must get done before choosing
anything visual.

## Plan, then check the plan

Before writing code for a new surface, write a short plan:

- **Color:** 4 to 6 named values with roles (background, surface, text,
  muted text, accent, state colors). Pick light or dark from where and when
  the product is used, not from the category.
- **Type:** one or two families with roles. Product UIs usually need one
  well-set sans; a second family must be clearly different.
- **Layout:** the structure in a sentence or a rough ASCII wireframe, with
  the alignment rule.
- **The memorable thing:** the one element that carries the personality.
  Keep everything around it quiet.

Then compare the plan with what you'd produce for any similar brief. Any
part that would come out the same for a different client is a default, not
a decision: change it and say why.

## Spend boldness in one place

- One authored moment (a hero treatment, a single orchestrated reveal)
  beats effects on every section. Entrance animations on each section and
  hover lifts on every card read as generated.
- Structure carries information: borders, numbering, labels, and dividers
  exist because the content has that structure, not as decoration.
- Before finishing, remove one decorative element.

Make the visuals look better than your first version. Once it works, look at
the render and do one more pass on its weakest part. On Persuade and
Experience surfaces, put that effort into the memorable thing: richer
illustration, texture, depth, or motion. On Operate and Read surfaces, put it
into spacing, type, and alignment, not decoration.

## Operate and Read surfaces

Here ambition shows as precision:

- One family, a fixed rem type scale with small steps (ratio about 1.125
  to 1.2), not fluid headings.
- Restrained color: the accent marks primary actions, selection, and
  state, not decoration. A second neutral for sidebars and toolbars.
- Standard patterns (top bar with side nav, tabs, breadcrumbs, command
  palette) are a feature. Reinventing a form control or scrollbar for
  flavour costs trust.
- Density is allowed when users need it; tables can run wide.

## Quality floor

Every direction still ships responsive down to phone width, visible
keyboard focus, reduced-motion support, sufficient contrast, and themed
browser details (selection color, caret, focus ring, scrollbar where
styled, tabular numerals in data). The brief's explicit words beat
everything in this file.

Sources: anthropics/skills `frontend-design` (Apache 2.0); pbakaus/impeccable
`SKILL.md`, `craft-floor.md`, `operate.md` (Apache 2.0); our backup
`product-ui-ux`. Rewritten.
