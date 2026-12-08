# Diagrams, networks, and schedules

## Source format first

Decide what the source of truth is before picking a renderer. For
documentation, a text format kept in the repo beats a drawn image:

| Diagram | Default source |
|---|---|
| Flowchart, sequence, simple class or state diagram in Markdown | Mermaid |
| Larger UML, detailed sequence diagrams | PlantUML |
| Software architecture (context, containers, components) | C4 via Structurizr DSL, or Mermaid C4 for small cases |
| Database schema | DBML, or Mermaid `erDiagram` |
| General directed graphs, build-time generation | Graphviz DOT or D2 |
| Business processes | BPMN XML |

Pick the notation by the modeling job and audience: a sequence diagram for
interactions over time, a state diagram for lifecycles, an ER diagram for
data, C4 for system structure. Don't draw everything as boxes and arrows.

## Layout by graph type

| Graph | Layout |
|---|---|
| Trees, hierarchies | Tidy tree or layered layout |
| Directed graphs with a flow (state machines, dependencies, workflows, ERDs) | Layered (Sugiyama): Graphviz `dot`, ELK Layered, Dagre |
| Undirected networks | Force-directed or stress (Graphviz `neato`, `sfdp`, d3-force) |
| Dense networks | An adjacency matrix, filtering, or a focus view instead of one hairball |

- Force layout on a directed diagram scatters its direction; use layered.
- Give the layout engine the real node sizes; fixing collisions after
  layout fails.
- Keep edges from running under nodes and labels; use orthogonal routing
  for block diagrams.
- In interactive editors, keep positions stable across small edits
  (incremental layout) instead of re-running the whole layout.
- Keep text readable at its real size and let the canvas scroll or zoom,
  rather than shrinking text to fit.

## Interactive diagram libraries

React Flow for editable node editors in React (with ELK or Dagre for
layout), Cytoscape.js when graph algorithms matter, Sigma.js for large
networks, JointJS or GoJS for full diagram editors.

## Gantt charts and schedules

- Read-only roadmaps and schedules: a timeline in the chart library,
  Highcharts Gantt, Frappe Gantt, or plain SVG.
- Editable scheduling with dependencies, calendars, resources, baselines,
  and undo: a dedicated Gantt component (Bryntum, DHTMLX, Syncfusion, Kendo)
  rather than building a scheduler.
- Exports from project tools (MS Project, Jira, GitHub Projects) need
  normalizing: dates, time zones, dependency types, and missing end dates.
  Don't infer planned bars from issue created and closed dates unless the
  user asked for actual history.

Sources: our backup `node-link-and-diagram-layout`,
`uml-and-software-architecture-visualization`, `gantt-chart-visualization`.
Rewritten.
