"""Unit tests for parser module."""

import json

import pytest

from svgraph.parser import parse_input


class TestParseInput:
    def test_parse_json(self):
        raw = '{"type": "flowchart", "nodes": []}'
        result = parse_input(raw, "test.json")
        assert result["type"] == "flowchart"

    def test_parse_yaml(self):
        raw = "type: flowchart\nnodes:\n  - id: a"
        result = parse_input(raw, "test.yaml")
        assert result["type"] == "flowchart"
        assert result["nodes"][0]["id"] == "a"

    def test_parse_yml(self):
        raw = "type: sequence\nparticipants:\n  - id: x"
        result = parse_input(raw, "test.yml")
        assert result["type"] == "sequence"

    def test_parse_unknown_extension_tries_json_first(self):
        raw = '{"type": "flowchart"}'
        result = parse_input(raw, "test.txt")
        assert result["type"] == "flowchart"

    def test_parse_invalid_json(self):
        with pytest.raises(ValueError, match="JSON parse error"):
            parse_input("{bad json", "test.json")

    def test_parse_invalid_yaml(self):
        with pytest.raises(ValueError, match="YAML parse error"):
            parse_input("\t\t: bad", "test.yaml")

    def test_parse_empty_string(self):
        with pytest.raises(ValueError):
            parse_input("", "test.json")
