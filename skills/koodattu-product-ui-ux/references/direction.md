# Visual direction

For a new surface, a redesign, a landing page, or a request to make
something look better or less generic. A local fix doesn't reopen the
product's identity.

Contents: [Refine or redesign](#refine-or-redesign) ·
[Find the material](#find-the-material) · [Place the character](#place-the-character) ·
[Plan, then test the plan](#plan-then-test-the-plan) ·
[Light and dark](#light-and-dark) · [By mode](#by-mode) ·
[Quality floor](#quality-floor)

## Refine or redesign

- **Refine** keeps the current identity, behaviour, copy, and everything
  outside the request. Improve the observed weakness with the smallest set
  of changes.
- **Redesign** keeps the product's content, function, routes, analytics
  hooks, field names, and accessibility, and replaces the look. The old
  design document describes the present here; it isn't a limit. Commit to the
  new direction instead of polishing the old one halfway.

If a screen feels generic because every part has equal weight, the fault is
structure. Settle that before choosing a look.

Ask before replacing factual copy or adding claims. Never invent logos,
testimonials, metrics, or customer names to make a draft look credible;
mark placeholder content as placeholder.

## Find the material

Distinct design comes from the subject. Models change their designs far less
between subjects than people do, and mood words make it worse: calm, clean,
warm, friendly, and modern describe every app. List from the subject's real
world, not from other apps:

1. **Objects** people handle there: a loaded bar, a till receipt, a seed
   packet.
2. **Color codes that already mean something** there, looked up rather than
   invented: competition plate colors, item rarity.
3. **How its numbers are written:** 3 × 8 @ 60, 12g 40s.
4. **Its words,** as regulars say them.
5. **Its pictures:** the user's own first, then real ones, then drawn ones.
   One stock icon repeated on every row is worse than none.

When the owner's taste is unknown, ask for one design they like and one they
dislike, and note which detail and why. Your first idea isn't their taste.

## Place the character

Split the surface in two:

- **Frame:** navigation, forms, settings, dialogs, body text. Conventional and
  plain. Nobody should notice it.
- **Subject:** the thing the product is about, on the screen used most. The
  character goes here.

Give a direction **one lead and at most two supports**:

| Slot | Good use | Too much |
|---|---|---|
| Subject object (usual lead) | One main component takes the real thing's form and carries data | The whole app dressed as the object |
| Color | One owned hue for the main action, plus colors that mean something in the subject | A tint on every surface; one accent doing five jobs |
| Type | One distinct face for headings or numbers, chosen for a reason | A display face in body text or forms |
| Pictures | Large where they help someone recognise or choose | Decoration above the task |
| Texture or pattern | One material from the subject, on one surface | A trendy background on every section |
| One moment | The most satisfying event gets a short response | Effects on every section and tap |

## Plan, then test the plan

Write a short plan before code: subject, audience, and mode; lead and
supports; 4 to 6 named colors with roles; one or two typefaces with roles; and
the layout in a sentence or an ASCII wireframe. Then test it:

- **Default test:** compare it with what you'd produce for any similar brief.
  A part that would come out the same is a default, not a decision.
- **Data test:** remove the element. On Operate and Read surfaces, if no
  information or orientation is lost, cut it or make it carry something. On
  Persuade and Experience surfaces, it must support the point of view.
- **Swap test:** put another product's name on it. If it still fits, redo the
  lead.
- **Sibling test:** compare it with the user's other products when you can see
  them. The same background and accent hue means redo.
- **Cover test:** hide the logo and accent color. The product should still be
  recognisable from its content and reading order.

For a new identity, offer two or three directions with different leads on the
same screen with the same real content. Say each one's weakness and recommend
one. Taste is the user's to decide.

## Light and dark

- Pick light or dark from where and when the product is used. Start from true
  neutrals, or tint them lightly toward the owned hue. A cream page or a
  green-black page needs a reason in the subject.
- Color sits in the subject and the main action. Dark mode keeps the same
  hues with lightness and chroma retuned.
- When the owned hue is red, orange, or green, say how error, warning, and
  success stay distinct from it.

## By mode

**Operate and Read:** ambition shows as precision.

- One family, a fixed rem type scale with small steps (ratio about 1.125 to
  1.2), headings that don't scale with the viewport.
- The accent marks primary actions, selection, and state. A second neutral
  for sidebars and toolbars.
- Standard patterns (top bar with side nav, tabs, breadcrumbs, command
  palette) are a feature. A tool can be memorable through steady numbers and
  an effortless repeat.
- Density is allowed when users need it; tables can run wide.

**Persuade and Experience:** put the effort into the lead, with richer
illustration, texture, depth, or motion, and larger type steps (ratio up to
about 1.5). One authored moment beats entrance effects on every section.

Structure carries information in every mode: borders, numbering, and dividers
exist because the content has that structure. Look at the render, do one more
pass on its weakest part, and remove one decorative element before finishing.

## Quality floor

Every direction still ships responsive down to phone width, visible
keyboard focus, reduced-motion support, sufficient contrast, and themed
browser details (selection color, caret, focus ring, tabular numerals in
data). The brief's explicit words beat everything in this file.

Sources: anthropics/skills `frontend-design` (Apache 2.0); pbakaus/impeccable
`SKILL.md`, `craft-floor.md`, `operate.md` (Apache 2.0); Design Creativity
Bench (arXiv 2610.11539); our backup `product-ui-ux`. Rewritten.
