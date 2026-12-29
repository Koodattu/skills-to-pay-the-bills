---
name: koodattu-app-redesign
description: Rework an existing app, or one journey in it, by having blind agents do real tasks, comparing different structures, fixing the flows, and then giving it a look drawn from its own subject.
argument-hint: "[app folder or URL] [journey <task> | diagnose | flows | look | full]"
disable-model-invocation: true
metadata:
  version: "1.1.0"
---

Reworks one existing app per run: flows first, then look, with one stop where
the user picks the look. Invoking it is the user's request for the subagents
named below. It doesn't authorize committing, pushing, deploying, or touching
real data.

| Asked for | Do |
|---|---|
| `journey <task>` | Steps 1 to 4 and 7 for that one job. The cheap way to start |
| `diagnose` | Steps 1 to 3, then report. Changes no app code |
| `flows` | Steps 1 to 4, then 7 |
| `look` | Steps 1, 5, 6, 7 |
| `full` (default) | All steps, stopping at step 5 for the user's pick |

A new product is `/koodattu-build`; a wide spread of ideas for one screen is
`/koodattu-ui-brainstorm`.

The design rules live in the `koodattu-product-ui-ux` skill. Load it at the
start; steps below name the reference files to read from it.

## Why it works this way

- **Reviews polish the design they are shown.** Rounds of critique fix real
  faults and never ask whether another structure would do the job better. So
  structural problems get competing structures.
- **A model repeats itself across products.** Models change their designs
  between subjects far less than people do, and a critic who sees one app
  can't notice. So the look is compared with the user's other apps.
- **Model critics rate ease of use too kindly** and are close to guessing on
  two similar versions. So nobody here gives scores. Agents use the app and
  count; you confirm each finding yourself.
- **Feedback gets less useful with each round.** So rounds are capped.
- **Taste is the user's.** Agents narrow the field and the user picks.

## Gotchas

- **The old look protected as a rule.** DESIGN.md, a STATE.md line such as
  "keep the established tokens", or a "calm" in PRODUCT.md quietly forbids the
  whole job. Here they describe the present, not a limit. Behaviour, data,
  routes, accessibility, and legal text do stay.
- **Bugs crowd out design.** A loop that ranks by severity fixes sync errors
  for weeks. Log bugs you meet in the ledger's own list and keep going.
- **Fixture data hides the design.** One recipe called "Roasted carrots
  with-thyme" proves nothing. Seed what a user has after a month: 20 or more
  items, long Finnish names, gaps, and photos where users would have them.
- **A preview that isn't the product.** A signed-out or offline preview can
  lack features real users have, such as repeat or edit, and the Walkers then
  report them missing. Walk the signed-in app.
- **A leaked answer.** A Walker told the history, the suspected fault, or
  which version is newer reports that back as a finding. File names leak too.
- **Restyling a bad flow.** New colors on the same taps. Step 4 finishes
  before step 5 starts.

## 1. Prepare

1. Read the code for what the app *can* do, and list the jobs people open it
   for: at most 5, each with how often and in what situation (gym floor,
   stove, lunch queue). Rank by frequency, and mark a frequency as assumed
   unless usage data shows it.
2. For each job, write the end state that must be true, what must stay
   unchanged, and the costliest likely mistake.
3. Run it from a copy or worktree, because dev servers rewrite tracked files.
   Run it signed in, the way users get it, with a synthetic account, the
   project's simulated email, and the realistic data above. Never sign in as
   the user or use their live data.
4. Capture every main screen at phone and desktop width, light and dark, into
   `work/redesign/before/`.

Done when: the job list is written, the app runs with a month of data, and the
captures exist.

## 2. Walk

First do every task yourself and write down what you noticed, so the reports
can't steer you.

Then start two Walkers from [references/briefs.md](references/briefs.md), one
new to the app and one regular, with tasks covering every job. The regular's
tasks include one mistake to correct and one interruption to come back from.
Add one Content reader on the captures, and the Look test when the look is in
scope. Tasks name an outcome in everyday words, never a button.

