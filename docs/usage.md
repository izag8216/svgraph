# Usage Guide

## Installation

```bash
pip install svgraph
```

## Basic Flowchart

Create a YAML file:

```yaml
type: flowchart
title: My Process
nodes:
  - id: start
    type: circle
    label: Start
  - id: step1
    type: rect
    label: Do Something
  - id: end
    type: pill
    label: End
edges:
  - from: start
    to: step1
  - from: step1
    to: end
```

Render:

```bash
svgraph render mychart.yaml -o mychart.svg
```

## Basic Sequence Diagram

Create a JSON file:

```json
{
  "type": "sequence",
  "title": "API Call",
  "participants": [
    {"id": "client", "label": "Client"},
    {"id": "api", "label": "API Server"}
  ],
  "messages": [
    {"from": "client", "to": "api", "label": "GET /users", "type": "solid"},
    {"from": "api", "to": "client", "label": "200 OK", "type": "return"}
  ]
}
```

Render with dark theme:

```bash
svgraph render api.json --theme dark -o api.svg
```

## Themes

| Theme | Best For |
|-------|----------|
| `default` | General use, white backgrounds |
| `dark` | Dark mode documentation, slides |
| `minimal` | Print, monochrome contexts |

## Tips

- Use quoted strings for edge labels that look like booleans (`"Yes"`, `"No"`, `"true"`)
- The `type` field in input is optional if you specify `--type` on the CLI
- Output to stdout by omitting `--output` (useful for piping)
