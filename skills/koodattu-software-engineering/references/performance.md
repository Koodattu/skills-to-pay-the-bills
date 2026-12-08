# Performance

For slowness, comparing implementations, or reporting that something got
faster. Don't start profiling for unrelated edits.

## Measure fairly

- State the question, workload, unit, and what the timer covers. Keep
  startup, steady state, and end-to-end latency apart when they differ.
- Compare like with like: same build mode, input data, concurrency, cache
  state, and machine. A comparison of defaults is valid only as a
  comparison of defaults.
- Read the benchmark harness before trusting its number.

## Make sure the work happened

- Await async work and consume lazy results inside the timed region. Timing
  promise creation, a generator, or request dispatch skips most of the work.
- Count completed, failed, and skipped operations separately. Fast failure
  is not fast success.
- Check the output against an independent expectation (count, content,
  checksum). Equal output size can hide wrong output.
- An optimization that skips valid work is a correctness bug.

## Variation and scope

- Repeat runs, alternate their order, and report sample count and spread
  with the central value. A single run is a rough estimate; label it so.
- Profile when finding the bottleneck would change your next step. Profile
  separately from the final timing if the profiler slows execution.
- Bound the claim: a helper that takes 5 ms of a 100 ms request can save at
  most 5 ms. A bigger measured gain needs an explanation.
- Use tools that exist on the host. Linux commands aren't Windows defaults.

## Report

Workload and configuration, completed work and errors, timer boundary,
units, repeated-run summary, and limits. Say when a difference is within
noise. Keep the cause tentative until it's shown.

Sources: our backup `software-engineering` (adapted from cursor/plugins
pstack `benchmark-checklist`). Shortened.
