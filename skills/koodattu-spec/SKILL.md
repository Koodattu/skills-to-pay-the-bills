---
name: koodattu-spec
description: Turn an idea or the current conversation into a spec with testable acceptance criteria.
argument-hint: "[feature or idea; empty uses the current conversation]"
disable-model-invocation: true
metadata:
  version: "1.0.0"
---

Writes a spec: what to build and how to tell it's done, from the user's
point of view. It doesn't break the work into tasks (`/koodattu-plan`) or
interview the user at length (`/mp-grill-me`). Make no code changes.

## 1. Gather

Use what the conversation already settled, then read the code the feature
touches: entry points, similar features, data models, the project's terms.
Don't ask what the code or docs can answer.

If something that changes the spec is still unknown, ask at most three
questions in one message, each with your recommended answer. If far more is
open than that, say the idea needs `/mp-grill-me` first and stop.

Done when: every section of the template below can be filled from the
conversation, the code, or a stated assumption.

## 2. Check the scope

If the request bundles capabilities that could ship and be tested
separately (accounts, billing, notifications), propose splitting it: a short
table of parts, what each depends on, and the build order. Write one spec
per part, starting with the first, after the user agrees.

Done when: the spec covers one capability, or the user chose to keep it
whole.

## 3. Write the spec

```markdown
# <Feature>

## Problem
Who has the problem, what it is, and why it matters now.

## Solution
What changes for the user, described from their side.

## Acceptance criteria
1. <Observable condition: given <state>, when <action>, then <result>>
2. ...

## Out of scope
What this deliberately doesn't do, including tempting adjacent features.

## Constraints
Platforms, performance numbers, compatibility, compliance, deadlines.

## Decisions
Modules touched, interfaces, data shape, API contracts, and the reason
for each choice. No file paths or code; they go stale.

## Testing
The public interfaces the tests will go through, and similar tests
already in the repo to copy.

## Open questions
Each with a recommended default and whether it blocks starting.
```

Write criteria a tester could check without asking you: numbers instead of
"fast", named states instead of "handles errors", the exact behaviour for
empty, invalid, and unauthorized input.

Done when: every criterion names an observable result, and nothing in
Decisions contradicts a criterion.

## 4. Save and stop

Save it where the repo keeps specs (look for `docs/`, `specs/`, or an
existing spec). If there's no such place, show it in the chat and offer a
path. Summarize the open questions, then stop: planning starts when the user
approves the spec.

Sources: mattpocock/skills `to-spec` (MIT); addyosmani/agent-skills
`spec-driven-development` (MIT); obra/superpowers `brainstorming` (MIT).
Rewritten.
