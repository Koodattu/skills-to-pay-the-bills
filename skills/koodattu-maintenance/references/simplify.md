# Simplify

For making working code easier to read and change without changing what it
does: inputs, outputs, side effects, errors, and edge cases stay identical.
The test is whether someone new to the code would understand it faster.

## Signals

| Signal | Change |
|---|---|
| Nesting three or more levels deep | Guard clauses and early returns |
| A function doing several jobs | Split along the jobs, named for what each does |
| Nested ternaries | `if`/`else`, `switch`, or a lookup table |
| Boolean arguments (`save(true, false)`) | Separate functions or a named options object |
| The same condition checked in several places | One named predicate |
| The same block copied three or more times | One shared function; two copies can stay |
| Wrappers that only forward | Call the underlying function |
| A strategy, factory, or interface with one implementation | The direct code |
| Generic names (`data`, `temp`, `result`) or misleading ones (`get` that writes) | Names that say what the value is or the function does |
| Dead branches, unused variables and imports, commented-out code | Delete, after the checks in `SKILL.md` |

Keep comments that explain why; delete ones that restate the code.

## AI-written code

Code written by agents carries recognizable excess. Remove it when the
surrounding code doesn't do the same:

- Comments narrating each line or the change history ("Updated to use the
  new API").
- `try/catch` blocks that log and continue, or rethrow unchanged.
- Null and type checks on values the types or callers already guarantee.
- Casts to `any`, `as unknown as`, or `# type: ignore` covering a real type
  error. Fix the type instead.
- Unused parameters, options, and exports added "for flexibility".
- Helpers that duplicate an existing utility in the repo.
- Style that differs from the file around it: naming, import order, error
  handling pattern.

## Limits

- Match the project's conventions, not a general style guide. A
  simplification that makes a file inconsistent with its neighbours is
  churn.
- Fewer lines is not the goal. A one-line expression that needs a pause to
  read is worse than five plain lines.
- Leave performance-critical code alone unless the simpler version measures
  the same.
- Don't simplify code that's about to be rewritten.

Sources: addyosmani/agent-skills `code-simplification` (MIT). Rewritten.
