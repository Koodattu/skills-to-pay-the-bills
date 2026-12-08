---
name: koodattu-brainstorm
description: Brainstorm wide and wild from a rough idea, mapping every angle before anything is narrowed.
argument-hint: "[rough idea, problem, or question]"
disable-model-invocation: true
metadata:
  version: "1.0.0"
---

Takes a rough idea and maps the space around it: many different ideas, from
the obvious to the strange, so the user sees options they wouldn't have known
to ask for. You generate the ideas; the user reacts. Make no code changes.
Turning a pick into a spec is `/koodattu-spec`; stress-testing a settled plan
is `/mp-grill-me`.

Why a process: left alone, a model brainstorms the **defaults**, the same few
ideas every model and most people list, reworded, and within one session each
idea anchors the next, so the list narrows as it grows. Showing it example
ideas or a famous creative to imitate narrows it further. Working in separate
passes (short titles from changing angles, then push each one further, then
step outside the categories so far) widens it. The measure is **spread**: how
far apart the ideas are, not how many there are.

Show the results of steps 1 to 5 once, in step 6, rather than listing them
as you go.

## 1. Frame

Restate the idea in one line. Read only enough of the project or conversation
to understand the words of the request. Deep reading waits for step 5,
because what already exists anchors what you imagine.

Treat every ambiguity as a **fork** to explore, not a question to ask: if
"notifications" could mean push, email, or in-app, each gets ideas. Ask the
user only when the request can't be understood at all.

Write 3 to 5 reframes as "How might we…", each at a different level: the
literal ask, the job behind it, the problem behind that job, and one that
questions whether the problem needs solving at all.

Done when: the restatement, the forks, and the reframes are written.

## 2. Name the defaults

List the 5 to 10 ideas anyone would suggest first. They form the **obvious
pile**: shown and labelled, since some are right answers, but no later idea
may restate one in new words.

Done when: you'd bet most of the pile would appear if three other people
brainstormed the same request independently.

## 3. Diverge

Write titles only (a name and one line each), fast, with no judging and no
feasibility. Work in passes of one lens each.

- Draw 8 lenses and 8 domains at random from
  [references/lenses.md](references/lenses.md) with a shell random draw:
  `Get-Random -InputObject (1..36) -Count 8` in PowerShell, `shuf -i 1-36 -n 8`
  in bash, once per list. Choosing them yourself brings the defaults back.
  Lenses the user names are added to the draw.
- Pair lenses and domains in draw order, and write each pass as an ordinary
  person who works in or studies the domain (a pit-crew chief, a librarian),
  applying its habits and tools to the problem.
- When a drawn lens seems not to fit, force it once before redrawing; the
  forced fit is where far ideas come from.
- Run each reframe from step 1 through at least one lens.
- Each new idea must differ from every earlier one in **mechanism**, not only
  in wording or audience. A cousin of a listed idea is dropped; go further.
- Aim some ideas at the **tail**: ones you'd estimate fewer than 1 in 10
  brainstormers would reach. Impractical, unpopular, expensive, or
  embarrassing ideas are welcome there.

Done when: at least 40 ideas beyond the obvious pile, from at least 8 lenses,
and no two share a mechanism.

## 4. Push

Revisit every idea once and make it bolder and more specific: a bigger
version, a sharper twist, or one concrete detail that makes it real. Then
write 3 to 5 combinations, each merging two unrelated ideas from the list.

Then step outside: name the categories the list falls into so far, and write
5 ideas that fit none of them. Models drift toward software features, so when
most of the list is software, at least 3 of these are not.

Done when: every idea has been revisited, and the combinations and the 5
outside ideas are written.

## 5. Ground and cluster

Now read what step 1 skipped: the code, docs, data, and constraints the ideas
touch. Mark any idea where a mark applies, obvious pile included, and leave
the rest unmarked: **exists** when the project already has it, **blocked**
when a hard constraint stops it (name the constraint), **cheap** when
something already built gets it most of the way (name the file or feature),
and **trap** when it looks attractive but hides a cost: upkeep, a false
saving, something that won't scale, or a burden on users (name the cost).

When the reading shows a fork you missed in step 1 (a key word that means two
things in the code), it leads "What this surfaced", with which ideas it
changes.

Group the ideas into 4 to 8 clusters by underlying approach. If a cluster
turns out to be the obvious pile in new words, run another diverge pass with
fresh lenses.

Done when: every idea sits in a cluster and every mark names its evidence.

## 6. Present

Show every idea in its pushed form; the user scans for the one that sparks.
Use this shape:

```markdown
## <the idea in one line>
**Reframes:** <the How-might-we lines>
**Forks explored:** <the ambiguities you explored instead of asking>

### Obvious pile
- **<Name>**: <one line> *(mark, if one applies)*

### <Cluster>: <the approach in a few words>
- **<Name>**: <one line> *(exists | blocked: <constraint> | cheap: <what exists> | trap: <cost>)*

### Combinations
- **<Name>**: <one line> (<idea A> + <idea B>)

### Outside the categories
- **<Name>**: <one line>

### Picks
- **Safest bet**: <idea>, why, and the cheapest test that takes a day or less.
- **Biggest upside**: same.
- **Wildest that might work**: same.

### What this surfaced
Assumptions the ideas exposed, and questions worth answering before choosing.
End with one provocation: a question that challenges how the user framed the
idea.
```

Picks are suggestions, not decisions, and never a trap. End by offering
another round (name the directions: deeper into a cluster, wilder, or lenses
not yet drawn), saving to a file, or `/koodattu-spec` on a pick.

## More rounds

Everything already shown is off limits, including in new words. Draw fresh
lenses and lean toward the clusters the user reacted to. A "more like X"
round goes deep inside X's cluster; a "wilder" round writes only tail ideas.

Sources: jwynia/agent-skills `brainstorming` (MIT); lyndonkl/claude
`brainstorm-diverge-converge` (MIT); UditAkhourii/adhd (MIT); Meincke,
Mollick and Terwiesch, "Prompting Diverse Ideas" (2024); Zhang et al.,
"Verbalized Sampling" (2025); Jiang et al., "Artificial Hivemind" (2025);
arXiv 2602.20408 (fixation and personas, 2026); arXiv 2606.00875 (IDEAFix,
2026). Rewritten.