Before starting them, open the URL as they will, then close your own tab: a
second tab can lock the app's storage. Give each Walker its own origin.

If subagents can't use a browser, or none are available, walk it yourself and
call the result an informed review, not a blind one.

Done when: every job has step counts from both Walkers, and your own notes
predate theirs.

## 3. Verify and rank

Repeat every reported problem yourself in the running app, check what was
actually saved, and look in the code for a condition that hides the missing
feature. Keep the problem with evidence (a count, a pixel position, a
screenshot, a `file:line`), or drop it with the reason. Expect to drop some:
Walkers can't tell a fault from the test setup. Agreement between agents that
share a model isn't proof.

Read `references/principles.md` in `koodattu-product-ui-ux` to look for causes
and for faults nobody reported.

Write `work/redesign/LEDGER.md`: per job, today's taps, typing, screens,
scrolls, and wrong turns next to the **floor**, the fewest inputs the job needs
if the app used all it already knows. Then the confirmed problems, ordered by
job frequency × cost. A problem in a daily job outranks a worse one in a yearly
job.

Done when: every report line is confirmed or dropped, and every job has a
floor.

## 4. Fix the flows

Read `references/structure.md` in `koodattu-product-ui-ux`.

1. Sort the confirmed problems. A **local** one has an obvious fix: make it. A
   **structural** one is about what comes first, what is grouped, or how the
   main action works.
2. For each structural problem, draw grey boxes with real text, same content
   and phone size, in the hardest state: today's design, the smallest change,
   and a different organisation. Write what each gains and what it makes
   worse. Today's design wins a tie. Ask the user only when the choice
   depends on their priorities.
3. Build the winner in the app's current style, one job at a time.
4. Send in new Walkers who have never seen the app, with the same tasks and a
   neighbouring one.

A shorter path that makes a mistake likelier loses.

Done when: every job is at its floor or the gap has a written reason, no job
got worse, the saved result is right, and new Walkers report no confirmed
problem in a daily or weekly job.

## 5. Find the look, then stop

Read `references/direction.md` in `koodattu-product-ui-ux`.

1. Measure against the user's other apps:
   `python scripts/family_check.py NAME="GLOB" ...` prints apps that share a
   background and accent.
2. Write three directions with different leads. One stays close to today's
   look, so "keep it" is a real choice. Draw each as a static HTML page
   showing the same three screens: the most used, the densest, and an empty
   one, in light and dark, with real content.
3. Drop or redo any direction that fails the data test or the swap test, or
   that `family_check.py` calls TWINS with a sibling.
4. Show them side by side, with each one's lead and its weakness, and recommend
   one. **Stop until the user picks.**

Done when: the user has picked, mixed, or rejected.

## 6. Build the look

Change tokens and shared components first, then the subject component, then
screen by screen. Rewrite DESIGN.md to the new direction: its lead, supports,
and limits, the direction that lost, and why, so later sessions keep it.
Strings follow `koodattu-ui-copy`.

Done when: no screen still has the old style, in either theme.

## 7. Prove it and stop

- Walkers again: no job costs more than after step 4.
- After a look change, Look test again: three agents, new screens mixed with
  siblings (`python scripts/blind_sheet.py`). Nobody merges this app with a
  sibling, and two of three name its subject.
- `koodattu-verify` for behaviour, contrast, and the project's own checks.

Fix confirmed failures and repeat, **at most two rounds**. Stop earlier when
only taste is left. A serious problem that survives is reported as open, never
as done.

Finish by showing the user, for each job: before and after with the counts,
what got worse, what was rejected, and what only people can judge. Give them
one neutral task to try on a real person: an outcome in everyday words, no
hints, and what to watch for.

Sources: Design Creativity Bench (arXiv 2610.11539); "MLLM as a UI Judge"
(arXiv 2510.08783); UXBench (arXiv 2606.16262); Duan et al. (arXiv
2403.13139); Dow et al., "Parallel Prototyping" (2010); Contra Labs "Design
Crit"; Anthropic, "Harness design for long-running application development";
NN/g on heuristic evaluation; Codex's journey review of December 2026.
