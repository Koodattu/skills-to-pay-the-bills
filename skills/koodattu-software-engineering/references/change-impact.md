# Change impact

For changes to anything other code depends on: an API, event, stored
record, serializer, shared helper or default, cache, config flag, or
anything retried. A local edit with one caller doesn't need this.

## Name the changed meaning

Describe what changes in meaning, not just which symbol changed: omitted
versus `null`, UTC versus local time, per-user versus global cache,
synchronous versus deferred, a new default. Then find who relied on the old
meaning.

Search for direct callers first, then follow the boundary where names stop
matching:

| Boundary | What a symbol search misses |
|---|---|
| Serialized API, event, stored record | Field names in strings, optionality, enum values, `null` handling, generated clients, readers in other languages |
| Shared helper or default | Callers that omit the argument, coercion, units, ordering, locale and time zone |
| Cache or background work | Key scope, tenant separation, invalidation, stale reads, retries |
| UI or resource lifecycle | Subscription order, cancellation, callbacks after unmount or disposal |
| Feature flag or config | Both flag states, every reader, old and new versions running at once during rollout |

When the safety argument depends on library behaviour, read the pinned
version (lockfile, vendored code, local patches), not the latest docs.

## Keep public contracts compatible

- Every observable behaviour of a public interface has someone depending
  on it, documented or not. Treat response shape, ordering, error codes,
  and timing as part of the contract.
- Add rather than change: new fields are optional, new enum values are
  handled by old readers, removed fields go through a deprecation period.
- Prefer one version of an interface. Running two versions side by side
  doubles every later change.
- Changing a public API, data model, or migration needs the user's go-ahead
  unless the task asked for it.

## Schema changes

Old and new code run against the same database during a deploy, so change
schemas in expand/contract steps, each deployable on its own: add the new
column or table as nullable, write both shapes, backfill in batches, switch
reads, stop writing the old shape, and drop it in a later deploy. Every
migration has a down path you have run. Build large indexes without
blocking writes (for Postgres, `CREATE INDEX CONCURRENTLY`).

## Retries and duplicates

- Queues and webhooks deliver at least once. A consumer crash between the
  side effect and the acknowledgement means a redelivery, so processing has
  to be idempotent.
- An idempotency key is claimed in one atomic operation guarded by a unique
  constraint. A `SELECT` then `INSERT` is a race. The key comes from the
  client's intent, never a value regenerated per attempt (a new UUID, a
  timestamp).
- A reused key with a different request body fails loudly instead of
  replaying the first response.
- Decide what an in-flight duplicate gets (409, wait, or 202 with a status
  URL) instead of leaving it to chance.
- Working twice on the happy path doesn't prove idempotency. Test a
  duplicate, a crash mid-write, and a retry after timeout.

## Test the assumption that matters

Pick the assumption whose failure would break the change and exercise it
through a real consumer. Example: a serializer that drops "empty" fields may
drop valid `0` and `false`; test the response through a reader that
distinguishes them from absence, not by checking the serializer returns an
object.

Report the level of evidence you have: traced in source, executed at the
boundary, or observed in the running app. A consumer you couldn't check is
a named limit, not an assumption that it's fine.

Sources: our backup `software-engineering` (adapted from cursor/plugins
pstack `blast-radius`); addyosmani/agent-skills `api-and-interface-design`
(MIT). Rewritten.
