---
name: ui-ux
description: Apply context-sensitive UI/UX judgment to interface design, restructuring, implementation, or review when explicitly invoked. Assess user goals and tradeoffs to choose clear information, layout, controls, browsing, interaction states, aesthetics, and concise copy.
---

# UI/UX

Use only when explicitly invoked. Improve the requested surface within scope; respect the user's direction and reuse suitable components and design tokens without treating the existing layout as fixed. These are decision criteria, not a prescribed aesthetic.

## Exercise contextual judgment

- Choose for the actual situation. Assess the user's task, content structure and volume, familiarity, frequency of use, device and input, and relevant constraints. Weigh the factors that materially affect the decision.
- Treat research and established patterns as evidence, not universal answers. Check whether the studied users, tasks, domain, and conditions transfer to this screen. Familiarity, novelty, or popularity alone does not establish suitability.
- Examples and named patterns in this skill illustrate reasoning; they are neither mandatory mappings nor an exhaustive menu. Adapt, combine, or depart from them when the user's outcome calls for it. Preserve accessibility, clear semantics, and truthful behavior.
- For consequential choices, compare plausible alternatives by clarity, effort, continuity, control, and implementation cost. Choose the simplest sufficient solution and briefly explain material tradeoffs. Routine choices do not require a formal comparison or extra features.
- Validate the choice in the actual user flow. Revise it when observed behavior or stronger evidence contradicts the initial reasoning.

## Start with the user's goal

- Identify what the user needs to understand, find, compare, decide, create, or do. Let that goal determine the information, layout, and primary action. Infer from product context; state only material assumptions, without inventing a persona or planning documents.
- Choose a representation that makes the relevant information, relationships, and actions easy to understand. Show decision-relevant information first; avoid exposing the data model as the interface.
- Keep frequent actions and essential information visible. Reveal occasional detail progressively. Let users recognize choices and compare information without memorizing previous screens.

## Assess the depth of change

- For an existing UI, decide whether the problem calls for local refinement or a different organization of information and interaction. A broad request to improve a screen warrants assessing its underlying structure before polishing individual components.
- When the current structure limits the user's task, consider a materially different presentation or flow. Compare its expected benefits and costs with incremental refinement. Derive the alternative from the information and user goal; avoid anchoring on existing controls or choosing a redesign merely for novelty.
- Choose the least complex change that adequately solves the problem. This may require substantial reorganization; the smallest code diff is not always the best UI solution. Reuse working implementation where it supports the chosen design.
- Implement justified restructuring within the authorized surface and goal. Do not wait for the user to invent the better organization. Preserve required information, capabilities, accessibility, and business rules unless changing them is part of the request.
- If a worthwhile rework exceeds scope or depends on an unresolved product decision, make a concrete proposal: the current limitation, recommended organization and flow, expected user benefit, tradeoffs, and affected scope. Complete independent work already authorized. Do not silently expand a narrow task or stop at a vague suggestion to refactor.

## Layout earns its structure

- Make importance apparent through placement, scale, contrast, and spacing before adding decoration.
- Start with an open layout. Group related content through proximity, alignment, headings, or subtle dividers. Use cards when a bounded object benefits from its own surface or interaction; do not wrap every section or nest cards merely to create hierarchy.
- Use available width to support relevant relationships and simultaneous visibility. Avoid turning desktop screens into one narrow vertical stack by default. Keep related controls together and reading lines comfortable; useful whitespace need not be filled.
- Group by meaning and task. Make relationships and action scope clear through proximity, alignment, and consistent spacing, tight within groups and larger between them. Preserve these relationships when the layout adapts.
- Choose alignment to support reading, scanning, or comparison. Place actions near what they affect. Do not force everything into one left edge or introduce arbitrary offsets for novelty. Use normal layout systems; absolute positioning is not a substitute for composition.
- Adapt columns and toolbars when space becomes constrained. Preserve logical reading and keyboard order, readable text, and usable targets rather than shrinking the desktop composition.

## Make collections useful

Assess these controls proactively when implementing a collection; include those justified by the task and scope:

- **Search** when users know what they seek or scanning becomes burdensome.
- **Filters** when meaningful attributes, categories, or status help narrow the set.
- **Sort** when alternate orders help users compare or prioritize. Choose a useful default and show the current order.

