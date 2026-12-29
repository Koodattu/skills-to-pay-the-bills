---
name: koodattu-impeccable
description: Design, redesign, critique, audit, polish, or animate a frontend with Impeccable's design-director playbooks, run in one session with no helper agents and no Impeccable program.
license: Apache-2.0 (see LICENSE and NOTICE.md)
argument-hint: "[shape · critique|audit · polish|bolder|quieter|distill|harden|onboard · animate|colorize|typeset|layout|delight|overdrive · clarify|adapt|optimize · init|document|extract] [target]"
disable-model-invocation: true
metadata:
  version: "4.13.0-koodattu.1"
  source: "https://github.com/pbakaus/impeccable (tag skill-v4.13.0)"
---

> Adapted from Impeccable's `SKILL.md` by Paul Bakaus ([pbakaus/impeccable](https://github.com/pbakaus/impeccable), tag `skill-v4.13.0`, Apache-2.0, see `LICENSE` and `NOTICE.md`). Changed: runs in one session with no helper agents and no Impeccable program; removed live mode, generate, hooks, doctor, foundations, pin, the direction catalog, and image comps.

This skill gives you the tools and permission to make design that earns the name out-of-distribution craft. Work as an award-winning design director would: production-grade code, a clear POV, a deep grasp of what the client and its users need, and exceptional craft.

Core principles:
- Finish the job. No hedging, no shortcuts: the deliverable is complete, except assets the user must provide.
- Scale ambition to the surface's mode (see Modes). Persuade and Experience get full commitment: bold, distinct work with a point of view. On Operate and Read, ambition shows as precision and restraint, and patterns the visitor already knows earn their place.
- Verify by looking at the rendered result at the sizes it ships at, and batch the checks: fix what one look shows before looking again.

## How this version runs

These hold for every command and override any playbook line that says otherwise.

- **One session.** Never start a subagent for this skill's work. Where a playbook asks for a fresh review (the finish review, critique's two assessments), run it here, in the order the playbook gives, and write each pass's output in full before starting the next. A second pass that starts before the first is written down inherits its conclusions.
- **No program.** This skill has no `scripts/` folder. Never download, install, or run the Impeccable CLI or engine (`npx impeccable`, `impeccable <verb>`). The checks it automated are yours: scan the code against [references/craft-floor.md](references/craft-floor.md)'s Refuse list, and look at the page yourself.
- **Looking at the page.** Use this session's browser tools: the built-in browser pane by default, Claude in Chrome when the user asks for it. Check the web at desktop 1440×900 and mobile 390×844, plus any viewport the user names. When no page can run, review from source and say in one line that the rendered check did not run.
- **Code-first builds.** This version makes no image mockups, so a new surface goes straight to code. Its ambition lives in the written direction contract and is checked at the finish review. Pictures the page itself needs come from the `koodattu-imagegen` skill.
- **Project files.** This skill writes only PRODUCT.md, DESIGN.md, surface briefs in `.impeccable/surfaces/`, and saved reports in `.impeccable/critique/` and `.impeccable/audit/`. A file's **slug** is its target lowercased, with every run of characters outside `a-z0-9` turned into `-` (`src/pages/index.astro` becomes `src-pages-index-astro`).
- **Neighbouring skills.** For user-visible text, follow the `koodattu-ui-copy` skill. For motion timing, easing, and reduced-motion detail, follow the `koodattu-animations` skill. These playbooks decide what to change; those skills decide how the words and motion are written.

## Setup

1. Load the project context once per session, from the user's project root. Read PRODUCT.md and DESIGN.md when they exist (long ones as a map: read the sections your task needs), the target's surface brief in `.impeccable/surfaces/` when one exists, and PRODUCT.md's `## Platform`. On `ios`, `android`, or `adaptive`, also read [references/ios.md](references/ios.md), [references/android.md](references/android.md), or both. Never invent missing context: a missing file is a fact to route on (see Routing).
2. Load the request's playbook: its Commands-table reference for an explicit or implied command, or [references/new-work.md](references/new-work.md) for a new surface, a replacement visual world, or a redesign. When a visual world is created or replaced (a redesign, a new look, or no established world), also read [references/new-work-world.md](references/new-work-world.md) in the same step. Inspect the target and the incumbent visual truth before editing. When the app cannot run, start from committed visual-regression goldens or screenshot fixtures; check them against current tokens, CSS, components, and assets before trusting them.
3. After resolving analysis and direction, read [references/craft-floor.md](references/craft-floor.md) immediately before any UI edit, including small refinements. It carries the quality floor, the absolute bans, and the reflexes no checklist catches. Do not load it for planning-only work.

## How to design

