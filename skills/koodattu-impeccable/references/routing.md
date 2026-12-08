> Adapted from `reference/routing.md` in [pbakaus/impeccable](https://github.com/pbakaus/impeccable) (tag `skill-v4.13.0`, Apache-2.0, see `LICENSE`). Changed: signals gathered by hand; live, generate, the detector, and the docs link removed.

# Command guidance

## Workflow questions

Give advice without executing commands; the menu below is only for bare invocations. Consult relevant command references as needed for prerequisites and scope. If the user also requests execution, follow that request.

## No-argument routing: the context-aware menu

Read this when the user invokes `/koodattu-impeccable` with no argument. They are asking "what should I do?" Make the menu context-aware instead of static.

If Setup found no PRODUCT.md, the project has no captured context yet: lead the menu with `/koodattu-impeccable init` as the top recommendation (one line on why) and still show the rest below; don't silently jump into init. Otherwise gather the signals yourself, cheaply: whether DESIGN.md exists and whether there is UI code; the newest snapshot in `.impeccable/critique/` (its score, P0/P1 counts, and `closed` flag); and `git status --short` for changed markup and style files. Then lead with the **2-3 highest-value next commands**, each with a one-line reason pulled from the signals, followed by the full menu (the Commands table in SKILL.md, grouped by category). **Never auto-run a command; the recommendation is a suggestion the user confirms.**

Reason over the signals; there is no score to obey:

- No DESIGN.md while UI code exists → `document` (capture the visual system).
- No critique snapshot → the project has never been critiqued; for a set-up project with a real surface, offering `critique <surface>` is a strong default.
- An open snapshot with a low score or any P0 / P1 → `polish` (it reads that snapshot as its backlog and closes it when cleared).
- Changed files pointing at one surface → scope `audit` or `polish` to those files specifically, naming them.
- Platform `ios`, `android`, or `adaptive` → lead with commands that work on native source (critique, audit, adapt); the floor scan reads web markup only.
- Otherwise group by intent (build new / improve what's there), tailored to the current surface and platform.

When the changed markup and style files are few (under about 20) on a web project, skim them against [craft-floor.md](craft-floor.md)'s Refuse list and fold the hits into your picks: many contrast hits → `audit` or `polish`; a specific family → the matching command (gradient text or eyebrows → `quieter` / `typeset`, flat or gray palette → `colorize`, and so on). Skip this on large trees; never block the suggestion on it.

Keep it to 2-3 pointed picks with the exact command to type (`/koodattu-impeccable <command> <target>`). The menu stays the fallback; the recommendation is the lede.
