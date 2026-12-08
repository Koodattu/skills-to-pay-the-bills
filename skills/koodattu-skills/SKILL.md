---
name: koodattu-skills
description: Write, merge, or audit skills and agent instruction files (CLAUDE.md, AGENTS.md).
argument-hint: "[write <what it should do> | merge <topic> <sources> | audit <path>]"
disable-model-invocation: true
---

Three modes share one yardstick:

- [`STANDARD.md`](STANDARD.md): format, invocation, the area hub layout, and
  testing. Read it whenever the document is a skill.
- [`WRITING.md`](WRITING.md): how to write any instruction text. Read it in
  every mode. Its terms (context pointer, the two loads, completion criterion,
  leading word, negation, cache, no-op, duplication, sediment, sprawl) are the
  vocabulary below.
- [`SKILL-MECHANICS.md`](SKILL-MECHANICS.md): the model-invoked versus
  user-invoked trade-off. Read it when choosing a skill's invocation.

Pick the mode from the request: **audit** when asked to audit, review, or check
an instruction file; **merge** when building one skill from several existing
skills or sources; **write** for everything else, including edits to an
existing skill or CLAUDE.md.

## Write mode

1. **Shape.** Before drafting, settle:
   - the job and its branches (the distinct cases the document handles);
   - for a skill: name, invocation (manual unless the agent must reach it on
     its own), and layout per `STANDARD.md`, using the area hub layout for a
     broad auto skill;
   - what goes in `SKILL.md` and what goes in reference files;
   - overlap: search `~/.claude/skills` for a skill that already does this job.

   Done when: name, invocation, branches, and file layout are decided, and no
   installed skill covers the job (or the user chose to replace it).

2. **Baseline.** For a new skill or a change in behaviour, run the baseline
   from `STANDARD.md` Testing and list the gaps. Skip for wording-only edits
   and CLAUDE.md lines.

   Done when: each of the 3 tasks has run without the skill and its gaps are
   written down.

3. **Draft.** Write only what closes the gaps. Steps each end in a checkable,
   demanding completion criterion; flat reference where steps don't fit. State
   target behaviour positively, anchor repeated ideas in leading words, and
   leave lookups the agent can do itself to the environment. Put gotchas in
   `SKILL.md`. For a CLAUDE.md edit, add one line per rule in the section it
   belongs to.

   Done when: every line closes a gap or changes behaviour against the default,
   and every limit in `STANDARD.md` Format holds.

4. **Self-audit.** Run audit mode's content and format checks on the draft and
   fix every finding before showing it.

   Done when: the checks come back clean or each remaining finding is a
   deliberate choice you can name.

5. **Verify.** Run `STANDARD.md` Testing steps 3 and 4. Confirm the
   frontmatter parses and the skill registers: an auto skill appears in the
   available-skills list, a manual one answers to its `/name`.

   Done when: Testing's completion criterion holds and registration is
   confirmed, or reported as pending a restart.

## Merge mode

Builds one skill from several sources covering the same job: installed skills,
backed-up skills, or public repositories.

1. **Collect.** Pick at most 5 sources: our existing version, Anthropic's
   (`anthropics/skills`), and the strongest maintained repositories. Record
   each source's URL or path, commit or date, and license.

   Done when: every source is read end to end and its license is known.

2. **Extract.** Break each source into separate rules and list them in one
   table: rule, which sources have it, and whether it is a gotcha, a core
   rule, or topic reference.

   Done when: every rule from every source is in the table once, with
   duplicates merged into one row.

3. **Filter.** Keep a rule only if it changes behaviour against the model's
   default (the no-op test in `WRITING.md`) and fits the skill's scope. Where
   sources conflict, keep the one with a stated reason or ask the user. Note
   what each dropped rule was dropped for.

   Done when: every row is marked keep or drop, with a reason for each drop.

