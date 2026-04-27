"""Integration tests for CLI commands."""

import subprocess
import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).parent.parent.parent
SRC_PATH = PROJECT_ROOT / "src"
FIXTURES = PROJECT_ROOT / "tests" / "fixtures"


class TestCLIRender:
    def _run(self, args):
        env = {"PYTHONPATH": str(SRC_PATH)}
        cmd = [sys.executable, "-m", "svgraph"] + args
        return subprocess.run(
            cmd,
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
            env={**env, "PATH": subprocess.os.environ.get("PATH", "")},
        )

    def test_render_flowchart_yaml(self, tmp_path):
        out = tmp_path / "out.svg"
        result = self._run([
            "render",
            str(FIXTURES / "simple_flowchart.yaml"),
            "--output", str(out),
        ])
        assert result.returncode == 0
        assert out.exists()
        content = out.read_text()
        assert "<svg" in content
        assert "Start" in content

    def test_render_sequence_json(self, tmp_path):
        out = tmp_path / "out.svg"
        result = self._run([
            "render",
            str(FIXTURES / "sequence_diagram.json"),
            "--output", str(out),
            "--theme", "dark",
        ])
        assert result.returncode == 0
        content = out.read_text()
        assert "<svg" in content
        assert "Client App" in content

    def test_render_to_stdout(self):
        result = self._run([
            "render",
            str(FIXTURES / "simple_flowchart.yaml"),
        ])
        assert result.returncode == 0
        assert "<svg" in result.stdout

    def test_render_file_not_found(self):
        result = self._run(["render", "nonexistent.yaml"])
        assert result.returncode == 2
        assert "File not found" in result.stderr

    def test_render_unsupported_type(self):
        bad = FIXTURES / "simple_flowchart.yaml"
        result = self._run(["render", str(bad), "--type", "unknown"])
        # argparse rejects unknown choices
        assert result.returncode != 0

    def test_version(self):
        result = self._run(["--version"])
        assert result.returncode == 0
        assert "svgraph" in result.stdout


class TestCLIValidate:
    def _run(self, args):
        env = {"PYTHONPATH": str(SRC_PATH)}
        cmd = [sys.executable, "-m", "svgraph"] + args
        return subprocess.run(
            cmd,
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
            env={**env, "PATH": subprocess.os.environ.get("PATH", "")},
        )

    def test_validate_ok(self):
        result = self._run(["validate", str(FIXTURES / "simple_flowchart.yaml")])
        assert result.returncode == 0
        assert "Validation passed" in result.stdout

    def test_validate_file_not_found(self):
        result = self._run(["validate", "missing.json"])
        assert result.returncode == 2

    def test_validate_missing_type(self, tmp_path):
        bad = tmp_path / "bad.yaml"
        bad.write_text("nodes: []")
        result = self._run(["validate", str(bad)])
        assert result.returncode == 4
        assert "Missing required field" in result.stderr
