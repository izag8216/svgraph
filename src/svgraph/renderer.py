"""Base SVG renderer using xml.etree."""

import xml.etree.ElementTree as ET
from typing import Optional

from svgraph.themes import Theme


SVG_NS = "http://www.w3.org/2000/svg"


class SVGRenderer:
    """Base class for SVG diagram renderers."""

    def __init__(self, theme: Theme, width: Optional[int] = None, height: Optional[int] = None):
        self.theme = theme
        self.width = width or 800
        self.height = height or 600

    def _create_root(self) -> ET.Element:
        """Create the root SVG element."""
        root = ET.Element("svg")
        root.set("xmlns", SVG_NS)
        root.set("width", str(self.width))
        root.set("height", str(self.height))
        root.set("viewBox", f"0 0 {self.width} {self.height}")
        root.set("font-family", self.theme.font_family)
        root.set("font-size", str(self.theme.font_size))
        return root

    def _add_background(self, root: ET.Element) -> None:
        """Add a background rect."""
        bg = ET.SubElement(root, "rect")
        bg.set("width", "100%")
        bg.set("height", "100%")
        bg.set("fill", self.theme.background)

    def _add_title(self, root: ET.Element, title: str, y: int = 30) -> None:
        """Add a title text element."""
        if not title:
            return
        text = ET.SubElement(root, "text")
        text.set("x", str(self.width // 2))
        text.set("y", str(y))
        text.set("text-anchor", "middle")
        text.set("font-size", str(self.theme.font_size_title))
        text.set("font-weight", "bold")
        text.set("fill", self.theme.text)
        text.text = title

    def _text_width_estimate(self, text: str) -> int:
        """Rough estimate of text width in pixels."""
        return max(len(text) * int(self.theme.font_size * 0.6), 40)

    def _text_height_estimate(self, lines: int = 1) -> int:
        """Rough estimate of text height in pixels."""
        return lines * int(self.theme.font_size * 1.4)

    def render(self, data: dict) -> str:
        """Render diagram data to SVG string. Must be implemented by subclasses."""
        raise NotImplementedError

    def _to_string(self, root: ET.Element) -> str:
        """Serialize ElementTree to SVG string with proper XML declaration."""
        ET.register_namespace("", SVG_NS)
        tree = ET.ElementTree(root)
        from io import BytesIO
        buf = BytesIO()
        tree.write(buf, encoding="utf-8", xml_declaration=True)
        return buf.getvalue().decode("utf-8")
