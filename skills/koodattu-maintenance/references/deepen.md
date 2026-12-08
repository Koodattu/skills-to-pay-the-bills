# Deepen modules

For restructuring: merging shallow modules, moving where a seam sits, or
making code testable through its interface. Terms: a **module** has an
**interface** (everything a caller must know) and an implementation; it is
**deep** when a lot of behaviour sits behind a small interface. A **seam**
is where the interface lives; an **adapter** is what plugs in there.

## Finding candidates

- Understanding one concept means jumping between many small files.
- A module's interface is nearly as complex as its body.
- Pure functions were extracted for testing, but the bugs live in how
  they're called.
- Modules reach into each other's internals.
- Code is hard to test without mocking its own collaborators.

Apply the deletion test to each: if deleting the module would concentrate
complexity in one place, it's shallow and a candidate; if the complexity
would spread to every caller, it's earning its keep.

## Testing across the new seam

Classify what the deepened module depends on; the class decides how it's
tested:

| Dependency | How to test |
|---|---|
| In-process (computation, memory) | Merge freely and test through the new interface directly |
| Local stand-in exists (SQLite or PGlite for Postgres, in-memory filesystem) | Run the stand-in in the test suite; no adapter at the interface |
| Your own remote service | Define a port at the seam; HTTP adapter in production, in-memory adapter in tests |
| Third-party service | Inject it as a port; tests use a fake adapter |

A seam with one adapter is only indirection. Add a port when there are two
(production and test count).

## Replace, don't layer

- Write tests at the new interface, then delete the old tests on the
  merged internals. Keeping both doubles the cost of every later change.
- Tests assert outcomes through the interface, never internal state. A test
  that must change when the internals change is testing past the interface.
- Keep internal seams internal. Don't widen the interface because a test
  wants to reach inside.

## Before a large restructure

When the change crosses many modules or the user hasn't chosen a direction,
present two or three candidates first, each with the files involved, the
friction it removes, and how tests improve, and let the user pick.

Sources: mattpocock/skills `codebase-design` and
`improve-codebase-architecture` (MIT). Rewritten.
