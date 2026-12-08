---
name: koodattu-ui-copy
description: Writes and translates UI copy. Use before adding or changing any user-visible text (labels, buttons, errors, empty states, toasts, dialogs, onboarding, tooltips, accessibility labels), before editing locale files, and when reviewing UI strings.
metadata:
  version: "1.1.0"
---

Covers every string a user sees in a product UI and its translations.
Layout and states are `koodattu-product-ui-ux`; long-form writing is out of
scope.

Every string costs the user attention. The job is the fewest strings that let
the user succeed, written in the user's words, shipped in every locale the
project maintains.

## 1. Map the project's language

- Find where strings live (locale files, i18n framework, key naming) and every
  locale the project maintains. In an unlocalized project, skip the locale parts
  of steps 4 and 5.
- In each locale, read the strings of the same feature, or of the closest
  existing screen if the feature is new, and note its register (formal or
  informal "you"), its capitalization style, the verb form its buttons use, and
  the established term for each concept your strings will mention. These notes
  are your glossary.

Done when: you can name every locale, its register, and the existing term for
every concept your strings use.

## 2. Cut before you write

For each string you plan to add, ask: does the user fail without it?

- If not, leave it out.
- If the need is real, first try a clearer label, a sensible default, a visible
  state, or better layout. Add copy only when those can't do the job.
- Leave out: restating what the UI already shows, explaining how a feature
  works, "Note:" and "Tip:" asides, instructions for standard controls, and
  success messages for results the user can already see.

Done when: every remaining string has a one-phrase job, such as "says the save
failed and how to retry".

## 3. Write the source string

Write about the user's goal in the user's terms. Implementation details stay
out: APIs, servers, caches, sync, tokens, IDs, status codes, exceptions, and
field names, unless the user must act on one, and then name the action. Never
show a raw error message or code; map each error to a localized message, with a
generic fallback for unknown ones.

| Element | Pattern | Example |
|---|---|---|
| Button | verb + object, naming the outcome | "Create invoice", not "Submit" or "OK" |
| Field error | field + requirement | "Password needs at least 8 characters" |
| Error | what happened + what to do; a cause only if it changes the action | "Couldn't save changes. Check your connection and try again." |
| Destructive confirmation | the action and its consequence; buttons repeat the verb | "Delete 3 files? This can't be undone." · Delete files · Cancel |
| Empty state | what belongs here + how to start | "No invoices yet" · Create invoice |
| Success | the outcome, with a name or count | "Invite sent to 4 people" |

- Use "Delete" only for permanent removal and "Remove" for reversible removal.
- Use one term per concept everywhere, taken from the step 1 glossary. An
  action keeps its name through the flow: a "Publish" button leads to a
  "Published" message, not "Your post is live".
- Put the key words first, and match the existing capitalization and
  punctuation.
- Use no em dashes in UI text, and no en dashes or spaced hyphens standing in
  for them; use a period, comma, or colon. Use no bullet lists either: write one
  sentence, or use the UI's own structure (separate labels, steps, or fields).

Done when: every string fits its pattern and contains no implementation detail,
em dash, or bullet list.

## 4. Translate every locale in the same change

For each locale from step 1:

- Translate the meaning for where the string appears (button, title, error,
  empty state), as a native speaker would write that UI, not word for word.
- Use the locale's register, button verb form, and glossary terms from step 1.
  For a concept with no existing term, use the term the platform's own UI uses
  in that language, and use it consistently.
- Format dates, times, numbers, and currency with the locale formatter
  (`Intl` or the i18n library), never by building the string by hand.
- Keep keys, placeholders, and markup exactly. Use the framework's plural rules
  for each locale, because some languages have more than two plural forms.
  Write whole messages with placeholders instead of joining fragments, so each
  language can order the words itself.
- Translations often run 30% longer than English, so check that fixed-width
  elements still fit. For right-to-left locales, use start/end layout instead of
  left/right, and mirror only directional icons.

Done when: every new or changed key exists in every locale with a real
translation, not copied source text or a placeholder.

## 5. Check before finishing

- List every string you added or changed, with its key and its one-phrase job.
  Delete any that fail the step 2 test.
- Compare keys across all locale files. Use the project's i18n check if it has
  one; otherwise compare the key sets directly.
- Search the files you touched for hardcoded user-visible text, including
  accessibility labels, titles, placeholders, and alt text.
- Search your new strings in every locale for em dashes, en dashes, spaced
  hyphens, and bullet characters, and rewrite any you find.
- Static checks miss dynamic keys such as `t(variable)`, so confirm that every
  possible value exists.
- In your report, flag translations you are unsure of, especially legal,
  billing, safety, or tone-sensitive ones, and name the locales a native
  speaker should review.

Done when: keys match across locales, the touched files have no hardcoded
strings, and the string list is in your report.
