# Design while implementing

For the design decisions inside a change: where new code lives, what a
module exposes, how state is modelled. For designing a system or comparing
whole designs before coding, the user runs `/koodattu-architecture`.

## Modules

- Aim for deep modules: a lot of behaviour behind a small interface. The
  interface is everything a caller must know (types, invariants, ordering,
  error modes, config), not just the signature.
- **Deletion test.** Imagine deleting the module. If the complexity
  disappears, it was a pass-through and shouldn't exist. If the complexity
  reappears in every caller, it earns its place.
- **One implementation is a hypothetical seam.** Add an interface, adapter,
  or plugin point when a second implementation actually exists (a fake in
  tests counts), not for a future one.
- Accept dependencies instead of constructing them inside, and return
  results instead of mutating arguments, where the codebase allows. Both
  make the module testable through its interface.
- Follow existing repo patterns unless the pattern is the defect you're
  fixing.

## State

- Use the project's domain terms for names.
- When several booleans or parallel fields must stay in sync, model the
  legal states directly (an enum or discriminated union) so illegal
  combinations can't be represented.
- Types constrain shape, not values: a `number` doesn't establish units,
  sign, or range. Validate those at the boundary.

## Concurrency and failure

- Before adding a lock or global queue, check whether each worker can own
  its own state or output.
- Where shared state needs coordination, use the store's transaction,
  atomic operation, or unique constraint rather than an application-level
  check-then-write.
- Decide what happens on duplicate requests, crashes mid-write,
  cancellation, and retries when those can happen. Make resource ownership
  and cleanup explicit.

Sources: mattpocock/skills `codebase-design` (MIT); our backup
`software-engineering`. Rewritten.
