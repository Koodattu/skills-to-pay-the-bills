# Critique

> Adapted from `reference/critique.md` in [pbakaus/impeccable](https://github.com/pbakaus/impeccable) (tag `skill-v4.13.0`, Apache-2.0, see `LICENSE`). Changed: both assessments run in this session, one after the other; the detector and browser overlay are replaced by a floor scan you run yourself; snapshots are plain files.

### Contents

- Purpose
- Hard Invariants
- Setup
- Assessment A: Design Review
- Assessment B: Floor Scan + Browser Evidence
- Generate Combined Critique Report
- Deliver the Report
- Since Last Run
- Save the Snapshot
- Ask the User
- Recommended Actions
- Scoring the report

### Purpose

Resolve one stable target, run two independent assessments, synthesize a design critique, save a snapshot, and ask the user what to improve next. The chat response is the primary deliverable; the snapshot is an archive of that run.

### Hard Invariants

- Assessment A (design review) and Assessment B (floor scan and browser evidence) are both required, except on a native platform, which runs A alone.
- Run A first and write its full output before starting B. B's mechanical findings anchor judgment; A must reach its own verdict before seeing them.
- A skipped floor scan is a failed critique run.
- Viewable targets require a look at the rendered page when a browser tool is available.
- Leave the page as you found it: put back any route, scroll, theme, or panel you changed, and stop any server you started only for the critique unless the user asks to keep it.
- The question is the LAST thing in the response. Write the entire report out first, then ask; nothing follows the question. Prose emitted after a structured question is withheld until the user answers it, so a report written after the question reads as if the critique never ran.
- A run that ends with neither the targeted questions nor a literal `Questions skipped: <reason>` line is an incomplete run. The report is not the finish; the close is.

### Setup

1. **Resolve the target** to a concrete file path or URL. Prefer a source path over a dev-server URL when both identify the same surface; ports drift, paths do not.
   - "the homepage" -> `site/pages/index.astro` or `index.html`
   - "the settings modal" -> the primary component file
   - "this page" -> the current URL or source file
2. **Take the slug** of the resolved target (rule in SKILL.md). A vague or root-level target has no slug: skip saving and the trend for this run, but continue the critique.
3. **Read `.impeccable/critique/ignore.md`** if it exists. Drop matching findings silently; it is the only prior-run input the review and its scores consume.

### Assessment A: Design Review

Read relevant source files and look at the rendered page when a browser tool is available. Think like a design director. Read [critique-rubric.md](critique-rubric.md) before scoring.

Evaluate:
- **Design specificity**: Is the composition, interaction, and visual language grounded in this product, or could an unrelated product use it unchanged? Make this judgment before any floor scan.
- **Holistic design**: hierarchy, IA, emotional fit, discoverability, composition, typography, color, accessibility, states, copy, and edge cases.
- **Cognitive load**: consult the Cognitive Load Assessment in [critique-rubric.md](critique-rubric.md); report checklist failures and decision points with >4 visible options.
- **Emotional journey**: peak-end rule, emotional valleys, reassurance at high-stakes moments.
- **Nielsen heuristics**: consult the Heuristics Scoring Guide in [critique-rubric.md](critique-rubric.md); score all 10 heuristics 0-4, marking any heuristic the mode-applicability rule allows as `n/a` instead of forcing a number.
- **Persona red flags**: select personas with the Selecting Personas table in [critique-rubric.md](critique-rubric.md), plus 1-2 project-specific ones from PRODUCT.md's `## Users` when it has one, and walk each through the primary action.

Report every defect as its own finding (`F1`, `F2`, ...) with P0-P3 severity, heuristic, location, what is wrong, and the fix. Do **not** cap or bundle them: the next run checks each one. For each heuristic below 4, name the findings whose fixes earn its next point (`F3, F7 -> 3`), its P0 and P1 findings first.

Write out: design-specificity verdict, heuristic scores with their next point, cognitive load, emotional journey, 2-3 strengths, every finding, persona red flags, and provocative questions. Only then start B.

### Assessment B: Floor Scan + Browser Evidence

On a native platform (`ios` / `android` / `adaptive`), skip B: the floor's web checks read web markup. Say so in the report.

**Floor scan.** Read the target's markup and styles against the Refuse list and the Verify checks in [craft-floor.md](craft-floor.md): kickers and eyebrows, gradient text, side stripes, hard offset shadows, glyph icons, system display faces, nested cards, the hero-metric template, contrast below 4.5:1, untheme'd browser surfaces, and the rest. Record each hit with file and line. For very large trees (500+ markup files), narrow the scope or ask. An empty result is reported with what was scanned, never as "clean": the scan does not judge layout.

**Browser evidence.** For a viewable target, open it in a new tab with this session's browser tools (a localhost dev or static URL for local files). Look at it at desktop and mobile, scroll top to bottom, and read the console for errors. Where a check needs a number, measure it in the page: computed contrast of body and placeholder text, overflow at mobile width, focus visibility on the primary action. For multi-view targets, check 3-5 representative pages.

**Desktop apps** (Electron, NW.js, CEF, WebView2): when the session can reach the app's window, take turns in it (A, then B) and leave it as found; otherwise run the floor scan on source only and say the rendered check did not run.

Write out: floor-scan hits with counts and locations, browser findings, false positives, and any skipped step with its concrete reason.

### Generate Combined Critique Report

Synthesize both assessments into a single report. Do not simply concatenate. Weave the findings together, noting where the design review and the floor scan agree, where the scan caught issues the review missed, and where scan hits are false positives.

The chat response is the primary user-facing deliverable. Present the full structured critique below in chat; do not replace it with a summary and a link. The saved snapshot is an archive of that run.

Structure your feedback as a design director would:

#### Report header

The report's first line declares the method: `Method: single-session (A, then B)`, or `Method: design review only (native platform)`.

#### Design Health Score
> *Use Assessment A's scores; the bands are under [Scoring the report](#scoring-the-report) below.*

Present the Nielsen's 10 heuristics scores as a table:

| # | Heuristic | Score | Key Issue |
|---|-----------|-------|-----------|
| 1 | Visibility of System Status | ? | [specific finding and its next point, or "n/a" if solid] |
| 2 | Match System / Real World | ? | |
| 3 | User Control and Freedom | ? | |
| 4 | Consistency and Standards | ? | |
| 5 | Error Prevention | ? | |
| 6 | Recognition Rather Than Recall | ? | |
| 7 | Flexibility and Efficiency | ? | |
| 8 | Aesthetic and Minimalist Design | ? | |
| 9 | Error Recovery | ? | |
| 10 | Help and Documentation | ? | |
| **Total** | | **??/[applicable max]** | **[Rating band]** |

The applicable maximum is 4 times the number of heuristics you actually scored: **/40** when all ten apply, **/32** when two are `n/a`. Never print `/40` over a partial set.

Be honest with scores. A 4 means genuinely excellent. Most real interfaces score 20-32 out of 40.

**Mode applicability**: heuristics 7 (Flexibility and Efficiency) and 10 (Help and Documentation) may be scored `n/a` on Persuade and Experience surfaces (landing pages, campaigns, portfolios, bodies of work), as may any other heuristic that genuinely cannot apply to the surface under review. Write `n/a` in the Score cell with a one-line reason, and renormalize the total to the applicable maximum (e.g. **24/32** when two heuristics are n/a) so the rating band stays proportional. The persisted snapshot must record the applicable maximum and which heuristics were scored n/a.

#### Design Specificity Verdict

**Start here.** Does the result feel authored for this product, or category-interchangeable?

**LLM assessment**: Your unanchored evaluation of design specificity. Cover overall coherence, structural sameness, category-interchangeable choices, and missed opportunities for product character.

**Floor scan**: Summarize what Assessment B's floor scan found, with counts and file locations. Note any issues the scan caught that the design review missed, and flag any false positives. On a native platform, write `not applicable (native platform)` instead.

#### Overall Impression
A brief gut reaction: what works, what doesn't, and the single biggest opportunity.

#### What's Working
Highlight 2-3 things done well. Be specific about why they work.

#### Priority Issues
The 3-5 most impactful design problems, ordered by importance.

For each issue, tag with **P0-P3 severity** (see [Issue Severity below](#issue-severity-p0p3) for definitions):
- **[F? · P?] What**: Name the problem clearly
- **Why it matters**: How this hurts users or undermines goals
- **Fix**: What to do about it (be concrete)
- **Suggested command**: Which command could address this (from: /koodattu-impeccable adapt, /koodattu-impeccable animate, /koodattu-impeccable audit, /koodattu-impeccable bolder, /koodattu-impeccable clarify, /koodattu-impeccable colorize, /koodattu-impeccable critique, /koodattu-impeccable delight, /koodattu-impeccable distill, /koodattu-impeccable document, /koodattu-impeccable harden, /koodattu-impeccable layout, /koodattu-impeccable onboard, /koodattu-impeccable optimize, /koodattu-impeccable overdrive, /koodattu-impeccable polish, /koodattu-impeccable quieter, /koodattu-impeccable shape, /koodattu-impeccable typeset)

#### Persona Red Flags
> *Use Assessment A's persona red flags; it selected the personas from [critique-rubric.md](critique-rubric.md).*

Assessment A selected 2-3 personas most relevant to this interface type (the selection table in critique-rubric.md). If PRODUCT.md has a `## Users` section, also generate 1-2 project-specific personas from it and from `## Brand Commitments`.

For each selected persona, walk through the primary user action and list specific red flags found:

**Alex (Power User)**: No keyboard shortcuts detected. Form requires 8 clicks for primary action. Forced modal onboarding. High abandonment risk.

**Jordan (First-Timer)**: Icon-only nav in sidebar. Technical jargon in error messages ("404 Not Found"). No visible help. Will abandon at step 2.

Be specific. Name the exact elements and interactions that fail each persona. Don't write generic persona descriptions; write what broke for them.

#### Minor Observations
Quick notes on smaller issues worth addressing.

#### Questions to Consider
Provocative questions that might unlock better solutions:
- "What if the primary action were more prominent?"
- "Does this need to feel this complex?"
- "What would a confident version of this look like?"

#### All Findings
In chat, give its count in one line, or the whole table when this run saves no snapshot. Every finding that survived synthesis, one row each: `| ID | P | H | Where | What | Fix |`.

**Remember**:
- Be direct. Vague feedback wastes everyone's time.
- Be specific. "The submit button," not "some elements."
- Say what's wrong AND why it matters to users.
- Give concrete suggestions. Cut "consider exploring..." entirely.
- Prioritize ruthlessly. If everything is important, nothing is.
- Don't soften criticism. Developers need honest feedback to ship great design.

### Deliver the Report

Write the full report into the chat response now, before any saving. This is the deliverable; everything below it is bookkeeping. If the report exists only in `.impeccable/critique/`, the run produced nothing.

### Since Last Run

Only when an earlier run left a snapshot for this target: the newest `.impeccable/critique/*-<slug>.md` whose frontmatter does not say `closed: true`. Open it only now, with the report delivered; this list **never** changes the report's scores or findings. Check each row of its `All Findings` table where it points in the current code; for what only the rendered page shows, look at the page if it is still up, else at what this run's assessments saw. List each earlier ID and what it said as `fixed`, `partly fixed`, `still open`, or `unchecked` when nothing showed that state; judge by that check, not by whether this run found it again.

### Save the Snapshot

Skip this when the target has no slug, and say why in one line of the close: "Not saved: critique one page, component or file to keep its history."

1. **Write** `.impeccable/critique/<YYYY-MM-DD>-<slug>.md` (add `-2`, `-3` when the name is taken) with your file tool. Frontmatter first, then the delivered report from the heuristic table through Questions to Consider, plus the Since Last Run list and the All Findings table in full; stop before Ask the User.
   ```yaml
   ---
   target: "<resolved path or URL>"
   date: <YYYY-MM-DD>
   total_score: <n>
   max_score: <applicable maximum, 40 when all apply>
   na_heuristics: [<numbers scored n/a>]
   p0_count: <n>
   p1_count: <n>
   p2_count: <n>
   p3_count: <n>
   closed: false
   ---
   ```
   The four counts are the All Findings rows by priority. Copy the delivered report; if you are composing it for the first time here, you skipped Deliver the Report: go back and send it.
2. **Read the trend** from the frontmatter of the last five snapshots for this slug (including the one you just wrote), oldest first.
3. **Append one line to the user-visible output**, after the report and before the questions:

   > **Trend for `<slug>` (last 5 runs): 24 → 28 → 32 → 29 → 32 (out of 40)**
   > Wrote `.impeccable/critique/<filename>`.

   When the entries share one maximum, state it once as above. When they differ, print each score with its own denominator (`24/32 → 30/40`) and note that the runs scored different heuristic sets. On the first run for the slug, say: "First run for this target, no trend yet."
4. **Close the run.** Go to Ask the User and emit the questions, or the `Questions skipped: <reason>` line when the count allows it. Saving is bookkeeping, not an ending; stopping here leaves the user with a report and no way forward, and leaves polish with no priorities to inherit.

A failure while saving never blocks the rest of the flow: say what failed in one line and move on.

### Ask the User

**After presenting findings**, use targeted questions based on what was actually found. Ask with the AskUserQuestion tool and wait for the answer before continuing. These answers will shape the action plan.

Ask in the same message that carries the report, with the report written out first and the question last. Do not split the two across turns: a turn that ends on the report is a turn that ends, and the questions never arrive. Order within the message is what matters, because prose emitted after a structured question is withheld until the user answers.

Ask questions along these lines (adapt to the specific findings; do not ask generic questions):

1. **Priority direction**: Based on the issues found, ask which category matters most to the user right now. For example: "I found problems with visual hierarchy, color usage, and information overload. Which area should we tackle first?" Offer the top 2-3 issue categories as options.

2. **Design intent**: If the critique found a tonal mismatch, ask whether it was intentional. For example: "The interface feels clinical and corporate. Is that the intended tone, or should it feel warmer/bolder/more playful?" Offer 2-3 tonal directions as options based on what would fix the issues found.

3. **Scope**: Ask how much the user wants to take on. For example: "I found N issues. Want to address everything, or focus on the top 3?" Offer scope options like "Top 3 only", "All issues", "Critical issues only".

4. **Constraints** (optional; only ask if relevant): If the findings touch many areas, ask if anything is off-limits. For example: "Should any sections stay as-is?" This prevents the plan from touching things the user considers done.

**Rules for questions**:
- Every question must reference specific findings from the report. Never ask generic "who is your audience?" questions.
- Keep it to 2-4 questions maximum. Respect the user's time.
- Offer concrete options, not open-ended prompts.
- Skipping is allowed only when the report listed **fewer than 3 Priority Issues**, or on a read-only or delegated run. Count them; do not judge the findings "straightforward" by feel. At 3 or more on an interactive run, the questions are required.

**Final-question gate.** The user-visible response must either include the targeted questions or carry the literal line `Questions skipped: <reason>` naming the count or the delegated run that permitted the skip. Each question must include 2-3 concrete answer options tied to the actual critique findings. Do not end with only open-ended questions, and do not end with neither: stopping after the report, having asked nothing and printed no skip line, is the most common way this command fails.

### Recommended Actions

**After receiving the user's answers**, present a prioritized action summary reflecting the user's priorities and scope from Ask the User.

#### Action Summary

List recommended commands in priority order, based on the user's answers:

1. **`/command-name`**: Brief description of what to fix (specific context from critique findings)
2. **`/command-name`**: Brief description (specific context)
...

**Rules for recommendations**:
- Only recommend commands from: /koodattu-impeccable adapt, /koodattu-impeccable animate, /koodattu-impeccable audit, /koodattu-impeccable bolder, /koodattu-impeccable clarify, /koodattu-impeccable colorize, /koodattu-impeccable critique, /koodattu-impeccable delight, /koodattu-impeccable distill, /koodattu-impeccable document, /koodattu-impeccable harden, /koodattu-impeccable layout, /koodattu-impeccable onboard, /koodattu-impeccable optimize, /koodattu-impeccable overdrive, /koodattu-impeccable polish, /koodattu-impeccable quieter, /koodattu-impeccable shape, /koodattu-impeccable typeset
- Order by the user's stated priorities first, then by impact
- Each item's description should carry enough context that the command knows what to focus on
- Map each Priority Issue to the appropriate command
- Skip commands that would address zero issues
- If the user chose a limited scope, only include items within that scope
- If the user marked areas as off-limits, exclude commands that would touch those areas
- End with `/koodattu-impeccable polish` as the final step if any fixes were recommended

After presenting the summary, tell the user:

> You can ask me to run these one at a time, all at once, or in any order you prefer.
>
> Re-run `/koodattu-impeccable critique` after fixes to see your score improve.

---

## Reference Material

Assessment A scores against [critique-rubric.md](critique-rubric.md): the cognitive load checklist, the heuristic scoring guide, and the personas. The report uses the bands and severities below.

### Scoring the report

#### Score Summary

**Total possible**: 40 points (10 heuristics × 4 max)

| Score Range | Rating | What It Means |
|-------------|--------|---------------|
| 36–40 | Excellent | Minor polish only; ship it |
| 28–35 | Good | Address weak areas, solid foundation |
| 20–27 | Acceptable | Significant improvements needed before users are happy |
| 12–19 | Poor | Major UX overhaul required; core experience broken |
| 0–11 | Critical | Redesign needed; unusable in current state |

When heuristics were scored `n/a`, the maximum is lower than 40; read the band off the percentage instead of the raw number (90%+ Excellent, 70%+ Good, 50%+ Acceptable, 30%+ Poor, below that Critical). 24/32 is 75%, so Good.

---

#### Issue Severity (P0–P3)

Tag each individual issue found during scoring with a priority level:

| Priority | Name | Description | Action |
|----------|------|-------------|--------|
| **P0** | Blocking | Prevents task completion entirely | Fix immediately; this is a showstopper |
| **P1** | Major | Causes significant difficulty or confusion | Fix before release |
| **P2** | Minor | Annoyance, but workaround exists | Fix in next pass |
| **P3** | Polish | Nice-to-fix, no real user impact | Fix if time permits |

**Tip**: If you're unsure between two levels, ask: "Would a user contact support about this?" If yes, it's at least P1.
