"""Sequence diagram layout and renderer."""

import xml.etree.ElementTree as ET
from typing import Optional

from svgraph.models import Message, Participant, SequenceDiagram
from svgraph.renderer import SVGRenderer
from svgraph.themes import Theme


class SequenceRenderer(SVGRenderer):
    """Renderer for sequence diagrams."""

    MARGIN_X = 60
    MARGIN_Y = 80
    PARTICIPANT_W = 140
    PARTICIPANT_H = 50
    PARTICIPANT_SPACING = 60
    MESSAGE_STEP_Y = 60
    LIFELINE_BOTTOM_PAD = 40

    def __init__(self, theme: Theme, width: Optional[int] = None, height: Optional[int] = None):
        super().__init__(theme, width, height)

    def render(self, data: dict) -> str:
        diagram = self._build_model(data)
        self._layout(diagram)
        return self._render_svg(diagram)

    def _build_model(self, data: dict) -> SequenceDiagram:
        diagram = SequenceDiagram(title=data.get("title", ""))

        for p in data.get("participants", []):
            diagram.participants.append(
                Participant(id=str(p["id"]), label=str(p.get("label", p["id"])))
            )

        for m in data.get("messages", []):
            diagram.messages.append(
                Message(
                    from_id=str(m["from"]),
                    to_id=str(m["to"]),
                    label=str(m.get("label", "")),
                    type=str(m.get("type", "solid")),
                )
            )

        return diagram

    def _layout(self, diagram: SequenceDiagram) -> None:
        """Layout participants horizontally, messages vertically."""
        if not diagram.participants:
            return

        # Participant positions
        x = self.MARGIN_X
        for p in diagram.participants:
            p.x = x
            x += self.PARTICIPANT_W + self.PARTICIPANT_SPACING

        # Calculate dimensions
        content_w = x - self.PARTICIPANT_SPACING + self.MARGIN_X
        content_h = (
            self.MARGIN_Y
            + self.PARTICIPANT_H
            + (len(diagram.messages) + 1) * self.MESSAGE_STEP_Y
            + self.LIFELINE_BOTTOM_PAD
        )

        self.width = max(self.width, content_w)
        self.height = max(self.height, content_h)

    def _render_svg(self, diagram: SequenceDiagram) -> str:
        root = self._create_root()
        self._add_background(root)
        self._add_title(root, diagram.title)

        # Alternating stripes
        self._render_stripes(root, diagram)

        # Lifelines
        for p in diagram.participants:
            self._render_lifeline(root, p)

        # Messages
        for i, msg in enumerate(diagram.messages):
            self._render_message(root, msg, diagram, i)

        # Participants (on top)
        for p in diagram.participants:
            self._render_participant(root, p)

        return self._to_string(root)

    def _render_stripes(self, root: ET.Element, diagram: SequenceDiagram) -> None:
        """Render alternating background stripes between participants."""
        if len(diagram.participants) < 2:
            return
        stripe_y = self.MARGIN_Y + self.PARTICIPANT_H + 10
        stripe_h = self.height - stripe_y - self.LIFELINE_BOTTOM_PAD // 2
        for i in range(len(diagram.participants)):
            if i % 2 == 0:
                p = diagram.participants[i]
                next_x = (
                    diagram.participants[i + 1].x
                    if i + 1 < len(diagram.participants)
                    else p.x + self.PARTICIPANT_W + self.PARTICIPANT_SPACING
                )
                rect = ET.SubElement(root, "rect")
                rect.set("x", str(p.x))
                rect.set("y", str(stripe_y))
                rect.set("width", str(next_x - p.x))
                rect.set("height", str(stripe_h))
                rect.set("fill", self.theme.stripe_color)

    def _render_participant(self, root: ET.Element, p: Participant) -> None:
        y = self.MARGIN_Y
        rect = ET.SubElement(root, "rect")
        rect.set("x", str(p.x))
        rect.set("y", str(y))
        rect.set("width", str(self.PARTICIPANT_W))
        rect.set("height", str(self.PARTICIPANT_H))
        rect.set("rx", "6")
        rect.set("fill", self.theme.participant_fill)
        rect.set("stroke", self.theme.participant_stroke)
        rect.set("stroke-width", "2")

        text = ET.SubElement(root, "text")
        text.set("x", str(p.x + self.PARTICIPANT_W // 2))
        text.set("y", str(y + self.PARTICIPANT_H // 2 + 5))
        text.set("text-anchor", "middle")
        text.set("fill", self.theme.text)
        text.set("font-size", str(self.theme.font_size))
        text.set("font-weight", "bold")
        text.text = p.label

    def _render_lifeline(self, root: ET.Element, p: Participant) -> None:
        x = p.x + self.PARTICIPANT_W // 2
        y1 = self.MARGIN_Y + self.PARTICIPANT_H
        y2 = self.height - self.LIFELINE_BOTTOM_PAD

        line = ET.SubElement(root, "line")
        line.set("x1", str(x))
        line.set("y1", str(y1))
        line.set("x2", str(x))
        line.set("y2", str(y2))
        line.set("stroke", self.theme.lifeline_color)
        line.set("stroke-width", "1")
        line.set("stroke-dasharray", "5,3")

    def _render_message(self, root: ET.Element, msg: Message, diagram: SequenceDiagram, index: int) -> None:
        from_p = next((p for p in diagram.participants if p.id == msg.from_id), None)
        to_p = next((p for p in diagram.participants if p.id == msg.to_id), None)
        if not from_p or not to_p:
            return

        y = self.MARGIN_Y + self.PARTICIPANT_H + (index + 1) * self.MESSAGE_STEP_Y
        x1 = from_p.x + self.PARTICIPANT_W // 2
        x2 = to_p.x + self.PARTICIPANT_W // 2

        # Self-message (loop)
        if from_p.id == to_p.id:
            self._render_self_message(root, from_p, y, msg)
            return

        # Line style
        stroke_dash = "5,3" if msg.type in ("dashed", "return") else "none"

        line = ET.SubElement(root, "line")
        line.set("x1", str(x1))
        line.set("y1", str(y))
        line.set("x2", str(x2))
        line.set("y2", str(y))
        line.set("stroke", self.theme.message_color)
        line.set("stroke-width", "2")
        if stroke_dash != "none":
            line.set("stroke-dasharray", stroke_dash)

        # Arrowhead
        marker_id = f"arrow-{msg.type}"
        self._ensure_arrow_marker(root, marker_id, msg.type)
        line.set("marker-end", f"url(#{marker_id})")

        # Label
        mid_x = (x1 + x2) // 2
        text = ET.SubElement(root, "text")
        text.set("x", str(mid_x))
        text.set("y", str(y - 6))
        text.set("text-anchor", "middle")
        text.set("fill", self.theme.text)
        text.set("font-size", str(self.theme.font_size))
        text.text = msg.label

    def _render_self_message(self, root: ET.Element, p: Participant, y: int, msg: Message) -> None:
        x = p.x + self.PARTICIPANT_W // 2
        offset = 30

        # Rectangular loop
        path = ET.SubElement(root, "path")
        path_d = f"M {x} {y - 15} L {x + offset} {y - 15} L {x + offset} {y + 15} L {x + 5} {y + 15}"
        path.set("d", path_d)
        path.set("fill", "none")
        path.set("stroke", self.theme.message_color)
        path.set("stroke-width", "2")

        marker_id = f"arrow-{msg.type}"
        self._ensure_arrow_marker(root, marker_id, msg.type)
        path.set("marker-end", f"url(#{marker_id})")

        # Label
        text = ET.SubElement(root, "text")
        text.set("x", str(x + offset // 2))
        text.set("y", str(y - 20))
        text.set("text-anchor", "middle")
        text.set("fill", self.theme.text)
        text.set("font-size", str(self.theme.font_size_small))
        text.text = msg.label

    def _ensure_arrow_marker(self, root: ET.Element, marker_id: str, msg_type: str) -> None:
        """Ensure arrow marker is defined in defs."""
        ns = "{http://www.w3.org/2000/svg}"
        existing = root.find(f".//{ns}marker[@id='{marker_id}']")
        if existing is not None:
            return

        defs = root.find(f"{ns}defs")
        if defs is None:
            defs = ET.SubElement(root, "defs")

        marker = ET.SubElement(defs, "marker")
        marker.set("id", marker_id)
        marker.set("markerWidth", "10")
        marker.set("markerHeight", "7")
        marker.set("refX", "9")
        marker.set("refY", "3.5")
        marker.set("orient", "auto")

        if msg_type == "return":
            # Open arrow
            poly = ET.SubElement(marker, "polyline")
            poly.set("points", "0 0, 10 3.5, 0 7")
            poly.set("fill", "none")
            poly.set("stroke", self.theme.arrow_fill)
            poly.set("stroke-width", "1.5")
        else:
            # Filled arrow
            poly = ET.SubElement(marker, "polygon")
            poly.set("points", "0 0, 10 3.5, 0 7")
            poly.set("fill", self.theme.arrow_fill)
