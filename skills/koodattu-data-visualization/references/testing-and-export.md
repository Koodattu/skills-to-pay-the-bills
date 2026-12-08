# Testing and export

## What to test where

| Level | Covers |
|---|---|
| Unit | Data transforms, scales and domains, bin edges, sorting, number and date formatting, color assignment, tooltip content |
| Component | Legends, accessible names, empty, loading, and error states, interaction callbacks |
| Screenshot | Label collisions, clipping, tick overlap, annotation placement, dense states, dark mode |
| End to end | Cross-filtering, URL state, drill-down, export and download |

- Use fixed fixtures with known answers, including empty data, one point,
  nulls, negative values, very large values, and long category names.
- Assert values reach the screen correctly (a known total appears as the
  label), not that the chart library was called.
- Screenshot tests need deterministic data, fonts, size, and animations
  off. Baseline a few key states, not every frame.
- Canvas and WebGL can't be queried through the DOM: test the data model
  and interaction logic, check the canvas isn't blank, and use targeted
  screenshots.

## Export

- Check the actual exported file, not the web view: fonts, clipping, label
  sizes, background color, and resolution.
- Interactivity doesn't survive export. Make the static version carry the
  key labels and values that the tooltip carried on screen.
- Raster exports for slides at 2x the display size; vector (SVG, PDF) for
  print and documents.
- A figure in a report keeps its title, units, source, and date with it.
- Generated figures come from a script that can be rerun on new data; never
  use AI-generated images as data evidence.

Sources: our backup `testing-data-visualizations`,
`reports-pdfs-and-slide-automation`. Rewritten.
