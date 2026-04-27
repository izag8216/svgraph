"""svgraph command-line interface."""

import argparse
import sys
from pathlib import Path
from typing import Optional

from svgraph import __version__
from svgraph.parser import parse_input, ValidationError
from svgraph.diagrams.flowchart import FlowchartRenderer
from svgraph.diagrams.sequence import SequenceRenderer
from svgraph.themes import get_theme


EXIT_OK = 0
EXIT_FILE_NOT_FOUND = 2
EXIT_PARSE_ERROR = 3
EXIT_VALIDATION_ERROR = 4
EXIT_UNSUPPORTED_TYPE = 5
EXIT_RENDER_ERROR = 6


def _create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="svgraph",
        description="YAML/JSON to SVG Diagram Generator -- Flowcharts & Sequence Diagrams",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
examples:
  svgraph render diagram.yaml --output out.svg
  svgraph render diagram.json --type flowchart --theme dark
  svgraph validate diagram.yaml --strict
        """,
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # render command
    render_parser = subparsers.add_parser(
        "render",
        help="Render a diagram definition to SVG",
    )
    render_parser.add_argument(
        "file",
        type=str,
        help="Input YAML or JSON file path",
    )
    render_parser.add_argument(
        "--output", "-o",
        type=str,
        default="-",
        help="Output SVG file path (default: stdout)",
    )
    render_parser.add_argument(
        "--type", "-t",
        type=str,
        choices=["flowchart", "sequence"],
        help="Diagram type (auto-detected from input if omitted)",
    )
    render_parser.add_argument(
        "--theme",
        type=str,
        default="default",
        choices=["default", "dark", "minimal"],
        help="Visual theme (default: default)",
    )
    render_parser.add_argument(
        "--width",
        type=int,
        help="Diagram width in pixels (default: auto)",
    )
    render_parser.add_argument(
        "--height",
        type=int,
        help="Diagram height in pixels (default: auto)",
    )

    # validate command
    validate_parser = subparsers.add_parser(
        "validate",
        help="Validate a diagram definition without rendering",
    )
    validate_parser.add_argument(
        "file",
        type=str,
        help="Input YAML or JSON file path",
    )
    validate_parser.add_argument(
        "--strict",
        action="store_true",
        help="Enable strict validation (warn on unknown fields)",
    )

    return parser


def _read_file(path: str) -> str:
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {path}")
    return file_path.read_text(encoding="utf-8")


def _write_output(path: str, content: str) -> None:
    if path == "-":
        sys.stdout.write(content)
    else:
        Path(path).write_text(content, encoding="utf-8")


def _render(args: argparse.Namespace) -> int:
    try:
        raw = _read_file(args.file)
    except FileNotFoundError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return EXIT_FILE_NOT_FOUND

    try:
        data = parse_input(raw, args.file)
    except Exception as exc:
        print(f"Error: Failed to parse input: {exc}", file=sys.stderr)
        return EXIT_PARSE_ERROR

    diagram_type = args.type or data.get("type")
    if not diagram_type:
        print("Error: Diagram type not specified and not found in input.", file=sys.stderr)
        return EXIT_VALIDATION_ERROR

    theme = get_theme(args.theme)

    try:
        if diagram_type == "flowchart":
            renderer = FlowchartRenderer(theme, width=args.width, height=args.height)
        elif diagram_type == "sequence":
            renderer = SequenceRenderer(theme, width=args.width, height=args.height)
        else:
            print(
                f"Error: Unsupported diagram type: '{diagram_type}'. "
                "Supported: flowchart, sequence",
                file=sys.stderr,
            )
            return EXIT_UNSUPPORTED_TYPE

        svg = renderer.render(data)
    except ValidationError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return EXIT_VALIDATION_ERROR
    except Exception as exc:
        print(f"Error: Rendering failed: {exc}", file=sys.stderr)
        return EXIT_RENDER_ERROR

    _write_output(args.output, svg)
    return EXIT_OK


def _validate(args: argparse.Namespace) -> int:
    try:
        raw = _read_file(args.file)
    except FileNotFoundError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return EXIT_FILE_NOT_FOUND

    try:
        data = parse_input(raw, args.file)
    except Exception as exc:
        print(f"Error: Failed to parse input: {exc}", file=sys.stderr)
        return EXIT_PARSE_ERROR

    diagram_type = data.get("type")
    if not diagram_type:
        print("Error: Missing required field: 'type'", file=sys.stderr)
        return EXIT_VALIDATION_ERROR

    if diagram_type not in ("flowchart", "sequence"):
        print(
            f"Error: Unsupported diagram type: '{diagram_type}'. Supported: flowchart, sequence",
            file=sys.stderr,
        )
        return EXIT_UNSUPPORTED_TYPE

    if diagram_type == "flowchart":
        required = ["nodes"]
        missing = [f for f in required if f not in data]
        if missing:
            print(f"Error: Missing required fields: {', '.join(missing)}", file=sys.stderr)
            return EXIT_VALIDATION_ERROR
    elif diagram_type == "sequence":
        required = ["participants", "messages"]
        missing = [f for f in required if f not in data]
        if missing:
            print(f"Error: Missing required fields: {', '.join(missing)}", file=sys.stderr)
            return EXIT_VALIDATION_ERROR

    print("Validation passed.")
    return EXIT_OK


def main(argv: Optional[list] = None) -> int:
    parser = _create_parser()
    args = parser.parse_args(argv)

    if args.command == "render":
        return _render(args)
    elif args.command == "validate":
        return _validate(args)

    return EXIT_OK