Keep controls near the results they affect. Show active criteria, an easy reset, and useful result feedback. Distinguish an empty collection from no matching results; offer the relevant next step. Search, filter, and sort the intended collection, not silently only loaded items. Surface data/API limitations instead of shipping misleading controls.

## Choose browsing deliberately

Choose how content is revealed and navigated by weighing exploration, precise retrieval, comparison, orientation, stopping points, and returning to earlier items. Balance interruption cost against user control, accessibility, and performance. Load content on demand when useful; an API returning pages does not determine the navigation UI.

Do not default to previous/next buttons or infinite scroll without considering the task. Small collections may need neither. Preserve query, filters, sort, loaded content, and position when returning from details. Make loading, completion, and retry visible. Appending content must not jump the viewport, steal focus, or make the footer unreachable. Keep keyboard access and long-list performance usable.

## Interaction states are a system

Use consistent state treatments across components. For each applicable control:

| State | Required behavior |
| --- | --- |
| Default | Its role and available action are understandable. |
| Hover | Visibly highlight the interactive target through its surface, border, or foreground. Keep geometry stable. Static content should not imply clickability. |
| Pressed | Give immediate, distinct feedback while the pointer or activation key is held down. This is temporary. |
| Selected / on / current | Keep the state visible after activation and pointer exit. Use an indicator, shape, weight, or label in addition to color. Hover must preserve it. |
| Keyboard focus | Show a clear focus indicator that can coexist with hover and selection. |
| Disabled | Make unavailability recognizable, prevent activation, and explain the reason when it is not apparent. |

Selection applies to selectable controls, not every button. Use appropriate native semantics and accessible state attributes. Keep text and indicators legible in every state. Do not hide essential information or actions behind hover; touch and keyboard users must have access. Avoid hover effects that move targets or shift layout.

Show progress and outcomes for asynchronous actions. Keep useful content stable during updates; prevent stale responses from replacing newer results. Make errors recoverable and preserve entered work. Support cancellation or undo when appropriate.

## Make it enjoyable to use

Aim for an effortless, satisfying feel: coherent typography and color, balanced composition, readable density, prompt feedback, and predictable behavior. Use deliberate accents and visual character suited to the product. Decorative effects must earn their space. Motion should clarify feedback or continuity, respect reduced-motion preferences, and never delay repeated tasks. Visual polish and successful task completion both matter.

## Copy earns its space

- Prefer short, concrete labels and action verbs. Delete decorative subtitles, repeated headings, promotional adjectives, redundant instructions, and paragraphs explaining obvious controls.
- Add help only when it resolves a real ambiguity, requirement, consequence, or recovery step. Put it beside the relevant decision; reveal secondary detail when needed.
- Preserve necessary labels, errors, status, and accessibility text. Brevity must not make the user guess. If a simple interaction needs a paragraph to explain it, simplify the interaction first.

## Check the result

For implemented UI, inspect wide and narrow layouts with realistic sparse, dense, and long content. Complete the main task, including relevant search/filter/sort, more-results loading, opening an item and returning, and empty/error recovery. Exercise hover, press, release, selection, and keyboard focus. Check hierarchy, grouping, wasted width, overflow, contrast, and unnecessary copy. Fix issues within scope and briefly report verification and any unrun checks.

For structural rework, compare the complete user flow with the previous approach. Verify the intended improvement and retained capabilities; identify benefits that still need user validation.

## Research background

The guidance above is self-contained; these references are optional background:

- [NN/g: usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/), [grouping through proximity](https://www.nngroup.com/articles/gestalt-proximity/), and [aesthetics and usability](https://www.nngroup.com/articles/aesthetic-usability-effect/).
- [NN/g: choosing infinite scroll, Load more, or pagination](https://www.nngroup.com/articles/infinite-scrolling-tips/).
- [Carbon: table controls and action scope](https://www.carbondesignsystem.com/building-blocks/core/components/data-table/guidelines).
- [Baymard: product-finding research updates](https://baymard.com/research-articles/product-finding-2024-launch) and [restoring browsing position](https://baymard.com/research-articles/return-same-place). Baymard's findings concern ecommerce; apply the relevant principles according to the task.
