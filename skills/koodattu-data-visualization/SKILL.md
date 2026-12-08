---
name: koodattu-data-visualization
description: Charts, dashboards, maps, diagrams, and other data graphics, covering which form to use, honest encoding, color, labeling, interaction, rendering stack, testing, and export. Use when creating, changing, critiquing, or fixing any chart, graph, plot, KPI tile, sparkline, heatmap, map, network or architecture diagram, Gantt or timeline, or dashboard content, in any library or plotting tool, even when the user only says "show this data" or "visualize".
metadata:
  version: "1.0.0"
---

# Data visualization

Covers what a data graphic shows and how: form, encoding, color, labels,
interaction, rendering, and checks. The page around it is
`koodattu-product-ui-ux`; chart motion beyond simple transitions is
`koodattu-animations`. In Claude Code, the built-in `dataviz` skill has a
palette validator and mark specs; use it for color and marks when it is
available, and this skill for everything else.

## Gotchas

- **Dual axes.** Two y-scales on one plot invent a correlation through an
  arbitrary alignment. Use two charts, small multiples, or index both
  series to 100 at a common start.
- **Chart where a number would do.** One value is a stat tile, a 2-slice pie
  is a ratio, and eight colored series when the story is one line going up
  is emphasis: highlight one, gray the rest.
- **Missing shown as zero.** Nulls drawn as zero, gaps interpolated
  silently, or the last partial period plotted as a crash. Show missing as
  missing and mark partial periods.
- **Raw counts on a map.** A choropleth of counts mostly shows where people
  live. Normalize by population or area, or don't use a map.
- **Truncated bar axes.** Bars encode length, so their axis starts at zero.
  Lines may zoom in on the range that matters.
- **Color by rank.** Colors assigned by current order get repainted when a
  filter removes a series. Color follows the entity.
- **Rainbow scales and generated hues.** Magnitude uses one hue from light
  to dark; past about 7 categories, fold the tail into "Other" or use small
  multiples instead of inventing more colors.
- **Tooltip-only values.** A value readable only on hover is lost on touch,
  keyboard, print, and screen readers. Provide labels or a table view.
- **Fabricated data.** Example or placeholder values presented as real.
  Label illustrative data as illustrative; never invent sources or trends.

## Core rules

1. **Start from the question.** Name the reader, the question the graphic
   answers, the data's shape, units, aggregation, and source before
   picking a chart. Sometimes the answer is a table or a single number.
2. **Pick the form by the data's job** (magnitude, change over time,
   identity, part of a whole, distribution, relationship, location,
   structure), then color by the job color does, last.
3. **Make it honest:** explicit units, a correct denominator, visible
   uncertainty when it changes the reading, and sorting that serves the
   question.
4. **Make it readable without color or hover:** a legend for two or more
   series, selective direct labels, text in text colors (not series
   colors), and a data table or text alternative.
5. **Use the simplest stack that does the job,** usually the project's
   existing chart library.
6. **Check the numbers on screen** against known values from the source,
   and look at the rendered output for collisions, clipping, and overflow.

## Routing

| Situation | Read |
|---|---|
| Choosing a chart type, color, labels, legends, tooltips, filters | [references/form-and-color.md](references/form-and-color.md) |
| Distributions, uncertainty, missing data, aggregation, rates, maps vs. not | [references/honesty.md](references/honesty.md) |
| Picking a library or renderer (SVG, declarative, D3, Canvas, WebGL, maps) | [references/stack.md](references/stack.md) |
| Dashboards, KPI rows, live or streaming data | [references/dashboards.md](references/dashboards.md) |
| Node-link, architecture, UML, ER, flow diagrams, Gantt and schedules | [references/diagrams.md](references/diagrams.md) |
| Testing charts, screenshots, exporting to PNG, PDF, or slides | [references/testing-and-export.md](references/testing-and-export.md) |
