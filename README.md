[![header](assets/header.svg)](https://github.com/izag8216/svgraph)

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-passing-brightgreen?style=for-the-badge&logo=pytest)](.github/workflows/ci.yml)
[![PyPI](https://img.shields.io/badge/PyPI-coming_soon-blue?style=for-the-badge&logo=pypi)](https://pypi.org)

[English](README.md) | [日本語](README.ja.md)

---

**svgraph** is a Python CLI tool that generates publication-ready SVG diagrams from YAML or JSON definitions. No browser, no Java runtime, no heavy dependencies -- just pure Python with a single optional dependency for YAML support.

## Why svgraph?

| Tool | Runtime | Dependencies | Output |
|------|---------|--------------|--------|
| Mermaid.js | Browser/Node.js | Heavy | SVG/PNG |
| PlantUML | Java | JVM | SVG/PNG |
| **svgraph** | **Python stdlib** | **PyYAML only** | **SVG** |

- **CI-friendly**: Runs in any Python environment without browser or JVM
- **Offline-first**: Air-gapped environments, local documentation builds
- **Embed-ready**: Standards-compliant SVG works in GitHub markdown, HTML, PDF
- **Lightweight**: ~500 lines of Python, single PyYAML dependency

## Installation

```bash
# From source
pip install git+https://github.com/izag8216/svgraph.git

# Or clone and install locally
git clone https://github.com/izag8216/svgraph.git
cd svgraph
pip install -e .
```

## Quick Start

### Flowchart

Create `diagram.yaml`:

```yaml
type: flowchart
title: User Login Flow
nodes:
  - id: start
    type: circle
    label: Start
  - id: input
    type: rect
    label: Enter Credentials
  - id: check
    type: diamond
    label: Valid?
  - id: success
    type: pill
    label: Dashboard
  - id: error
    type: rect
    label: Show Error
edges:
  - from: start
    to: input
  - from: input
    to: check
  - from: check
    to: success
    label: "Yes"
  - from: check
    to: error
    label: "No"
```

Render:

```bash
svgraph render diagram.yaml --output flow.svg
```

### Sequence Diagram

Create `sequence.json`:

```json
{
  "type": "sequence",
  "title": "OAuth Flow",
  "participants": [
    {"id": "client", "label": "Client App"},
    {"id": "server", "label": "Auth Server"},
    {"id": "db", "label": "Database"}
  ],
  "messages": [
    {"from": "client", "to": "server", "label": "POST /token", "type": "solid"},
    {"from": "server", "to": "db", "label": "Validate credentials", "type": "solid"},
    {"from": "db", "to": "server", "label": "User data", "type": "dashed"},
    {"from": "server", "to": "client", "label": "Access token", "type": "solid"}
  ]
}
```

Render:

```bash
svgraph render sequence.json --theme dark --output sequence.svg
```

## CLI Reference

```bash
# Render a diagram
svgraph render diagram.yaml --output out.svg --theme dark

# Validate without rendering
svgraph validate diagram.yaml --strict

# Show version
svgraph --version
```

**Flags:**

| Flag | Description |
|------|-------------|
| `--output, -o` | Output file path (default: stdout) |
| `--type, -t` | Diagram type: `flowchart`, `sequence` (auto-detected) |
| `--theme` | Theme: `default`, `dark`, `minimal` |
| `--width` | Diagram width in pixels |
| `--height` | Diagram height in pixels |

## Features

- **Flowcharts**: rect, diamond, circle, pill shapes with orthogonal edge routing
- **Sequence Diagrams**: participants, lifelines, solid/dashed/return messages
- **Themes**: default, dark, minimal -- easily extensible
- **Zero Runtime Deps** for JSON input (stdlib only)
- **Standards-Compliant SVG**: embeds directly in markdown and HTML

## Node Types (Flowchart)

| Type | Shape | Use Case |
|------|-------|----------|
| `rect` | Rectangle with rounded corners | Process, action |
| `diamond` | Diamond | Decision, condition |
| `circle` | Circle | Start, end point |
| `pill` | Rounded capsule | Terminator, result |

## Message Types (Sequence)

| Type | Line Style | Arrow | Use Case |
|------|-----------|-------|----------|
| `solid` | Solid | Filled | Synchronous call |
| `dashed` | Dashed | Filled | Asynchronous message |
| `return` | Dashed | Open | Return message |

## Development

```bash
# Setup
git clone https://github.com/izag8216/svgraph.git
cd svgraph
pip install -e ".[dev]"

# Run tests
pytest

# Run with coverage
pytest --cov=svgraph --cov-report=term-missing
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## License

MIT License. See [LICENSE](LICENSE) for details.

Third-party licenses: [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md)
