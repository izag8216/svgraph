"""Input parsing for YAML and JSON diagram definitions."""

import json
from pathlib import Path
from typing import Any, Dict


class ValidationError(Exception):
    """Raised when input validation fails."""

    pass


def parse_input(raw: str, filename: str = "") -> Dict[str, Any]:
    """Parse a raw string as YAML or JSON based on file extension.

    Args:
        raw: The raw file content.
        filename: Original file name (used for format detection).

    Returns:
        Parsed dictionary.

    Raises:
        ValueError: If parsing fails.
    """
    suffix = Path(filename).suffix.lower()

    if suffix in (".yaml", ".yml"):
        try:
            import yaml

            return yaml.safe_load(raw)
        except ImportError as exc:
            raise ValueError(
                "PyYAML is required for YAML input. Install: pip install pyyaml"
            ) from exc
        except Exception as exc:
            raise ValueError(f"YAML parse error: {exc}") from exc
    elif suffix == ".json":
        try:
            return json.loads(raw)
        except json.JSONDecodeError as exc:
            raise ValueError(f"JSON parse error: {exc}") from exc
    else:
        # Try JSON first, then YAML
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            try:
                import yaml

                return yaml.safe_load(raw)
            except ImportError as exc:
                raise ValueError(
                    "PyYAML is required for YAML input. Install: pip install pyyaml"
                ) from exc
            except Exception as exc:
                raise ValueError(f"Parse error: {exc}") from exc
