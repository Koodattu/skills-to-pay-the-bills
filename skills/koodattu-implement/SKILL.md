---
name: koodattu-implement
description: Execute an approved plan or spec slice by slice, verifying each slice, then report against the plan.
argument-hint: "[plan path, spec path, or issue; empty uses the plan in this conversation]"
disable-model-invocation: true
metadata:
  version: "1.0.0"
---

Carries out an approved plan. How to write each piece of code comes from the
area skills (`koodattu-software-engineering`, `koodattu-product-ui-ux`, and
the others); this skill owns the order, the checks, and the report.

## 1. Load

- Read the plan or spec in full. For an issue reference, fetch it and state
  its title. If none was given and there's no plan in this conversation,
  ask for one.
- Run `git status` and note uncommitted changes; they stay untouched.
- Run the project's tests for the affected area once to record the
  starting state, so later failures are known to be new or old.

Done when: you can list every step and know which tests already fail.

## 2. Work slice by slice

For each step, in order:

1. Write the test the step names and watch it fail for the right reason.
2. Write the code that makes it pass, following the area skills.
3. Run that test file and the type check. Run the full suite at the end
   of the plan, not after every step.
4. Move on only with the build working.

When reality disagrees with the plan, decide and keep going:

- **The code is wrong:** debug it (`koodattu-software-engineering`).
- **The plan is wrong** (a step contradicts the spec, an interface doesn't
  exist, a better path is obvious): make the smallest change that honours
  the spec and write down the ruling for the report.
- **Stop and ask only** when the fix would change scope, a public
  contract, or data, or after three failed attempts at the same step.

Done when: every step is done or has a written ruling.

## 3. Finish

- Run the full test suite, lint, and type check.
- Run `koodattu-verify` on the whole change.
- Reread the plan line by line against the diff.

Commit only if the user asked for commits; `/koodattu-open-pr` handles
commit, push, and the pull request.

Done when: the full suite has run after the last edit and every plan item
is matched in the diff.

## 4. Report

One line per plan step: done, changed (with the ruling), or skipped (with
why). Then the checks you ran and their results, anything you couldn't
verify, and follow-ups you noticed but didn't do.

Sources: mattpocock/skills `implement`, `implement-spec` (MIT);
obra/superpowers `executing-plans` (MIT); addyosmani/agent-skills
`incremental-implementation` (MIT). Rewritten.
