# UI review

For reviewing or critiquing an interface. A review is read-only unless the
user also asked for fixes.

## Know what your evidence covers

A screenshot shows composition. Source code shows implementation. Only a
running app shows behaviour. Say which you had, and don't claim findings
your evidence can't support.

## Review in order of consequence

1. **Task:** can the user understand and finish the main task? Look for
   unclear actions, missing information, dead ends, and misleading results.
2. **Recovery:** invalid input, failures, empty results, interruption.
3. **Access:** keyboard path, focus, names, contrast, zoom and reflow.
4. **Hierarchy:** does attention go where the task needs it? Grouping,
   type, spacing, density, consistency with the rest of the product.
5. **Polish:** motion, decoration, and detail, judged by whether they help.

For a list, table, or settings screen, pick a concrete question a user
would bring ("which task is due next?") and trace how the eye finds the
answer.

## Write findings

Each finding has the location or state, the evidence, the consequence for
the user, and a concrete fix. Rank by severity and confidence. Separate:

- defects (something is broken or blocks a user),
- usability problems (something works but costs effort or causes errors),
- taste (a preference, labelled as one).

Keep what works and say so briefly. No minimum finding count, and no full
redesign recommended for a local problem. For web code, the rules in
[web-checklist.md](web-checklist.md) give terse `file:line` findings.

Sources: our backup `product-ui-ux`; pbakaus/impeccable `critique.md`
(Apache 2.0). Rewritten.
