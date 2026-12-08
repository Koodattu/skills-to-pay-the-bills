# New visual work

> Adapted from `reference/new-work.md` in [pbakaus/impeccable](https://github.com/pbakaus/impeccable) (tag `skill-v4.13.0`, Apache-2.0, see `LICENSE`). Changed: code-first only; no direction catalog roll, decision page, or image comps; the finish review and DESIGN.md write run in this session.

## Contents

1. Decide what is already true
2. Ask what will change the work
3. Choose the right amount of invention
4. Commit the world
5. Record the decision
6. Build with full commitment
7. Inspect and finish

Use this flow for a new surface or a replacement visual identity. PRODUCT.md owns product truth. DESIGN.md owns durable visual decisions. A surface brief keeps strategy that belongs to one route or artifact. Complete [init.md](init.md) first when PRODUCT.md is missing; a missing DESIGN.md does not route back to init.

## 1. Decide what is already true

Read DESIGN.md, representative code, tokens, components, and assets.

- **Redesign:** preserve product truth, content, function, constraints, and explicit brand commitments; replace the old visual world rather than polishing it. The old look is evidence of what the subject is, not authority over what it becomes.
- **Established world:** inherit it. A missing DESIGN.md does not erase a coherent identity already in code; document that identity instead of inventing a replacement.
- **Incomplete brand:** preserve confirmed assets and recognizable traits, then expand the system with the user for this surface.
- **No visual authority:** create a new world with the user.

A section, component, feature, or state inside an established surface inherits that surface. Never turn a local addition into a new identity exercise.

## 2. Ask what will change the work

Before implementation, get the user's answer with the AskUserQuestion tool. Ask two or three related questions; a precise request needs only a compact confirmation. Skip settled facts, not the confirmation: DESIGN.md settles the visual world, not this surface's purpose or concept.

- **Persuade:** who must act, what they should believe, which real proof, content, or assets earn that belief.
- **Operate:** the task, information, important states, frequency, constraints.
- **Read:** the reader's question, source material, structure, wayfinding.
- **Experience:** what leads, how exploration unfolds, which interaction or transition matters.

Across modes, ask what success looks like, what must remain untouched, and what would make a polished result feel wrong. Never ask for CSS values or canned aesthetic lanes. On a new or replacement world these are product questions only: propose no look of your own before the direction round in [new-work-world.md](new-work-world.md), because a direction named in a question is the one the answer confirms.

## 3. Choose the right amount of invention

### Extend an existing surface

Inherit its world and composition. Resolve only the new purpose, content, hierarchy, states, interaction, and how the addition joins the surrounding experience. No concept round, and no DESIGN.md change unless the user approves a durable system change.

### Create a whole surface inside an established world

Keep the visual system fixed. Derive five to seven materially different structures from the content, task, and user behavior, and rank them by resonance. For a genuinely open whole page, screen, or flow, put three before the user with the AskUserQuestion tool: your top-ranked structure plus the two that differ from it most, so the ranking rut does not decide alone. Give each the same anatomy in two or three lines: what leads the first viewport, the reading or task order, and where the primary action sits. Every option visualizes composition, not identity: the world is settled. The user's pick is the approval; build it. Never run this round for a local extension or a precisely specified narrow request; shape those directly.

### Create or replace the visual world

Read [new-work-world.md](new-work-world.md) now and follow it: this path's steps and the direction round live there. Come back for step 4 once a direction is chosen.

## 4. Commit the world

Pick a color strategy before picking colors: Restrained (neutrals tinted from the world plus one accent; common on screens people operate or read, where the mode's rules still ask colour to do real jobs), Committed (one saturated color carries 30-60% of the surface), Full palette (3-4 named roles), or Drenched (the surface IS the color). Persuade and Experience surfaces have permission for the bolder strategies; take them when the brief allows. Color commits at page scale: fields that own whole regions, not accents scattered over a neutral ground. Dark or light is never a default: write one sentence of physical scene (who uses this, where, under what light) and let it force the answer.

Choose faces like objects from the subject's world, in the mode's register. Operate and Read surfaces are well served by system stacks and workhorse UI faces; Persuade and Experience surfaces want faces with a point of view, and these training-data defaults mean you stopped looking: Fraunces, Playfair Display, Cormorant, Lora, Crimson, Newsreader, Syne, Space Grotesk, Space Mono, IBM Plex, Inter-as-display, DM Sans, DM Serif, Outfit, Plus Jakarta Sans, Instrument Sans. Naming one of these faces anyway requires a reason no other face could satisfy, and a subject association is never that reason: books wanting a serif, bookshops wanting hand-lettering, and tech wanting a mono are the associations the list exists to break.

Calibration: AI-generated interfaces cluster around a few looks regardless of subject: warm cream ground, high-contrast serif display, and a terracotta or signal-red accent; near-black with one neon accent and glowing edges; broadsheet-editorial hairlines, italic display serif, and small tracked mono labels; flat saturated ink with black boxes, hard offset shadows, and heavy condensed display type. All are legitimate when the brief calls for them. Where the brief leaves the aesthetic free, landing in one means the self-check failed: if someone could guess your aesthetic from the category alone, or from category-plus-avoidance, rework until neither answer is obvious. Energy is not the enemy of trust: a brief's negative constraints (no gamification, no hype) rule out those devices, not exuberance, and adjectives describing the product's behavior (quiet support, calm coaching) do not dictate the surface's energy. A bookish, warm, or child-facing subject does not soften the calibration: book cloth, thread, jackets, endpapers, and shelf ephemera span the whole saturated spectrum, and cream paper is the smallest corner of that world; landing on cream plus serif for a book subject is the default wearing the subject's clothes. A brief-pinned world pins the world, not its softest rendition: the pinned world's full material range stays in play, and a rendition matching what any model ships for that world failed the self-check at execution rather than selection.

Your measured rendition prior: warm, bookish, family, and child-facing subjects come out as cream grounds, serif display with italic accents, and lamplight, even when the chosen direction never asked for them. Treat that first palette as already spent. Before writing code, reread your OWN-WORLD block: when it says cream, paper, parchment, ivory, or lamplight for a Persuade surface the brief did not pin, the rendition failed and you rework it from the world's saturated materials first. The same subject renders as bookcloth, thread, jacket, and endpaper color on other models; nothing about the subject requires your default.

## 5. Record the decision

Before code, record the chosen direction as a development-only contract under `## Direction contract` in the surface brief, `.impeccable/surfaces/<slug>.md` (slug rule in SKILL.md). Read the brief first when it exists and update it rather than replacing it. A direction contract is durable route or artifact strategy, so create the brief even when no other surface strategy needs persistence. Use six short blocks, roughly 150 words; do not spend tool calls counting words.

- **THESIS:** the one idea this surface owns and the category-default arrangement it refuses.
- **OWN-WORLD:** the palette and component language, specific enough to be recognizable with all content removed.
- **STORY:** what the visitor understands, believes, and does.
- **FIRST VIEWPORT:** the exact composition, what is where and at what scale, and where the primary action sits.
- **FORM:** the chosen form and its position on your ordered list; when the user or brief pinned the direction whole, write `pinned` followed by the quoted words that pin it.
- **FINISH:** verbatim "unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, and DESIGN.md".

Add a named signature interaction and the motion grammar to FIRST VIEWPORT or STORY: on a code-first build they carry the ambition a picture would have, and the finish review audits them in behavior. The surface brief is the reminder later sessions reload: a page that looks complete with the FINISH line undischarged is not done. If a block reads like a mood, the direction is not decided yet.

Keep the rest of the brief small: scope and visitor mode; audience, job, action/task, proof/content, and constraints; memorable moment; unresolved decisions. Do not copy global product truth or DESIGN.md tokens into it. After writing, read the brief once more and confirm all six blocks are present before building.

Never copy the direction contract into implementation source or any browser-delivered artifact. This includes HTML or framework comments, hidden DOM, `<template>` elements, `data-*` attributes, rendered JSX or TSX output, serialized props or state, React Server Component payloads, client bundles, metadata or JSON-LD, accessibility-only text, and files served beside the artifact. A compiler or optimizer removing development metadata is not a safety boundary.

On a new or replacement world, DESIGN.md is written at finish, from the built world (section 7); a rulebook written before the build gets defended against reality instead of describing it. A new world shipped with no DESIGN.md is still an incomplete run. An ordinary extension does not rewrite DESIGN.md.

For `shape`, return the selected direction to [shape.md](shape.md) and stop before persistence or implementation.

## 6. Build with full commitment

Build the chosen direction, not a safer interpretation of it. The form supplies structure, reading order, component conventions, and native motion; the product supplies every fact. Commit every atom: nav, buttons, inputs, and links are rebuilt in the form's vocabulary, and a stock component inside a committed form is a lapse. Land the first build fully committed; the passes that follow exist to make the committed thing clear and effective, never to dilute it. In unattended work, the safe rendition is the known risk.

- **The first viewport is a thesis, not a header.** Demonstrate the mechanism immediately, at the scale the form has in life; do not trap the concept inside a standard hero or card shell. The memory test: if someone left after one viewport, what would they describe an hour later? If the honest answer is a mood, the concept has not committed yet.
- **Prove, don't claim.** Show the subject doing its job: the interface at work, the mechanism dramatized, specifics a competitor could not copy-paste. Demonstration data is design material: author it at full fidelity and label it synthetic; claims stay uninventable.
- **Author the assets; never substitute chrome.** Great surfaces live on carefully made content: names, entries, copy, covers, thumbnails, textures. In greenfield work every blank the ask round left open is yours to author at production fidelity; content is authorable, claims are labelable, no section is omittable. Gradients, glass, generic icon tiles, and many-vertex `clip-path` polygons where an authored asset belongs are the gap wearing chrome.
- **Draw a print material in its own technique.** A world whose illustration is engraved, etched, or pen-and-ink is drawn as line: strokes carry the form, hatching (SVG patterns clipped to each shape) carries the tone, and colour sits inside the lines as a translucent wash. Flat fills under a thin outline read as clip-art, which the finish review sends back. Use the world's own assets or one drawn subject per plate; never write a drawing engine.
- **Build the form's web leverage.** When the chosen world names a technique (canvas, WebGL, view transitions, generative motion), build the technique itself, not a static imitation of it.
- **Pace the scroll like a studio.** Vary density, scale, image, motion, and quiet inside one grammar; a dense passage earns a quiet one, and the page ends anchored by a real close. One spacing rhythm throughout, with more space above a heading than below it.
- **Use real, verified imagery when the brief implies it.** Search for the subject's physical object rather than the category; one decisive photo beats five mediocre ones. Verify stock URLs resolve, and record where each image came from so the user can check its licence.
- **Author motion as material.** Give the page the form's native motion once, orchestrated, rather than scattered hover effects. Bound expensive effects and keep content visible by default.

Preserve semantics, accessibility, performance, responsiveness, project conventions, and working behavior.

## 7. Inspect and finish

**Inspect.** Look at the surface at its target sizes in one pass per breakpoint: on the web, desktop and mobile with this session's browser tools; on a native platform (`ios` / `android` / `adaptive`), the shipped device classes per OS, captured from the simulator or emulator as the platform reference's Verifying the build section describes. When the user's actual viewport is known (the browser pane's size, a named resolution), add that width: the width that breaks is the one the user sees first. Settle or disable entrance motion before capturing, and capture full pages from the document top; an element hidden by animation timing reads as missing. On anything interactive, one more pass drives every interaction and reachable state (open, closed, hover, focus, error, empty, overlong content) and checks each for overlap and clipping. Critique the render against the user's request, then walk the direction contract over the captures: the first viewport keeps its promise; every action STORY promises has a working element; every subject drawn in code reads at a glance, at its shipped size, as what it depicts. On a Persuade surface, a first-time visitor should know what this is, why it matters, and what to do within seconds, in the form's own vocabulary.

**Fix once.** Fix material gaps in one batch, then confirm once with a fresh look at the same viewports; no per-tweak captures. On the web, also check the changed files once against [craft-floor.md](craft-floor.md)'s Refuse list and fix what is mechanical. After that confirmation the build's own polishing is over: no further defect hunts or rebuilds; what remains goes through the finish review.

**Finish review.** Read [finish-review.md](finish-review.md), step fully out of the build, and run it over the final captures, the direction contract, and the changed files. Write its full output before acting on any of it. Act on the disposition word; there are exactly four. **recapture:** the evidence failed, not the build; recapture what the review names and run a full review again. **rebuild:** fidelity failed wholesale; rebuild the named regions, recapture, and run a fresh full review, never a verdict pass. Tell the user what is happening rather than asking permission to fix a failure; consult them only on a second rebuild or when rebuilding would discard content they approved. **fix:** apply the material fixes in one batch, recapture the same viewports, and run the review's Verdict Pass, scoring every fix resolved, partial, or unresolved. **ship:** nothing is owed; continue to documentation. In an attended session, fixes scored partial or unresolved get one more batch and verdict; when open items remain after that, put the table in front of the user and let them choose between shipping as it stands and another round. Unattended, one correction round is the ceiling. Stop the moment a round resolves nothing, and work only from the review's findings, never a re-opened hunt of your own.

Report the verdict under the review's own disposition word and at its actual scope. A verdict pass scores the listed fixes and nothing else: "all three fixes scored resolved" is a claim it supports, "no material issues remain" is not. A table with open material findings is never announced as a pass. When the user answers a ship with evidence against it (their own screenshot, a named mismatch), that evidence outranks every capture you made: run a new full review with it as primary evidence.

**Document.** On a new or replacement world or an approved system change, write DESIGN.md from the built world with [document.md](document.md). When a DESIGN.md already exists, show it to the user and ask with the AskUserQuestion tool: refresh, overwrite, or merge; write nothing over it without that answer. Every token and rule must be evidenced by the built code, never by the plan: where the contract's OWN-WORLD and the build diverge, the build wins and the prose may note the divergence. Check every prohibition you record against the world's own materials, and never record a value to make a finding disappear. Never canonize a craft-floor refusal: an element the floor bans that the build still carries is named as a defect in your closing message, never written down as a rule future surfaces inherit. Ordinary extensions compare the finished build against the incumbent system and preserve its files; report pre-existing drift without repairing it unasked. Finish only when the review and the documentation are complete.

**Final response.** Open with the result, not the process: when the build finished, one line saying the page is ready and exactly how to open it (the running dev server's URL, else the command that serves it, else the file path), then the verdict at its scope; when it did not, say what is left and still how to open what exists. List any synthetic demonstration content and sourced images the user should replace or check.
