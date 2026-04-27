# Basic Examples

## Flowchart

```bash
svgraph render flowchart.yaml --output flowchart.svg
```

## Sequence Diagram

```bash
svgraph render sequence.json --theme dark --output sequence.svg
```

## Theme Comparison

```bash
svgraph render flowchart.yaml --theme default --output flow-default.svg
svgraph render flowchart.yaml --theme dark --output flow-dark.svg
svgraph render flowchart.yaml --theme minimal --output flow-minimal.svg
```
