# Honest encoding

## Data treatment

- Check before drawing: missing versus zero, denominators, units, time
  zones, filters, duplicates, and whether totals add up. Most wrong charts
  are wrong data, not wrong design.
- Show missing data as gaps or explicit markers, and say how much is
  missing. Don't interpolate across gaps without saying so.
- Mark incomplete periods (this month so far) differently or leave them
  out; a partial period looks like a drop.
- Compare rates, not counts, when the groups differ in size. Name the
  denominator in the label ("per 1,000 residents").
- State the aggregation (sum, mean, median) and window. Smoothing and
  rolling averages need their window in the label.
- Sort by value for ranking questions, by the natural order for ordered
  categories, and alphabetically only when people look items up by name.

## Distributions and uncertainty

- An average alone hides spread and outliers. Show the distribution or add
  spread (interquartile range, standard deviation) when it changes the
  reading.
- For small samples, show the individual points (strip or beeswarm), and
  show sample size near the chart.
- Error bars must say what they are: standard deviation, standard error,
  and confidence intervals differ by a lot. Name it in the legend or note.
- Forecasts and estimates look different from observed data (a lighter or
  dashed line, a band for the interval) and the boundary is labeled.
- Don't show more precision than the data has: round to what's meaningful.

## Scales

- Bar and area charts start at zero. Lines may use a tighter range.
- Log scales are for data spanning orders of magnitude, and they are
  labeled as log.
- Use the same scale across small multiples unless the point is shape, and
  then say the scales differ.
- Never two y-axes on one plot.

## Maps

- Use a map only when location, adjacency, or distance matters to the
  question. Ranking regions is a bar chart.
- Choropleths need normalized values; raw counts go on proportional
  symbols, or a different chart.
- Big, sparsely populated regions dominate a choropleth visually. Consider
  a tile grid map or a cartogram when area misleads.
- Pick a projection for what it preserves: equal-area for comparing
  regions, Web Mercator only for street-level slippy maps.
- Classify values into at most about 7 bins with a stated method
  (quantile, equal interval, natural breaks); the method changes the
  story.

## Illustrative data

Label example, synthetic, or placeholder data as such in the graphic. Don't
invent sources, trends, or confidence to make a draft persuasive.

Sources: our backup `statistical-and-uncertainty-visualization`,
`geospatial-and-cartographic-visualization`, and `data-visualization`.
Rewritten.
