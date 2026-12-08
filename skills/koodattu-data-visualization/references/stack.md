# Choosing the stack

Use the project's existing chart library unless it can't do the job. Pick
against the real page: how many charts, how many marks, which devices.

## Default by need

| Need | Default |
|---|---|
| Standard charts in an app | The project's library (Recharts, Chart.js, ECharts, Nivo, Plotly, and so on); otherwise a declarative grammar (Vega-Lite, Observable Plot) |
| Static or publication figures | The analysis language's plotting tool (matplotlib, ggplot2, Plotly) with a reproducible script |
| Custom geometry, annotation, or interaction beyond a grammar | D3 for scales, shapes, and layout, rendered to SVG |
| Many marks (tens of thousands), frequent redraws, or a grid of sparklines | Canvas 2D, with SVG or HTML for axes and labels |
| Very large 2D data, smooth pan/zoom, GPU picking | WebGL through a library: deck.gl (layers, geo), regl-scatterplot, Plotly or ECharts GL traces, Sigma.js (graphs) |
| True 3D (point clouds, terrain, volumes) | Three.js, or CesiumJS for globes and terrain |
| Product map with pan, zoom, markers | MapLibre or Leaflet; Google Maps when Places or routing are required |
| Thematic map (choropleth, symbols) | D3-geo or the declarative grammar's geo support |

## Rules of thumb

- D3 is not the default just because it can do anything; it costs
  maintenance. Use it when a grammar or the project library can't.
- WebGL is wrong for small, static, label-heavy charts; SVG is clearer and
  accessible.
- Rule out the high-level GPU libraries before writing raw WebGL or
  shaders.
- Text and axes stay in SVG or HTML even when marks are on Canvas or WebGL,
  so they stay sharp, selectable, and accessible.
- Canvas and WebGL charts need their own accessibility path: a data table,
  keyboard focus on data points, and a text summary.
- Charts in server-rendered frameworks (Next.js) render on the client;
  load heavy chart libraries lazily and give them a sized placeholder so the
  page doesn't jump.
- Particle effects, 3D, and scroll-driven animation are renderer features,
  not chart types. Use them when they encode something (flow, direction,
  recency) and keep a static fallback.

Sources: our backup `data-visualization` (`default-stack-selection.md`),
`canvas2d-data-visualization`, `threejs-data-visualization`,
`react-and-nextjs-data-visualization`. Rewritten.
