# Flows and states

For user flows, forms, validation, and the states a feature can enter.
Words in these states follow `koodattu-ui-copy`.

Contents: [The flow](#the-flow) · [Feedback](#feedback) ·
[States to build](#states-to-build) · [Forms](#forms) · [Long tasks](#long-tasks) ·
[Destructive and bulk actions](#destructive-and-bulk-actions) ·
[Unsaved work and URL state](#unsaved-work-and-url-state) · [Trust](#trust)

## The flow

- One primary action per view. Secondary actions are visibly secondary.
- Prefer showing options over making users remember them. Disclose
  advanced settings progressively, without hiding what most users need.
- Visible labels for unfamiliar or consequential actions. A tooltip holds
  only what users can safely miss.
- A chip or tag is clickable only if it does something, and then it looks
  and behaves like a control.
- Regulars get a faster path (repeat, recent, favourite) that newcomers can
  ignore.
- Support Back, refresh, and interruption where the flow is long. Don't
  add a multi-step wizard unless the steps really depend on each other.

## Feedback

- The thing that changed is seen to change, near where the user acted.
- Under about 0.1 s, show only the result. Over 1 s, show work in progress.
  Over 10 s, show progress and a way to leave or cancel. Show a percentage
  only when it is measured.
- Update first and sync after only when failure is rare and reversible; on
  failure, restore the old state and say so.
- Keep "sent" apart from "confirmed", and "saved here" from "synced", when
  the difference changes what the user should do.
- After a timeout the outcome is unknown. Help the user check it before a
  retry creates a duplicate.
- New content waits for the user instead of pushing the rows they are
  reading: "3 new" and a tap.
- Interrupt only for what needs attention now. Disappearing messages pause
  while hovered, focused, or in a hidden tab, and never hold the only copy of
  something the user needs.

## States to build

Build only the states the feature can enter, but build all of those:

| State | What it needs |
|---|---|
| Loading | A skeleton shaped like the content for page loads; a pending state on the button for actions. Keep existing content visible during a refresh. Never imply success early. |
| Empty | Distinguish "nothing yet", "all done", "no results for this filter", "can't load", and "no access". Each says what belongs here and how to start or recover. |
| Error | What happened and what to do, next to where it happened. Keep the user's input and offer a retry. |
| Partial | Which parts are missing, stale, or failed. Estimated and missing values look different from measured ones. |
| Success | The outcome with names or counts, when it isn't already visible. |
| Disabled | Why it's disabled, when that isn't obvious. |
| Long or extreme content | Very long names, 1,000 rows, huge numbers, emoji, right-to-left text, 30% longer translations. |
| Slow or offline network | Timeouts and retries that leave the UI usable, and what still works offline. |

## Forms

- Ask only for what changes the outcome now. Prefill what the app knows and
  keep it editable; never ask twice in one flow.
- Every field has a visible, associated label. Placeholders show an
  example format. Field width hints at the answer's length.
- Pick input type by meaning: a postal code or account number is text
  (leading zeros), not `number`. `inputmode` only picks the keyboard.
- Use correct `autocomplete` tokens for personal data; never block paste.
- Accept harmless variations ("2,5", "2.5 dl", spaces in a phone number) and
  convert them.
- Validate on blur or submit, not while the user first types, then recheck
  as they correct a known error. On a failed submit, show errors inline and move focus to the first
  one, or to a linked summary on a long form.
- The submit button stays enabled until the request starts, then shows a
  pending state and blocks double submits. Restore it after failure.
- Client-side validation is for the user; the server still validates.
- Enter submits from a single-line field. Enter-to-submit and input
  transforms respect IME composition (`isComposing`).

## Long tasks

Say what the user needs before they start, and check eligibility first. Save
progress as a draft, let independent sections be done in any order, offer a
review where one answer can be corrected without redoing the rest, and end
with what happens next.

## Destructive and bulk actions

Match the safeguard to the consequence:

| Consequence | Safeguard |
|---|---|
| Recoverable | Do it at once and offer undo |
| Permanent | A confirmation naming the item and what is lost |
| Catastrophic | Typed confirmation |

- Routine confirmations train people to click through the serious ones.
- Keep destructive controls apart from frequent ones.
- A bulk action shows its scope: this page or every match, and how many.
- If some items fail, name them and retry only those.

## Unsaved work and URL state

- State a user expects to share, bookmark, or get back to (search, filters,
  tab, page) lives in the URL. Transient UI state doesn't.
- Warn before leaving with meaningful unsaved changes, using the project's
  router guard; don't add a blanket unload warning.

## Trust

- Declining is as easy to find as accepting, in neutral words. Leaving is as
  easy as joining. Paid extras and consent are never preselected.
- Show the full price, the renewal, and who will see something before the user
  commits.
- Ask for a permission when the feature needs it, and say why.
- Urgency, scarcity, and social proof appear only when true.

Sources: our backup `product-ui-ux`; pbakaus/impeccable `harden.md`
(Apache 2.0); vercel-labs/web-interface-guidelines (MIT); GOV.UK Design System;
WCAG 2.2. Rewritten.
