"""svgraph -- YAML/JSON to SVG Diagram Generator."""

__version__ = "0.1.0"
__author__ = "izag8216"
__license__ = "MIT"

from .parser import parse_input
from .renderer import SVGRenderer
from .themes import Theme, get_theme

__all__ = [
    "parse_input",
    "SVGRenderer",
    "Theme",
    "get_theme",
    "__version__",
]
