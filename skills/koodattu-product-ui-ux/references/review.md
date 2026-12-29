# UI review

For reviewing or critiquing an interface. A review is read-only unless the
user also asked for fixes.

## Know what your evidence covers

A screenshot shows composition. Source code shows implementation. Only a
running app shows behaviour, and only a person shows what people understand or
enjoy. Say which you had, and don't claim findings your evidence can't
support. In a running app, do the main task and one correction with realistic
data, signed in, before judging anything.

## Review in order of consequence

1. **Choice:** is this the right thing to put first? Ask what the user came
   for, and whether the visible part of the screen answers it.
2. **Task:** can the user understand and finish the main task? Look for
   unclear actions, missing information, dead ends, and misleading results.
   Before each action, say what you expect to change, then compare.
3. **Recovery:** invalid input, failures, empty results, interruption.
4. **Access:** keyboard path, focus, names, contrast, zoom and reflow.
5. **Hierarchy:** does attention go where the task needs it? Grouping,
   type, spacing, density, consistency with the rest of the product.
6. **Polish:** motion, decoration, and detail, judged by whether they help.

## Write findings

Each finding has the location or state, the evidence, the consequence for
the user, and a concrete fix with what it could make worse. Rank by how often
the job happens times what the problem costs. Separate:

- defects (something is broken or blocks a user),
- usability problems (something works but costs effort or causes errors),
- taste (a preference, labelled as one).

"Delete sits beside Save and looks the same, so it's easy to hit" is a
finding; "violates Fitts's law" is not.

Give counts and evidence instead of scores: model reviewers rate ease of use
too kindly. Keep what works and say so briefly. No minimum finding count, and
no full redesign recommended for a local problem. For web code, give terse
`file:line` findings.

## Stop

After a fix, repeat the same task and one neighbouring task. Stop when only
taste is left, because further rounds mostly add things. A serious problem
that remains is reported as open.

Sources: our backup `product-ui-ux`; pbakaus/impeccable `critique.md`
(Apache 2.0); "MLLM as a UI Judge" (arXiv 2510.08783); Duan et al.
(arXiv 2403.13139). Rewritten.