4. **Build.** Run write mode on the kept rules, using its baseline as the
   test. Rewrite in our own words. Copy text verbatim only from MIT or Apache
   sources, and then ship their license file and name the source at the top
   of the copied file. Ideas from a source with no license get rewritten.

   Done when: write mode's Verify step passes and every copied passage has its
   license and source line.

## Audit mode

Audit mode is read-only: report findings and proposed rewrites, and edit only
what the user picks.

1. **Inventory.** For a CLAUDE.md audit, list every instruction source with
   path, lines, characters, and tokens (characters / 4): `~/.claude/CLAUDE.md`;
   in the project `CLAUDE.md`, `.claude/CLAUDE.md`, `CLAUDE.local.md`,
   `.claude/rules/**/*.md`, and subfolder `CLAUDE.md` files; every `@path`
   import, resolved (a missing target is a **broken import**). Note look-alikes
   Claude Code doesn't read on its own: `AGENTS.md` unless imported,
   `~/.codex/AGENTS.md`, `.cursorrules`, `.github/copilot-instructions.md`. The
   app's account-level Instructions live on Anthropic's servers and can only be
   checked by the user. For a skill audit, list every file in the skill folder
   with its lines, and the description's character count.

   Done when: every source is listed with its numbers or confirmed absent.

2. **Load check.** This session's context is the ground truth: a loaded
   CLAUDE.md appears as "Contents of <path>", an auto skill appears in the
   available-skills list, a manual one doesn't. Mark each source **loaded**,
   **not loaded**, or **lazy** (subfolder CLAUDE.md files, skill bodies).

   Done when: every source has a mark, with a reason for each **not loaded**.

3. **Format checks** (skills only), against `STANDARD.md`:
   - **Name:** folder and `name` differ, or `name` breaks the character rules
     or the prefix convention.
   - **Invocation mismatch:** manual in one harness and auto in the other
     (`disable-model-invocation` without `policy.allow_implicit_invocation:
     false`, or the reverse), or `agents/openai.yaml` missing.
   - **Description:** over 1024 characters, not third person, a trigger list on
     a manual skill, or no "Use when" triggers on an auto skill.
   - **Limits:** body over 500 lines, reference links chained or not saying
     when to read the file, a long reference without a table of contents,
     backslash paths, top-level `version`, or a key outside the allowed set.

   Done when: every check has been applied to every file in the skill.

4. **Content checks.** Read every target file end to end and check each line.
   Quote it with its `path:line`.
   - **Conflict:** two rules that can't both be followed, within a file, across
     files, or against Claude Code's own behaviour.
   - **Wrong product:** names a file, tool, or command Claude Code doesn't have
     or doesn't read.
   - **Stale:** names a path, script, or command that no longer exists. Verify
     each with Glob or Bash.
   - **Unenforceable:** a hard rule a setting or hook enforces better than
     prose. Give the exact `settings.json` snippet.
   - **Vague:** a rule or completion criterion with no observable test. Propose
     the concrete one.
   - **Weak pointer:** a description or pointer line whose wording won't fire
     when it should, or fires when it shouldn't.
   - **WRITING.md failure modes:** no-op, duplication, cache, negation,
     scattering, sediment, sprawl.
   - **Scope:** project-only detail in a global file, or global rules copied
     into a project file.
   - **Secrets:** tokens, keys, passwords, private URLs. Report the location,
     never the value.

   Done when: every target file is read end to end and every check has been
   applied to it, findings or not.

5. **Report.** Lead with one or two lines: sources, what loads, total tokens,
   findings by severity. Then a load table (path, scope, lines, tokens,
   status); findings most severe first, each with severity, check, `path:line`,
   quoted text, why it matters, and a proposed rewrite; and what you couldn't
   verify and why. Severity: **high** for conflicts, broken imports, invocation
   mismatches, a file expected to load that doesn't, and secrets; **medium**
   for wrong product, stale, unenforceable, weak pointers, and the other
   format checks; **low** for the rest.

   Done when: the user has picked which findings to apply. Apply only those,
   show the diff, and say that edits take effect in the next session or after
   an app restart.
