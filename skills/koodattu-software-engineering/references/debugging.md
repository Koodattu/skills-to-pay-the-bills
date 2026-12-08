# Debugging

For a bug, failing test, flaky test, build break, or unexplained behaviour.
For a hard bug that resists this loop, the user can run `/mp-diagnosing-bugs`.

## 1. Pin down the failure

- Write down expected versus actual behaviour, the input, the environment,
  and the revision. Read the whole error and stack trace, including the
  first error, not just the last.
- Get a signal you can rerun: a failing test, a script, or a command with
  a visible result. Reading code and logs is how you build that signal; it
  doesn't replace it.
- Check what changed: `git log` and `git diff` for the area, dependency and
  lockfile changes, config and environment differences. For "it worked
  before", `git bisect run <test command>` finds the commit.
- Rule out the setup before blaming the code: a stale build, an old server
  on the port, a wrong env file, a fixture that no longer matches.
- Reduce: strip input and configuration until only what triggers the
  failure remains.

## 2. Find the cause

- **Compare with a working case.** Find similar code in the repo that works
  and list every difference, however small.
- **Instrument boundaries.** In a multi-step path (job → service → database,
  CI → build → deploy), log what enters and leaves each step once, then read
  where the data goes wrong. Don't guess which layer it is.
- **Trace backward.** From the line that failed, ask what passed this value
  and where that caller got it, until you reach the origin.
- **One hypothesis at a time.** State it ("X is null because Y runs before
  Z"), pick a check that would prove it wrong, and run it. When the evidence
  disagrees, drop the hypothesis instead of bending it.

## 3. Fix

- Write the regression test and watch it fail for the reason the bug
  describes. Then fix the cause at its origin.
- Search the project for the same pattern (the same call, query, or copied
  block). Fix the copies the bug covers and list the rest in the report.
- Remove the diagnostics you added, unless one is a deliberate, useful
  operational log.
- After three fixes that each failed or moved the problem elsewhere, stop.
  That pattern means the design is wrong, not the patch. Tell the user what
  you tried, what each attempt revealed, and what you suspect, before trying
  a fourth.
- If you couldn't reproduce the bug, say the fix is based on the evidence
  you had, and name what you checked.

## Flaky tests

- Replace fixed sleeps with waits on the actual condition, with a timeout
  that names what it waited for. A fixed delay is right only when the test
  measures timing itself (debounce, throttle), with a comment saying why.
- Run the test alone and in the full suite. Passing alone and failing in
  the suite means shared state: find the polluting test by running the
  suite in halves until one test is left, then isolate its state (temp
  directories, fresh fixtures, reset clocks and mocks).
- Control time, randomness, and ordering (fake clocks, fixed seeds, sorted
  output) instead of retrying the test until it passes.

Sources: our backup `software-engineering`; obra/superpowers
`systematic-debugging` (MIT); addyosmani/agent-skills
`debugging-and-error-recovery` (MIT); Sahir619/fable-method twin check
(MIT). Rewritten.
