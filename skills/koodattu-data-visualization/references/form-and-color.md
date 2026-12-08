# Form and color

## Is it a chart?

| Data | Use |
|---|---|
| One current value, maybe with a trend | Stat tile: value, change, optional sparkline |
| A few headline numbers | A row of stat tiles |
| One ratio against a limit | A meter (filled track) |
| More than about 7 classes that all matter | A table, or a table with a chart |

## The job picks the type

| Reader must | Default form |
|---|---|
| Compare magnitudes | Bars (horizontal for long names), sorted unless the categories have an order; heatmap for a grid |
| See change over time | Line; area only for a single series |
| Tell several series apart | Multi-line or grouped bars; small multiples past 4 or 5 |
| Focus on one series among many | Emphasis: one in the accent, the rest gray |
| See above/below a baseline or target | Diverging bars, or a line against a reference line |
| Compare parts of a whole | Ranked bars; a single stacked bar only for 6 or fewer parts at a glance |
| See shares change over time | Stacked bars or 100% stacked bars |
| See agree/disagree scales | Diverging stacked bars centered on neutral |
| See before and after per item | Dumbbell (dot plot with two points) |
| See a distribution | Histogram, box or violin with points, or a strip plot for small n |
| See a relationship | Scatter, with a trend line only if it's justified |

Pies and donuts compare close values poorly; use them only for a rough
split of 3 or 4 parts, if at all.

## Color by its job

- **Identity (categorical):** a fixed hue order assigned to entities,
  never cycled or regenerated. Up to 3 series color alone works; at 4 or
  more add direct labels or shapes; past 7 fold or facet.
- **Magnitude (sequential):** one hue, light to dark.
- **Polarity (diverging):** two opposite hues (warm against cool) with a
  neutral gray midpoint.
- **Status:** reserved good/warning/critical colors, always with an icon or
  label, never reused for an ordinary series.
- Check categorical palettes for color-vision deficiency with a tool
  rather than by eye. In dark mode, pick separate steps checked against the
  dark surface instead of inverting.

## Marks and chrome

- Thin marks, 2 px lines, markers at least 8 px; a small gap of background
  between adjacent fills instead of borders.
- Gridlines and axes are solid hairlines a shade off the background; no
  dashed grid (dashes read as projections or thresholds).
- Label selectively: the endpoint, the extreme, the series that matters.
  A number on every point goes unread.
- Put a label inside a bar only when it fits with padding; otherwise
  outside or in the tooltip.
- Size the container to include the axis labels, so the chart doesn't get
  its own scrollbar.
- Labels, values, and legends use text colors; the colored swatch beside
  them carries identity.

## Interaction

- Interactive web charts get a hover or focus tooltip by default: a
  crosshair on lines and areas, per-mark on bars and dots. Keyboard focus
  shows the same information.
- Hit areas larger than the mark (about 24 px); dense scatters use
  nearest-point lookup.
- One filter row above the charts it scopes; all charts follow the same
  filters.
- On refetch, keep the previous render dimmed instead of flashing a
  skeleton.

Sources: Anthropic's bundled `dataviz` skill (method, rewritten); our backup
`visualization-strategy-and-critique` and `accessibility-and-inclusive-visualization`.
Rewritten.
