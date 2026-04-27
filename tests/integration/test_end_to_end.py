"""End-to-end tests for full rendering pipeline."""

from svgraph.diagrams.flowchart import FlowchartRenderer
from svgraph.diagrams.sequence import SequenceRenderer
from svgraph.parser import parse_input
from svgraph.themes import get_theme


class TestEndToEndFlowchart:
    def test_simple_flowchart(self):
        raw = """
type: flowchart
title: Test Flow
nodes:
  - id: a
    label: Start
  - id: b
    label: End
edges:
  - from: a
    to: b
"""
        data = parse_input(raw, "test.yaml")
        renderer = FlowchartRenderer(get_theme("default"))
        svg = renderer.render(data)

        assert '<?xml version=' in svg
        assert "<svg" in svg
        assert "Start" in svg
        assert "End" in svg
        assert "</svg>" in svg

    def test_flowchart_all_shapes(self):
        raw = """
type: flowchart
nodes:
  - id: a
    type: circle
    label: A
  - id: b
    type: rect
    label: B
  - id: c
    type: diamond
    label: C
  - id: d
    type: pill
    label: D
edges:
  - from: a
    to: b
  - from: b
    to: c
  - from: c
    to: d
"""
        data = parse_input(raw, "test.yaml")
        renderer = FlowchartRenderer(get_theme("dark"))
        svg = renderer.render(data)
        assert "circle" in svg
        assert "polygon" in svg
        assert "<rect" in svg


class TestEndToEndSequence:
    def test_simple_sequence(self):
        raw = """
{
  "type": "sequence",
  "title": "Test",
  "participants": [
    {"id": "a", "label": "Alice"},
    {"id": "b", "label": "Bob"}
  ],
  "messages": [
    {"from": "a", "to": "b", "label": "Hello", "type": "solid"}
  ]
}
"""
        data = parse_input(raw, "test.json")
        renderer = SequenceRenderer(get_theme("minimal"))
        svg = renderer.render(data)

        assert "<svg" in svg
        assert "Alice" in svg
        assert "Bob" in svg
        assert "Hello" in svg
        assert "</svg>" in svg

    def test_sequence_with_return(self):
        raw = """
{
  "type": "sequence",
  "participants": [{"id": "a", "label": "A"}],
  "messages": [
    {"from": "a", "to": "a", "label": "self", "type": "return"}
  ]
}
"""
        data = parse_input(raw, "test.json")
        renderer = SequenceRenderer(get_theme("default"))
        svg = renderer.render(data)
        assert "self" in svg
