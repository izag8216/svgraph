# svgraph -- YAML/JSON to SVG Diagram Generator

## Problem Statement

Diagram-as-code tools like Mermaid and PlantUML require browser rendering or Java runtimes, creating deployment friction for CI pipelines and offline documentation workflows. Teams that already use YAML/JSON for configuration want diagrams that render purely from structured data without a separate rendering engine. Existing Python solutions either focus on cloud architecture diagrams (Mingrammer diagrams) or require heavy dependencies. There is no lightweight, zero-dependency-except-stdlib Python CLI that generates clean flowcharts and sequence diagrams from YAML/JSON to publication-ready SVG.

## Solution Overview

**svgraph** is a Python CLI tool that reads YAML or JSON diagram definitions and produces clean, publication-ready SVG output using only Python's standard library (`xml.etree` + `json`). PyYAML is the only external dependency for YAML support. It supports flowcharts and sequence diagrams with automatic layout, orthogonal edge routing, and configurable themes. Output is standards-compliant SVG that embeds directly in markdown or HTML without any runtime rendering engine.

**Key differentiators:**
- Zero runtime dependencies for JSON input (stdlib only)
- Single lightweight dependency for YAML input (PyYAML)
- Pure Python -- works in CI, offline, air-gapped environments
- Publication-ready SVG output with proper fonts and styling
- CLI-first with intuitive commands

## Architecture

### System Diagram

```
Input (YAML/JSON) -> Parser -> Diagram Model -> Layout Engine -> SVG Renderer -> Output (.svg)
                                    ^
                              Theme Config
```

### Directory Structure

```
svgraph/
|-- src/
|   |-- svgraph/
|   |   |-- __init__.py          # Version, public API
|   |   |-- __main__.py          # Entry point for python -m svgraph
|   |   |-- cli.py               # argparse CLI interface
|   |   |-- parser.py            # YAML/JSON -> internal dict
|   |   |-- models.py            # Diagram dataclasses (Node, Edge, Message)
|   |   |-- layout.py            # Automatic layout engine (grid-based + directed)
|   |   |-- renderer.py          # SVG generation via xml.etree
|   |   |-- themes.py            # Theme definitions (default, dark, minimal)
|   |   |-- diagrams/            # Diagram type implementations
|   |   |   |-- __init__.py
|   |   |   |-- flowchart.py     # Flowchart layout + render logic
|   |   |   |-- sequence.py      # Sequence diagram layout + render logic
|-- tests/
|   |-- unit/
|   |   |-- test_parser.py
|   |   |-- test_models.py
|   |   |-- test_layout.py
|   |   |-- test_renderer.py
|   |-- integration/
|   |   |-- test_cli.py
|   |   |-- test_end_to_end.py
|   |-- fixtures/
|   |   |-- simple_flowchart.yaml
|   |   |-- complex_flowchart.yaml
|   |   |-- sequence_diagram.json
|-- examples/
|   |-- basic/
|   |   |-- flowchart.yaml
|   |   |-- sequence.json
|   |   |-- README.md
|-- docs/
|   |-- usage.md
|   |-- api.md
|-- assets/
|   |-- header.svg               # Hand-crafted SVG header for README
|-- .github/
|   |-- workflows/
|   |   |-- ci.yml
|   |-- ISSUE_TEMPLATE/
|   |-- PULL_REQUEST_TEMPLATE.md
|-- README.md
|-- README.ja.md
|-- CONTRIBUTING.md
|-- CHANGELOG.md
|-- LICENSE
|-- THIRD_PARTY_LICENSES.md
|-- pyproject.toml
|-- .gitignore
```

### Technology Choices

| Component | Choice | Rationale |
|-----------|--------|-----------|
| Language | Python 3.9+ | Wide availability, stdlib XML support, target user base |
| XML Builder | `xml.etree.ElementTree` | Stdlib, sufficient for SVG generation, no external deps |
| YAML Parser | `PyYAML` | De-facto standard, MIT licensed, minimal dependency |
| CLI Framework | `argparse` | Stdlib, no external dependency, sufficient for simple CLI |
| Testing | `pytest` | Industry standard, parametrized tests, fixtures |
| Packaging | `setuptools` + `pyproject.toml` | PEP 518 compliant, pip-installable |
| License | MIT | Permissive, OSS-friendly, no GPL/AGPL conflicts |

## Feature Specifications

### F1: YAML/JSON Input Parsing

**Description:** Read diagram definitions from YAML or JSON files and validate basic structure.

**Acceptance Criteria:**
- [ ] AC1: Accepts `.yaml`, `.yml`, and `.json` file extensions with auto-detection
- [ ] AC2: Produces clear error messages for malformed input (line numbers where possible)
- [ ] AC3: Validates required fields (`type`, `nodes` for flowcharts; `participants`, `messages` for sequences)
- [ ] AC4: Supports `svgraph validate` command for dry-run validation

**CLI Interface:**
```bash
svgraph render diagram.yaml --output out.svg
svgraph render diagram.json --type flowchart --theme dark
svgraph validate diagram.yaml --strict
```

**Error Handling:**
- File not found: exit code 2, stderr message
- Invalid YAML/JSON: exit code 3, show parser error with context
- Missing required fields: exit code 4, list missing fields
- Unsupported diagram type: exit code 5, suggest supported types

### F2: Flowchart Diagrams

