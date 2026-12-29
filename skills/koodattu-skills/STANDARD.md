# Skill standard

The format, invocation, layout, and testing rules every skill we install
follows. How to write the text itself is in [`WRITING.md`](WRITING.md).

Install location: `~/.claude/skills/<name>/`. Target harnesses: Claude Code
and Codex.

## Format

| Item | Rule |
|---|---|
| Folder | Named exactly like `name`. `SKILL.md` and `agents/openai.yaml` required; optional `references/`, `scripts/`, `assets/`. |
| `name` | 1 to 64 characters: `a-z`, `0-9`, `-`. No leading, trailing, or double hyphen. No `claude` or `anthropic`. Our own skills are `koodattu-<name>`; third-party skills keep a source prefix (`mp-` for Matt Pocock). |
| `description` | 1 to 1024 characters, third person, no angle brackets. |
| Version | Under `metadata:` as a quoted string (`version: "1.0.0"`), never top-level. |
| Other keys | `license`, `compatibility`, `metadata`, `allowed-tools`, `disable-model-invocation`, `argument-hint`. Any other key needs a reason the skill can name. |
| Body | Under 500 lines and about 5,000 tokens. Key rules go near the top: after compaction Claude Code keeps only the first 5,000 tokens of a skill (Claude Code docs, checked 2026-11-29). |
| Reference files | Linked directly from `SKILL.md` with relative, forward-slash paths, each link saying when to read the file. A reference never links on to another reference. Files over 100 lines open with a table of contents. Names say what's inside (`testing.md`, not `notes2.md`). |
| Extra files | Only what the agent needs to do the job: no README, changelog, or install guide. A third-party skill keeps its license file. |

## Invocation

Default to manual. Pick auto only when the agent must reach the skill on its
own; [`SKILL-MECHANICS.md`](SKILL-MECHANICS.md) has the trade-off.

**Manual** takes both settings, so the skill is manual in Claude Code and
Codex:

```yaml
# SKILL.md frontmatter
disable-model-invocation: true
```

```yaml
# agents/openai.yaml
interface:
  display_name: "Human-readable name"
  short_description: "One short line"
policy:
  allow_implicit_invocation: false
```

The description is human-facing: one line saying what the skill does, with no
trigger list.

**Auto** omits `disable-model-invocation` and the `policy` block, and keeps
`agents/openai.yaml` with `interface` only. The description is model-facing:
what the skill does, then "Use when" with one trigger per branch, trigger words
first. Claude tends to undertrigger, so name the concrete situations, including
ones where the user won't say the skill's own word.

A manual skill can't be called by another skill. When a skill needs a manual
skill's text, copy that text in and name its source.

## Area hub layout

The layout for a broad auto skill that covers one area (software engineering,
UI/UX, data visualization):

```
koodattu-<area>/
  SKILL.md              scope, gotchas, core rules, routing table
  references/<topic>.md one file per topic
  agents/openai.yaml
```

`SKILL.md` body, in this order:

1. **Scope**: one short paragraph on what the area covers, and which
   neighbouring skill owns the overlap.
2. **Gotchas**: the mistakes the model actually makes in this area.
3. **Core rules**: what every task in the area needs.
4. **Routing table**: `| Situation | Read |`, one row per reference file.

Inline what every task needs; put in a reference what only some tasks reach.
Each reference file covers its topic on its own, without sending the agent to
another reference.

## Content

These add to `WRITING.md`:

- **Gotchas** are the highest-signal content: observed mistakes, kept in
  `SKILL.md`, never pushed to a reference.
- Match strictness to fragility: goal and constraints where many approaches
  work, exact steps or a script where one wrong move breaks things.
- Give one default plus an escape hatch, not a menu of options.
- Use one term per concept across the whole skill.
- Give the reason behind a rule; a reason steers better than stacked MUSTs.
- Keep dated text out of the body: describe the current way only.
- Scripts handle their own errors, justify every constant, list their
  dependencies, and the skill says whether to run or read each one.

## Testing

1. **Baseline**: pick 3 realistic tasks the skill is for. Run each in a fresh
   context without the skill (a subagent, or ask the user to run it) and note
   where the output falls short.
2. **Fix**: write the skill to close those gaps and nothing else.
3. **Compare**: rerun the 3 tasks with the skill. Each gap must close; cut any
   content that didn't change an output.
4. **Trigger test** (auto skills only): about 10 prompts that should fire the
   skill and 5 near misses that shouldn't. In Claude Code,
   `anthropic-skills:skill-creator` automates this.

Done when: every baseline gap is closed or named as a known limit, and an auto
skill fires on its should-fire prompts and stays quiet on the near misses.
