---
name: koodattu-verify
description: Proves a code change works before it is called done, by running it, using it, looking at it, and rereading the diff. Use before saying a task is done, fixed, working, or passing, before handing work back after implementing a feature or fix, after a subagent reports success, and whenever a UI, CLI, API, or script was changed and has not yet been run.
metadata:
  version: "1.2.0"
---

# Verify

Covers the check between "I changed the code" and "it's done". It runs on
your own work. Reviewing someone else's diff is `/koodattu-code-review`;
how to write good tests is `koodattu-software-engineering`.

## Gotchas

- **Claims without a fresh run.** "Should work", "tests pass" from an
  earlier run, or a passing linter standing in for a build. Every claim in
  the final report needs a command or observation from after the last edit.
- **Wrong process, convincing result.** An old dev server on the port, a
  stale build, or a cached bundle gives a green result for code that never
  ran. Confirm the process you check started after your change.
- **Staged success.** Setting state through `evaluate`, a debug flag, or a
  pre-filled fixture and screenshotting the result proves the screen can
  render, not that the action works. Sign off only on real input: clicks,
  keys, requests, CLI arguments.
- **Happy path only.** The main flow works; the empty state, the error, the
  second click, and the narrow window were never seen.
- **Trusting a report.** A subagent or script that says "success" is a
  claim. Check the diff and rerun the check yourself.
- **An empty search taken as proof.** A grep that finds nothing may have the
  wrong pattern, path, or file filter. Before claiming "no other callers" or
  "none left", show the same search finds one match you know exists.
- **Tests green, requirement missed.** Passing tests prove what the tests
  check. Reread the request and confirm each item separately.

## Steps

1. **List what you will claim.** From the request, the behaviour you built,
   and what your final message will say, write the list of claims. Each
   gets one check. Add two off-path cases that could break: empty or huge
   input, an error from a dependency, a double submit, a reload mid-flow.
   Skip those two for a purely visual change: colour, spacing, type, or
   static layout, with no change to behaviour, data, or logic.

   Done when: every claim, and both off-path cases where they apply, has a
   planned check.

2. **Run the checks** with the project's own commands, choosing by what
   changed:

   | Changed | Check |
   |---|---|
   | Logic, library code | The relevant tests, plus the repo's type check and lint |
   | CLI or script | Run it with real arguments; check exit code, output, and files written |
   | API or backend | Send a real request; check the response and the stored state |
   | UI | Use it in a browser, then a visual pass: [references/ui-qa.md](references/ui-qa.md) |
   | Build, config, dependency | A clean build and the app starting |
   | Bug fix | The original reproduction now passes, and the regression test fails without the fix |

   Run each command once after the last edit; rerunning unchanged code adds
   nothing. Read the full output: exit code, failure count, and warnings
   that are new.

   Aim for checks that finish in about a minute. While iterating, check only
   what the edit could affect, then run the full set once at the end. In
   scripts you write, wait for a condition instead of a fixed pause, and run
   independent cases at the same time, except when measuring speed or
   smoothness.

   Done when: every planned check has a result from after the last edit.

3. **Reread the diff.** Look for leftover debug code, temporary files,
   commented-out code, unrelated edits, callers you didn't update, and
   secrets.

   Done when: the diff contains only the change and its tests.

4. **Report** each claim with its evidence (the command and its result, or
   what you saw), anything you couldn't check and why, and the defect
   classes you looked for and didn't find. If a check failed, report the
   failure; don't reword the claim to fit.

   Done when: no claim in the report lacks evidence or a stated gap.

Clean up only what your checks created: servers you started, temp files,
test data.