**Description:** Render flowcharts with nodes (shapes) and edges (connections) from structured input.

**Acceptance Criteria:**
- [ ] AC1: Supports node types: `rect` (process), `diamond` (decision), `circle` (start/end), `pill` (terminator)
- [ ] AC2: Auto-assigns node positions using grid-based layout algorithm
- [ ] AC3: Routes edges with orthogonal lines (Manhattan routing)
- [ ] AC4: Renders edge labels when specified
- [ ] AC5: Handles disconnected subgraphs gracefully

**Input Schema (YAML example):**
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
    label: Yes
  - from: check
    to: error
    label: No
```

### F3: Sequence Diagrams

**Description:** Render sequence diagrams with participants, messages, and lifelines.

**Acceptance Criteria:**
- [ ] AC1: Supports any number of participants with auto-width sizing
- [ ] AC2: Renders messages as horizontal arrows between lifelines
- [ ] AC3: Supports message types: `solid` (sync), `dashed` (async), `return` (dashed with open arrow)
- [ ] AC4: Auto-calculates diagram height based on message count
- [ ] AC5: Alternating background stripes for readability

**Input Schema (JSON example):**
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

### F4: Theming System

**Description:** Configurable visual themes for SVG output.

**Acceptance Criteria:**
- [ ] AC1: Built-in themes: `default`, `dark`, `minimal`
- [ ] AC2: Theme affects: background color, node fill/stroke, text color, edge color, font family
- [ ] AC3: `--theme` CLI flag selects theme
- [ ] AC4: Theme values are centralized in `themes.py` for easy extension

### F5: CLI Interface

**Description:** Intuitive command-line interface with help and error handling.

**Acceptance Criteria:**
- [ ] AC1: `svgraph render <file>` -- primary command with `--output`, `--type`, `--theme`, `--width`, `--height` flags
- [ ] AC2: `svgraph validate <file>` -- validation without rendering
- [ ] AC3: `svgraph --version` shows version
- [ ] AC4: `svgraph --help` shows all commands with examples
- [ ] AC5: Exit codes are documented and consistent

## Testing Strategy

| Layer | Framework | Coverage Target |
|-------|-----------|-----------------|
| Unit | pytest | 80%+ |
| Integration | pytest + subprocess | Key CLI commands |

**Test Plan:**
- `test_parser.py`: Valid/invalid YAML/JSON, edge cases (empty files, unicode, large files)
- `test_models.py`: Dataclass construction, validation, serialization round-trip
- `test_layout.py`: Layout engine correctness, collision avoidance, sizing calculations
- `test_renderer.py`: SVG output validation, XML well-formedness, expected elements present
- `test_cli.py`: Command parsing, exit codes, file I/O, argument combinations
- `test_end_to_end.py`: Full pipeline from sample inputs to SVG output, visual assertions via element counts

**Fixture Strategy:**
- `fixtures/simple_flowchart.yaml` -- minimal valid flowchart
- `fixtures/complex_flowchart.yaml` -- nested branches, edge labels
- `fixtures/sequence_diagram.json` -- typical sequence diagram
- `fixtures/invalid_*.yaml/json` -- deliberately broken inputs for error testing

## CI/CD Pipeline

```yaml
# .github/workflows/ci.yml
name: CI
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.9", "3.10", "3.11", "3.12"]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
      - run: pip install -e ".[dev]"
      - run: pytest --cov=svgraph --cov-report=xml --cov-fail-under=80
      - run: python -m build
```

## Milestones

| Milestone | Description | Done Criteria | Effort | Risk |
|-----------|-------------|---------------|--------|------|
| M1 | Project scaffold + parser | `pytest` passes for parser tests, CLI skeleton works | S | Low |
| M2 | Flowchart layout + render | Sample flowchart produces valid SVG with correct elements | M | Medium |
| M3 | Sequence diagram layout + render | Sample sequence diagram produces valid SVG with correct elements | M | Medium |
| M4 | Theme system + CLI polish | All 3 themes render correctly, CLI has full flag support, validation command works | S | Low |
| M5 | Docs + tests + packaging | README complete, 80%+ coverage, `python -m build` succeeds, examples runnable | M | Low |

## Risks & Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| Layout algorithm produces poor results for complex diagrams | Medium | Start with grid-based layout, document limitations, accept community PRs for graphviz integration |
| SVG output incompatible with certain viewers | Low | Stick to SVG 1.1 basic profile, test in browsers + Inkscape + GitHub markdown |
| Context exhaustion during implementation | High | Milestones are independently testable; HANDOFF after M2 or M3 if needed |

## Out of Scope

The following are intentionally excluded from the MVP to maintain focus and scope:

- Class diagrams (can be added in v0.2)
- Custom node shapes beyond the 4 built-in types
- Interactive/web-based editor
- Real-time rendering/watch mode
- Graphviz/DOT import/export
- PNG/PDF rasterization (SVG is the sole output format)
- Collaboration/multiplayer features

## Dependency License Audit

| Dependency | License | Usage | Conflict? |
|------------|---------|-------|-----------|
| PyYAML | MIT | YAML parsing | None |
| pytest | MIT | Testing (dev only) | None |
| pytest-cov | MIT | Coverage (dev only) | None |
| build | MIT | Packaging (dev only) | None |

**All runtime dependencies are MIT-licensed or Python stdlib. No GPL/AGPL dependencies. Safe for MIT-licensed distribution.**
