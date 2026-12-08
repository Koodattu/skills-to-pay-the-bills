---
name: koodattu-plan
description: Investigate the codebase read-only and write an implementation plan another session can execute.
argument-hint: "[task, spec path, or issue]"
disable-model-invocation: true
metadata:
  version: "1.0.0"
---

Produces a plan the user can trust nothing changed to make. Read-only: no
edits, installs, formatters, code generation, or git commands that touch the
tree or index. Searching, reading, `git log`, `git diff`, and `git blame` are
fine. Executing the plan is `/koodattu-implement`.

## 1. Investigate

- Read the spec or issue if one exists, then the project's instruction
  files and docs. Verify doc claims against the code; code wins.
- Find the entry points, the nearest similar feature, and its tests. The
  plan follows those patterns unless you can name why not.
- Read only what the change needs, and record the file and symbol behind
  every fact.
- Don't ask what reading can answer.

Done when: every fact the plan will rely on has a file and symbol.

## 2. Write the plan

Use these sections. "None" is a valid entry; invented risks are not.

- **Understanding:** the goal in two sentences and your confidence. If
  confidence is low, say what would raise it and mark affected steps
  provisional.
- **Findings:** the facts the plan rests on, each with `path:symbol`.
- **Design:** the approach, the modules and data flow it touches, and why
  it fits the codebase.
- **Alternatives:** one or two real ones and why they lose. If one is close,
  say so.
- **Steps:** ordered, each a vertical slice that leaves the build working,
  riskiest first. Each step names:
  - files to create or change;
  - interfaces it produces or consumes (exact names and types), so later
    steps agree;
  - the test to write first (name and what it asserts, with concrete
    values);
  - the command that verifies it, and what passing looks like.
- **Tests:** what to add or update and where.
- **Risks:** security, data, performance, compatibility, rollout, only
  where real.
- **Untested failure modes:** the inputs or conditions no step's
  tests cover that would most likely hurt a user, each with the step that
  should add its test.
- **Questions:** blocking ones, and non-blocking ones with your
  recommended default.

A step decides what the implementer can't decide alone. Leave out code
bodies that the signature and test already determine, and never write a
line that decides nothing ("handle edge cases", "add validation", "TBD").

Done when: each step could be done by someone who has read only the plan
and the files it names.

## 3. Check it

- Every requirement in the spec or request maps to a step.
- Names and types used in later steps match where they're defined.
- The plan is shorter than the code it describes.

Fix what fails, then show the plan. Offer to save it to a file. End with:
"Not implemented. Run `/koodattu-implement` when the plan is approved."

Sources: our backup `plan-architect`; obra/superpowers `writing-plans`
(MIT); addyosmani/agent-skills `planning-and-task-breakdown` (MIT).
Rewritten.
