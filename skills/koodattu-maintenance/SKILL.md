---
name: koodattu-maintenance
description: Behaviour-preserving work on existing code, such as simplifying, removing dead code, cleaning up AI-written code, refactoring toward deeper modules, and upgrading, replacing, or removing dependencies. Use when asked to clean up, simplify, refactor, tidy, deslop, reduce duplication, delete unused code, improve or restructure a codebase, upgrade a package or framework version, or migrate off a deprecated API.
metadata:
  version: "1.0.0"
---

# Maintenance

Covers changes that keep behaviour the same and make the code easier to
change next time. New behaviour belongs to `koodattu-software-engineering`;
designing a new structure before coding is `/koodattu-architecture`. The
small cleanups inside code you're already changing for a feature follow the
global instructions and don't need this skill.

## Gotchas

- **Tests edited to pass.** If an existing test needs changing after a
  refactor, behaviour changed. The only exception is replacing tests of a
  removed internal module with tests at the new interface.
- **Grep says unused.** A symbol can be reached by string keys, reflection,
  dependency injection, config files, templates, route tables, public
  package exports, CLI entry points, or another repository. Check those
  before deleting, and check `git log` for why the code was added.
- **Cleanup that removes error handling.** A `try/catch` or null check that
  looks noisy may guard a real failure. Remove one only after showing the
  failure can't happen.
- **Refactor plus feature.** Mixing a behaviour change into a refactor makes
  both unreviewable and unrevertable. Do them as separate changes.
- **Abstraction for one caller.** Extracting a base class, factory, or
  config option with a single use adds indirection, not simplicity.
- **Inlining a good name.** Removing a small helper whose name explains a
  concept makes the call site harder to read.
- **Big hand edits.** Renames and API moves across many files go through
  the language server, a codemod, or an AST tool, not file-by-file edits.

## Steps

1. **Baseline.** Run the tests for the area and record the result. If the
   code you'll touch has no tests, add characterization tests through its
   public interface first, asserting what it does today.

   Done when: the area has passing tests that would catch a behaviour
   change.

2. **Pick targets.** When the user named the code, start there. Otherwise
   look where change is frequent (`git log --stat` over recent months) and
   rank by how much easier the next change becomes.

   Done when: each target has a reason in terms of future changes, not
   taste.

3. **Change one thing at a time** and run the tests after each. Revert a
   step that makes the code harder to read.

   Done when: every step passed the tests unmodified.

4. **Check the diff** holds only behaviour-preserving changes, and report
   what changed, what you left alone and why, and larger improvements
   worth doing later.

   Done when: the report names every removal and its evidence of being
   unused.

## Routing

| Situation | Read |
|---|---|
| Simplifying code, removing duplication or dead code, cleaning AI-written code | [references/simplify.md](references/simplify.md) |
| Merging shallow modules, moving a seam, restructuring for testability | [references/deepen.md](references/deepen.md) |
| Upgrading, replacing, or removing a dependency; retiring an old code path | [references/dependencies.md](references/dependencies.md) |
