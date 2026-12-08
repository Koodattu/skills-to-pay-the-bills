# Dashboards and live data

## Layout

- Lead with the current state: the one or few numbers the dashboard exists
  for, then supporting trends, then diagnostics and controls.
- Avoid a grid of equally weighted tiles unless users really scan peers
  uniformly.
- Keep the most important metric in a stable position and encoding across
  refreshes and screens.
- Keys sit with their charts (direct labels or a legend in the chart card),
  not in a shared legend elsewhere.
- One filter row above everything it scopes. Filters change every chart
  consistently and live in the URL.
- On mobile, the live state comes first; filters go in a sheet or drawer,
  not stacked above the data.
- Normal states explain themselves through labels; reserve callouts for
  anomalies, caveats, and actions.

## KPI tiles

Value, unit, the comparison it's measured against ("vs last week"), and the
direction that is good. Green is not always up: rising error rates are bad.
Use proportional figures for big standalone numbers and tabular figures
only where numbers align in columns.

## Live and streaming data

- Show the time window and the last-updated time next to the data.
- Separate live from historical context visually.
- Handle late, missing, duplicate, and out-of-order events explicitly.
- Keep the last good render visible during reconnects, with stale,
  delayed, partial, offline, and error states each looking different from
  normal live data.
- Aggregate or downsample before rendering (for example LTTB for lines,
  binning for scatters); don't push every raw point to the screen.
- Throttle redraws to what a human can read (about 1 to 4 per second for
  most metrics), and pause updates when the tab is hidden.
- Alerts and thresholds are drawn on the chart, not only in a separate
  list.

Sources: our backup `dashboards-and-real-time-visualization`; Anthropic's
bundled `dataviz` skill (KPI and filter guidance). Rewritten.
