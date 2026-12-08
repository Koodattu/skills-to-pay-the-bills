---
name: koodattu-code-review
description: Review a diff, branch, or pull request for bugs, spec fit, and repo standards, or weigh review feedback someone else wrote.
argument-hint: "[base ref | PR number | 'feedback'] [fresh]"
disable-model-invocation: true
metadata:
  version: "1.0.0"
---

Two modes: **review** a change (the default), or **feedback** when the user
pastes or points to review comments to act on. Reviewing is read-only unless
the user also asks for fixes. Claude Code's built-in `/code-review` is the
multi-agent alternative.

## Review

### 1. Pin the scope

| Asked for | Diff |
|---|---|
| Branch or PR since it diverged | `git diff <base>...HEAD` (three dots: from the merge base) |
| GitHub PR by number | `gh pr diff <n>` and `gh pr view <n>` |
| A commit | `git show <sha>` |
| Staged / unstaged / all local work | `git diff --cached` / `git diff` / `git diff HEAD` |

`git status` shows untracked files the diffs miss. If no base was given and
the branch isn't the default branch, use the default branch. Never stash,
reset, or switch branches to make reviewing easier.

Done when: the diff is non-empty and you can name exactly what it covers.

### 2. Find the yardsticks

- **Spec:** issue references in commits or the PR body, a path the user
  gave, or a matching file under `docs/` or `specs/`. If none, say so and
  skip the spec axis.
- **Standards:** `CLAUDE.md`, `AGENTS.md`, `CONTRIBUTING.md`, style guides,
  and lint config. Skip anything the tooling already enforces.

### 3. Review

Read the changed code and enough of its callers, tests, and contracts to
judge it. For each axis, look for:

- **Correctness:** wrong conditions, unhandled errors, null and empty
  input, off-by-one, races, missing cleanup, changed meaning for other
  callers (shared defaults, serializers, cache keys).
- **Spec:** requirements missing or partial, behaviour nobody asked for,
  and requirements implemented wrongly. Quote the spec line.
- **Tests:** would they fail if the code were wrong? Expected values
  computed by the code under test, assertions on mocks, and untested
  error paths are findings.
- **Security:** untrusted input reaching queries, shells, HTML, or paths;
  missing authorization on the specific resource; secrets in code or logs.
- **Performance:** N+1 queries, unbounded fetches or loops, work in hot
  paths, only where the scale makes it real.
- **Standards:** breaches of documented rules (cite the rule), then
  judgement calls labelled as such: unclear names, duplicated logic,
  speculative abstraction, a conditional bolted onto an unrelated flow,
  pass-through wrappers. Documented repo rules override these.

With `fresh`, also give the diff and spec, without your conclusions, to a
fresh subagent asked to find what's wrong, then check each of its findings
against the code yourself before keeping it.

### 4. Report

Findings ranked by impact, each with `path:line`, the trigger (the input
or state that breaks it), the consequence, and a concrete fix. Mark each
**confirmed** (you traced or ran it) or **suspected** (needs a check). No
quota: if nothing is wrong, say so and name what you didn't check. Keep the
spec and standards findings in separate sections so one doesn't hide the
other.

## Feedback

For review comments written by someone else:

1. Read all of it first. If any item is unclear, ask about those items
   before changing anything; items are often related.
2. Check each item against the code: is it true here, does it break
   something else, is there a reason for the current code?
3. Reply per item: agree and fix, or disagree with the technical reason.
   No performative agreement.
4. Fix one item at a time and run the tests after each.

Sources: mattpocock/skills `code-review` (MIT); obra/superpowers
`requesting-code-review`, `receiving-code-review` (MIT);
addyosmani/agent-skills `code-review-and-quality`, `doubt-driven-development`
(MIT); our backup `software-engineering` review reference. Rewritten.
