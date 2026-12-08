# Testing

For writing, changing, or judging tests. A test earns its place by failing
when a realistic bug appears and staying green when the code is reshaped
without changing behaviour.

## Before writing the test

- **Name the break.** Say which wrong code would make this test fail: a
  wrong branch, a missing side effect, a bad boundary, a broken contract.
  If you can't name one, the test isn't checking behaviour yet.
- **Pick the seam.** Test through the public interface that callers use:
  the function's return, the HTTP response, the rendered output, the
  written file. A test that reaches past the interface (private methods,
  querying the database instead of calling the API) breaks on refactors
  and misses real bugs.
- **Use the repo's runner, fixtures, and style.** Read two existing tests in
  the same area first and match them.

## Expected values

- Write expected values as literals, worked examples, or values from the
  spec. A value built with the code under test or its helpers can never
  disagree with it. Table-driven tests with literal `want` columns are the
  best shape for calculations and parsers.
- Don't test decisions instead of behaviour: `expect(MAX_RETRIES).toBe(5)`
  fails on every intentional change and catches no bug. Test the behaviour
  that depends on it: the call is retried five times and the sixth never
  happens.
- Don't assert exact log text, error wording, or markup unless that text is
  the contract (a public error code, a protocol message).

## Mocks

- Mock only what is slow, external, or nondeterministic: network, clock,
  randomness, paid APIs. Keep the code under test and its in-process
  collaborators real.
- Before mocking a method, learn what it does. Mock below the side effect
  your test depends on, not above it.
- A mocked response has the full shape of the real one, not just the fields
  the test reads; missing fields hide integration bugs.
- Never assert on the mock itself (`sidebar-mock` is rendered). Assert what
  the real component does.
- When mock setup is longer than the test, switch to an integration test
  with real components.
- Methods only tests call (`reset()`, `destroy()`) live in test utilities,
  not on production classes.

## The loop

- Work in vertical slices: one test, the code that passes it, then the
  next. Writing all tests up front locks in imagined behaviour.
- For a bug, the test fails first for the bug's reason, then passes after
  the fix. Check it by reverting the fix once if you're unsure.
- Before finishing, mutate the code in your head: a wrong constant, a
  skipped branch, an empty return, a missing check for empty or
  unauthorized input. At least one test should fail for each. A mutation
  nothing catches is an unprotected behaviour.

## How much to test

| Change | Worth testing |
|---|---|
| Calculation, parsing, transformation | Known examples, boundaries, invalid input |
| API or persistence | Real request/response or round trip, failure paths |
| Retry, background job, cancellation | Duplicate runs, interruption, cleanup, ordering |
| UI behaviour | The user action and the resulting state, keyboard path |
| Trivial wiring, constants, getters, framework behaviour | Nothing new; the first consumer-visible result covers it |

Sources: obra/superpowers `writing-good-tests.md` (MIT); mattpocock/skills
`tdd` (MIT); our backup `software-engineering`. Rewritten.
