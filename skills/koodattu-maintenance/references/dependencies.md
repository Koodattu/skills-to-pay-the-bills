# Dependencies and retiring code

For upgrading, replacing, or removing a package, framework, or runtime, and
for retiring an old code path in favour of a new one.

## Upgrades

- Upgrade one dependency (or one tightly coupled group, such as a framework
  and its plugins) per change, so a failure has one cause.
- Read the changelog or migration guide for every major version you cross,
  not just the target. Search the code for each removed or renamed API it
  lists.
- Use the package manager and version the lockfile belongs to. Commit the
  lockfile with the manifest; a hand-edited lockfile is wrong.
- Don't run forced fixes (`npm audit fix --force`, blanket
  `--legacy-peer-deps`); they cross major versions or hide conflicts.
- After upgrading: clean install, build, type check, tests, and start the
  app. Deprecation warnings that appear are part of the job.
- Codemods published by the library are the default for mechanical API
  changes; review their diff like any other.

## Removing a dependency

Find every import, config entry, script, and type reference first. Remove
the code that uses it, then the package, then confirm a clean install and
build. Check that a transitive dependency doesn't still pull it in when the
goal is a smaller bundle.

## Retiring an old code path

- Build and prove the replacement before removing anything. Callers move
  in small steps (strangler pattern): route one caller or one case at a
  time to the new path.
- Whoever retires the old path migrates its callers. Marking it deprecated
  and leaving callers to it doesn't finish the job.
- Remove the old path in its own change once nothing references it,
  including config, docs, tests, and feature flags.
- Every observable behaviour of the old path has someone relying on it.
  List the differences between old and new behaviour and decide each one
  explicitly.

Sources: addyosmani/agent-skills `deprecation-and-migration` and
`security-and-hardening` (MIT). Rewritten.
