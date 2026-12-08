# Flows and states

For user flows, forms, validation, and the states a feature can enter.
Words in these states follow `koodattu-ui-copy`.

## The flow

- Know the starting point, the goal, what the user knows, and the
  decision they make. Keep the information for a decision next to it.
- One primary action per view. Secondary actions are visibly secondary.
- Group by what the user means, not by how the backend is split.
- Prefer showing options over making users remember them. Disclose
  advanced settings progressively, without hiding what most users need.
- Visible labels for unfamiliar or consequential actions; a tooltip
  doesn't make an unlabeled icon understandable.
- A chip or tag is clickable only if it does something, and then it looks
  and behaves like a control.
- Support Back, refresh, and interruption where the flow is long. Don't
  add a multi-step wizard unless the steps really depend on each other.

## States to build

Build only the states the feature can enter, but build all of those:

| State | What it needs |
|---|---|
| Loading | A skeleton shaped like the content for page loads; a pending state on the button for actions. Never imply success early. |
| Empty | Distinguish "nothing yet", "no results for this filter", "can't load", and "no access". Each says what belongs here and how to start or recover. |
| Error | What happened and what to do, next to where it happened. Keep the user's input. |
| Success | The outcome with names or counts, when it isn't already visible. |
| Disabled | Why it's disabled, when that isn't obvious. |
| Long or extreme content | Very long names, 1,000 rows, huge numbers, emoji, right-to-left text, 30% longer translations. |
| Slow or offline network | Timeouts and retries that leave the UI usable. |

## Forms

- Every field has a visible, associated label. Placeholders show an
  example format.
- Pick input type by meaning: a postal code or account number is text
  (leading zeros), not `number`. `inputmode` only picks the keyboard.
- Use correct `autocomplete` tokens for personal data; never block paste.
- Validate on blur or submit, not on every keystroke. On a failed submit,
  show errors inline and move focus to the first one.
- The submit button stays enabled until the request starts, then shows a
  pending state and blocks double submits. Restore it after failure.
- Client-side validation is for the user; the server still validates.
- Enter-to-submit and input transforms respect IME composition
  (`isComposing`).

## Destructive actions

Match the safeguard to the consequence: undo for cheap reversible actions,
a confirmation naming what will be lost for permanent ones, typed
confirmation for catastrophic ones. Never delete immediately without one of
these.

## Unsaved work and URL state

- State a user expects to share, bookmark, or get back to (search, filters,
  tab, page) lives in the URL. Transient UI state doesn't.
- Warn before leaving with meaningful unsaved changes, using the project's
  router guard; don't add a blanket unload warning.

Sources: our backup `product-ui-ux`; pbakaus/impeccable `harden.md`
(Apache 2.0); vercel-labs/web-interface-guidelines (MIT). Rewritten.