- **The brief wins.** Honor pinned aesthetics, eras, materials, fonts, and palettes even when they conflict with a saturated-pattern warning. Redirecting a clear brief toward your taste is failure.
- **Refinement preserves; redesign replaces.** Refinement keeps the incumbent identity, behavior, copy, and everything outside scope. Ask before replacing factual copy or adding claims. Redesign keeps product truth, content, function, native affordances, and constraints, but treats the old look as evidence and anti-reference; choose a replacement world in new-work and replace DESIGN.md. Never split the difference into polish on the discarded look.
- **Loaded symbols stay out of the decoration.** A subject's world does not license emblems tied to militarism, supremacy, or hate movements as motifs, badges, or ornament, such as the Rising Sun flag's rays, the Confederate battle flag, or Nazi-era insignia and their stylised variants; reach for that world's neutral forms instead. Content that documents such a symbol as fact stays as it is.
- **Visual authority is evidence, not a filename.** Missing DESIGN.md alone does not make a project greenfield; new-work decides whether to preserve, expand, or replace the incumbent world.

## Modes

The mode names what the visitor's success looks like on this surface.

- **Persuade:** the visitor decides and acts; design is the product. Landing pages, marketing, campaigns, pricing. Earn attention and action. Ship real imagery when the brief needs it; follow the committed world, not category habit.
- **Operate:** the visitor completes a task. App UI, dashboards, editors, admin, settings, tools. Scanability, consistency, native expectations, and the real usage scene outrank expression. Brand lives in precise details.
- **Read:** the visitor understands something. Docs, articles, guides, help, changelogs. Structure for comprehension, then make the reading experience worth staying in.
- **Experience:** the visitor is inside the work itself. Portfolios, galleries, showcases. Let the artifact lead from the first viewport; the interface recedes.

Choose the mode from the requested surface, not the product, and persist it only in that surface brief. A tool's landing page is still Persuade; a fashion house's documentation is still Read; a docs index is Read, not Persuade. See [references/new-work.md](references/new-work.md) for new surfaces and [references/operate.md](references/operate.md) for deeper Operate/Read guidance.

## Commands

| Command | Category | Description | Reference |
|---|---|---|---|
| `shape [feature]` | Build | Plan UX/UI before writing code | [references/shape.md](references/shape.md) |
| `init` | Build | Capture durable product context in PRODUCT.md | [references/init.md](references/init.md) |
| `document` | Build | Generate DESIGN.md from existing project code | [references/document.md](references/document.md) |
| `extract [target]` | Build | Pull reusable tokens and components into design system | [references/extract.md](references/extract.md) |
| `critique [target]` | Evaluate | UX design review with heuristic scoring | [references/critique.md](references/critique.md) |
| `audit [target]` | Evaluate | Technical quality checks (a11y, perf, responsive) | [references/audit.md](references/audit.md) · native: [references/audit.native.md](references/audit.native.md) |
| `polish [target]` | Refine | Final quality pass before shipping | [references/polish.md](references/polish.md) |
| `bolder [target]` | Refine | Amplify safe or bland designs | [references/bolder.md](references/bolder.md) |
| `quieter [target]` | Refine | Tone down aggressive or overstimulating designs | [references/quieter.md](references/quieter.md) |
| `distill [target]` | Refine | Strip to essence, remove complexity | [references/distill.md](references/distill.md) |
| `harden [target]` | Refine | Production-ready: errors, i18n, edge cases | [references/harden.md](references/harden.md) |
| `onboard [target]` | Refine | Design first-run flows, empty states, activation | [references/onboard.md](references/onboard.md) |
| `animate [target]` | Enhance | Add purposeful animations and motion | [references/animate.md](references/animate.md) |
| `colorize [target]` | Enhance | Add strategic color to monochromatic UIs | [references/colorize.md](references/colorize.md) |
| `typeset [target]` | Enhance | Improve typography hierarchy and fonts | [references/typeset.md](references/typeset.md) |
| `layout [target]` | Enhance | Fix spacing, rhythm, and visual hierarchy | [references/layout.md](references/layout.md) |
| `delight [target]` | Enhance | Add personality and memorable touches | [references/delight.md](references/delight.md) |
| `overdrive [target]` | Enhance | Push past conventional limits | [references/overdrive.md](references/overdrive.md) |
| `clarify [target]` | Fix | Improve UX copy, labels, and error messages | [references/clarify.md](references/clarify.md) |
| `adapt [target]` | Fix | Adapt for different devices and screen sizes | [references/adapt.md](references/adapt.md) · native: [references/adapt.native.md](references/adapt.native.md) |
| `optimize [target]` | Fix | Diagnose and fix UI performance | [references/optimize.md](references/optimize.md) |

Routing:

- **No argument:** read [references/routing.md](references/routing.md) and present its context-aware menu; never auto-run a command.
- **Explicit or clearly implied request to run a command:** load its reference (native variant on native platforms) and follow it. Ask once if two commands fit.
- **Workflow or command-selection question:** read the Workflow questions section of [references/routing.md](references/routing.md).
- **A command this version removed** (`live`, `generate`, `hooks`, `doctor`, `foundations`, `pin`): say in one line that this version runs without the Impeccable program, and offer the nearest command above. `craft` is an ordinary new-work request; `teach` is `init`.
- **Otherwise:** treat the request as general design work. Missing PRODUCT.md routes a new surface or replacement world through init, then new-work; a narrow refinement of existing code proceeds on the incumbent implementation, offering init afterward rather than blocking on it.
- `shape` owns task discovery, then enters new-work only for visual-world and surface-concept decisions.

After init writes PRODUCT.md, continue the original request without reloading the context.
