---
name: koodattu-architecture
description: Design module boundaries and interfaces for a change or system by comparing three different designs.
argument-hint: "[what to design]"
disable-model-invocation: true
metadata:
  version: "1.0.0"
---

Designs structure before code: which modules exist, what each exposes, and
where the seams go. Task order is `/koodattu-plan`; restructuring existing
code without new behaviour is `koodattu-maintenance`. Make no code changes.

## Vocabulary

- **Module:** anything with an interface and an implementation, from a
  function to a service.
- **Interface:** everything a caller must know: types, invariants, ordering,
  error modes, config, performance.
- **Deep module:** a lot of behaviour behind a small interface. Callers get
  leverage; maintainers get locality (change happens in one place).
- **Seam:** where an interface sits and behaviour can be swapped. One
  implementation behind a seam is only indirection; two (production and a
  test fake count) make it real.
- **Deletion test:** if deleting a module would just move its complexity
  into callers, it's earning its keep; if the complexity vanishes, it was a
  pass-through.

## 1. Frame the constraints

Read the code involved and write down: the callers and what they need, the
data and who owns it, invariants, what must stay compatible, performance or
scale numbers, and each dependency's category:

| Dependency | Consequence for the design |
|---|---|
| In-process | Merge freely; test through the interface |
| Local stand-in exists (SQLite, in-memory filesystem) | Test with the stand-in; no port needed |
| Your own remote service | A port at the seam with HTTP and in-memory adapters |
| Third-party service | Inject it as a port; tests use a fake |

Done when: every constraint is backed by code you read or a statement from
the user.

## 2. Design it three times

Write three genuinely different designs, each under one pressure:

1. **Smallest interface:** one to three entry points, maximum behaviour
   behind each.
2. **Common caller first:** the most frequent use is one obvious call;
   rare cases cost more.
3. **Seams for change:** ports and adapters where dependencies or variants
   really differ.

For each: the interface (signatures plus invariants and error modes), a
short usage example from a real caller, what it hides, how it's tested, and
where it's weak. If the user asked for subagents, give each design to a
fresh subagent with the constraints from step 1.

Done when: the three designs differ in their interfaces, not just their
names.

## 3. Compare and recommend

Compare by depth, locality, seam placement, testability, and the cost of
getting from today's code to the design. Recommend one, or a hybrid, and
say why. Be opinionated; the user wants a call, not a menu.

Done when: the recommendation names what it gives up compared with the
other two.

## 4. Record the decision

If the decision will matter to someone reading the code later (a hard
reason a simpler design was rejected), offer an ADR in the repo's format,
or this one: context, decision, consequences, alternatives rejected. Then
stop.

Sources: mattpocock/skills `codebase-design`, `DESIGN-IT-TWICE.md`,
`DEEPENING.md` (MIT); addyosmani/agent-skills `api-and-interface-design`
(MIT); our backup `software-engineering` architecture reference. Rewritten.
