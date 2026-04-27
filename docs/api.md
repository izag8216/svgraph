# API Reference

## Module: `svgraph.parser`

### `parse_input(raw: str, filename: str = "") -> dict`

Parse a raw string as YAML or JSON.

**Parameters:**
- `raw` (str): File content
- `filename` (str): Original filename for format detection

**Returns:**
- `dict`: Parsed diagram definition

**Raises:**
- `ValueError`: On parse errors

## Module: `svgraph.themes`

### `get_theme(name: str) -> Theme`

Get a theme by name. Falls back to `default` if not found.

### `Theme` (dataclass)

| Field | Type | Description |
|-------|------|-------------|
| `name` | str | Theme identifier |
| `background` | str | SVG background color (hex) |
| `text` | str | Primary text color |
| `text_secondary` | str | Secondary text color |
| `node_fill` | str | Default node fill |
| `node_stroke` | str | Default node stroke |
| `edge_color` | str | Edge/arrow color |
| `font_family` | str | Font family string |
| `font_size` | int | Base font size (px) |

## Module: `svgraph.diagrams.flowchart`

### `FlowchartRenderer(theme, width=None, height=None)`

Render flowchart diagrams.

**Method:** `render(data: dict) -> str`

Returns complete SVG string.

**Expected input schema:**
```yaml
type: flowchart
title: optional string
nodes:
  - id: string
    label: string
    type: rect | diamond | circle | pill
edges:
  - from: node_id
    to: node_id
    label: optional string
```

## Module: `svgraph.diagrams.sequence`

### `SequenceRenderer(theme, width=None, height=None)`

Render sequence diagrams.

**Method:** `render(data: dict) -> str`

Returns complete SVG string.

**Expected input schema:**
```yaml
type: sequence
title: optional string
participants:
  - id: string
    label: string
messages:
  - from: participant_id
    to: participant_id
    label: string
    type: solid | dashed | return
```
