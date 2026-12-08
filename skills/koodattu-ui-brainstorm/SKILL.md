---
name: koodattu-ui-brainstorm
description: Build a spread of throwaway UI prototypes for one screen or flow, each with a different structure, hierarchy, interaction, and style, to compare side by side.
argument-hint: "[screen, flow, or component; optional variant count]"
disable-model-invocation: true
metadata:
  version: "1.0.0"
---

Builds 6 throwaway prototypes of one screen or flow (the user may ask for 3
to 12) so the user compares real pixels, then picks, riffs, or merges.
Production code stays untouched; everything lives in
`prototypes/ui-<slug>/`. A brainstorm in words is `/koodattu-brainstorm`;
building the pick for real follows `koodattu-product-ui-ux`.

Why a process: models converge on layout and structure far more than on
color. Designs from different models resemble each other more than human
designs do, and rewording the brief barely moves the result. Several
variants built before any feedback lead to better and more varied designs
than one design revised repeatedly. So the variety is decided structurally,
before any code, and checked in the skeletons rather than trusted to
styling.

## 1. Brief

Read what the screen needs, not how it looks today: the data models, API
responses, locale files, and the design system's tokens and components.
Then write:

- **Job:** who uses it, where (a phone on a work site, a desk), and the one
  thing they must get done.
- **Mode:** Operate (tools, admin, settings), Read (docs, help), Persuade
  (landing, pricing), or Experience (showcase). It sets how much expression
  the screen can take.
- **Must-haves:** the data, actions, and states every variant shows,
  including at least the non-happy state the screen hits most (empty,
  error, offline, or loading).
- **Frame:** phone 390×844, desktop 1440×900, or both.

Treat an ambiguity as a fork for different variants to take, not a question;
ask only when the request can't be understood at all.

Done when: every must-have names real data or a real action from the
project.

## 2. Name the default

Describe in a few lines the version any model would build for this brief:
the category's standard layout plus the generated-look defaults (a grid of
identical icon cards, a big-number hero, uppercase eyebrow labels, pill
buttons, cream with serif and terracotta, near-black with one acid accent).
**Variant A** builds the convention played straight, at full craft, inside
the project's design system. It is the control the others are judged
against, and sometimes the right answer. No other variant shares its
skeleton.

## 3. Spec the spread

Before any markup, write one card per variant:

- **Structure:** the layout and what the eye hits first, second, third
  (seeded from the Structure and First-thing lists).
- **Interaction:** how the main action happens.
- **Density:** sparse to dense.
- **World:** palette and type voice, taken from a place, object, or
  tradition in the audience's own life, not from the tools they operate and
  not from the category's usual look.
- **Bet:** the one-line hypothesis it tests ("cleaners scan by time, not by
  site").

Draw starting values at random from
[references/axes.md](references/axes.md), one draw per list for the variants
after A: `Get-Random -InputObject (1..24) -Count <n>` in PowerShell,
`shuf -i 1-24 -n <n>` in bash. Choosing them yourself drifts back to the
default. When a drawn value seems not to fit, force it once before
redrawing that value.

- Every variant has its own skeleton; at least half also change the first
  thing the eye hits.
- With a project design system, at most half the variants go off-system,
  labelled so, and take their world whole; the rest stay on it (its tokens
  and components) and take their world only as voice, imagery, and shape.
- On an Operate screen, keep standard controls and real density; the spread
  lives in structure and interaction, plus one wild variant that breaks the
  mode on purpose.
- **Swap test:** if two cards could trade names unnoticed, redraw one.

Done when: every card is filled with its bet, and every pair differs on at
least two of structure, interaction, density, and world.

## 4. Build

- One self-contained HTML file per variant (`a-<name>.html`,
  `b-<name>.html`), inline CSS and JS, web fonts allowed. HTML even for a
  Flutter or native app, because speed is the point; use the project stack
  only when the user asks.
- Throwaway code: hard-coded values, no build step, nothing imported from
  the app.
- Real content in the product's language from step 1 (names, addresses,
  times, statuses), with realistic lengths and one very long value. Mark
  invented data as sample. Prototype text isn't shipped copy;
  `koodattu-ui-copy` applies when the pick is built for real.
- Every variant shows every must-have, the non-happy state included (a
  toggle or a second panel).
- **Skeletons first:** lay out each variant as unstyled boxes with real
  text and compare them. Rework any two that match before styling, because
  color and type hide copied structure. The skeletons are a working file,
  not part of the gallery.
- `index.html` is the gallery: one variant at a time at full size inside a
  frame of the chosen width, arrow keys and buttons to switch, a slim bar
  with the variant's name and bet, a frame toggle when step 1 chose both,
  and a switch for the states (and for time of day, when the screen changes
  through the day). Use no thumbnail grid: thumbnails distort spacing and
  scale.

Done when: every variant renders its must-haves and the gallery opens each
one.

## 5. Look

Serve the folder with a local static server on an unused port (browser
tools can't act on `file://` pages), open the gallery in the browser (the
built-in pane by default), and take a screenshot of every variant at every
frame step 1 chose, in every state. Stop the server when the user is done
with the gallery. This look pass is the skill's verification;
`koodattu-verify` applies when the pick is built for real.

Fix what's broken: overflow, clipped text, contrast, an unreadable state.
Cut a variant that converged with another while building, and say so
rather than padding the count. Write each variant's real weakness from what
you saw, not from its card.

Done when: every variant was seen rendered in every chosen frame and state,
and has a written weakness.

## 6. Present

Open the gallery for the user and give its path. Then, per variant: name,
bet, one line on what it does differently, and its weakness. Then three
picks, each with what to look at: **safest bet**, **biggest upside**,
**wildest that might work**. Then what the spread surfaced (assumptions,
data questions) and one provocation that challenges the brief.

Offer the next round: **riff** on a variant (new variants around its bet),
**merge** (B's structure with E's world), **wilder**, or build the pick. A
new round never repeats a skeleton already shown.

## Finish

Rebuild the pick properly in the project's stack and components, following
`koodattu-product-ui-ux`; prototype code is never copied over. Ask before
deleting `prototypes/ui-<slug>/`.

Sources: emilkowalski/skills `prototype` (MIT); Magdoub/claude-wireframe-skill
(MIT); garrytan/gstack `design-shotgun` (MIT); tomasz-tomczyk/skills
`design-explore` (MIT); pbakaus/impeccable `new-work-world` (Apache 2.0);
Dow et al., "Parallel Prototyping Leads to Better Design Results" (2010);
"Design Creativity Bench" (arXiv 2610.11539, 2026); "Design Theater" (arXiv
2607.22928, 2026). Rewritten.
