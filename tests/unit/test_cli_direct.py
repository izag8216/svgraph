"""Unit tests for CLI module (direct import)."""

import sys
from io import StringIO
from pathlib import Path

import pytest

from svgraph.cli import main

FIXTURES = Path(__file__).parent.parent / "fixtures"


class TestCLIMain:
    def test_render_flowchart(self, tmp_path, monkeypatch):
        out = tmp_path / "out.svg"
        monkeypatch.setattr(
            sys, "argv", [
                "svgraph", "render",
                str(FIXTURES / "simple_flowchart.yaml"),
                "--output", str(out),
            ]
        )
        code = main()
        assert code == 0
        assert out.exists()
        assert "<svg" in out.read_text()

    def test_render_sequence(self, tmp_path, monkeypatch):
        out = tmp_path / "out.svg"
        monkeypatch.setattr(
            sys, "argv", [
                "svgraph", "render",
                str(FIXTURES / "sequence_diagram.json"),
                "--output", str(out),
                "--theme", "dark",
            ]
        )
        code = main()
        assert code == 0
        assert "<svg" in out.read_text()

    def test_render_file_not_found(self, monkeypatch, capsys):
        monkeypatch.setattr(sys, "argv", ["svgraph", "render", "noexist.yaml"])
        code = main()
        assert code == 2
        captured = capsys.readouterr()
        assert "File not found" in captured.err

    def test_validate_ok(self, monkeypatch, capsys):
        monkeypatch.setattr(
            sys, "argv", ["svgraph", "validate", str(FIXTURES / "simple_flowchart.yaml")]
        )
        code = main()
        assert code == 0
        captured = capsys.readouterr()
        assert "Validation passed" in captured.out

    def test_validate_missing_type(self, tmp_path, monkeypatch, capsys):
        bad = tmp_path / "bad.yaml"
        bad.write_text("nodes: []")
        monkeypatch.setattr(sys, "argv", ["svgraph", "validate", str(bad)])
        code = main()
        assert code == 4
        captured = capsys.readouterr()
        assert "Missing required field" in captured.err

    def test_validate_unsupported_type(self, tmp_path, monkeypatch, capsys):
        bad = tmp_path / "bad.yaml"
        bad.write_text("type: unknown\nnodes: []")
        monkeypatch.setattr(sys, "argv", ["svgraph", "validate", str(bad)])
        code = main()
        assert code == 5
        captured = capsys.readouterr()
        assert "Unsupported diagram type" in captured.err

    def test_version(self, monkeypatch, capsys):
        monkeypatch.setattr(sys, "argv", ["svgraph", "--version"])
        with pytest.raises(SystemExit) as exc_info:
            main()
        assert exc_info.value.code == 0

    def test_help(self, monkeypatch, capsys):
        monkeypatch.setattr(sys, "argv", ["svgraph", "--help"])
        with pytest.raises(SystemExit) as exc_info:
            main()
        assert exc_info.value.code == 0
