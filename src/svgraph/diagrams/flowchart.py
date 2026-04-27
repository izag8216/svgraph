"""Flowchart diagram layout and renderer."""

import xml.etree.ElementTree as ET
from typing import Dict, List, Optional, Tuple

from svgraph.models import Edge, FlowchartDiagram, Node
from svgraph.renderer import SVGRenderer
from svgraph.themes import Theme


class FlowchartRenderer(SVGRenderer):
    """Renderer for flowchart diagrams."""

    # Layout constants
    MARGIN_X = 60
    MARGIN_Y = 80
    NODE_SPACING_X = 80
    NODE_SPACING_Y = 80
    DEFAULT_NODE_W = 140
    DEFAULT_NODE_H = 60
    DIAMOND_SIZE = 100
    CIRCLE_R = 40
    PILL_H = 50

    def __init__(self, theme: Theme, width: Optional[int] = None, height: Optional[int] = None):
        super().__init__(theme, width, height)

    def render(self, data: dict) -> str:
        diagram = self._build_model(data)
        self._layout(diagram)
        return self._render_svg(diagram)

    def _build_model(self, data: dict) -> FlowchartDiagram:
        diagram = FlowchartDiagram(title=data.get("title", ""))

        for n in data.get("nodes", []):
            node = Node(
                id=str(n["id"]),
                label=str(n.get("label", n["id"])),
                type=str(n.get("type", "rect")),
            )
            # Size based on type
            if node.type == "diamond":
                node.width = self.DIAMOND_SIZE
                node.height = self.DIAMOND_SIZE
            elif node.type == "circle":
                node.width = self.CIRCLE_R * 2
                node.height = self.CIRCLE_R * 2
            elif node.type == "pill":
                node.width = max(self.DEFAULT_NODE_W, self._text_width_estimate(node.label) + 40)
                node.height = self.PILL_H
            else:  # rect
                node.width = max(self.DEFAULT_NODE_W, self._text_width_estimate(node.label) + 40)
                node.height = self.DEFAULT_NODE_H
            diagram.nodes.append(node)

        for e in data.get("edges", []):
            diagram.edges.append(
                Edge(
                    from_id=str(e["from"]),
                    to_id=str(e["to"]),
                    label=str(e.get("label", "")),
                )
            )

        return diagram

    def _layout(self, diagram: FlowchartDiagram) -> None:
        """Simple grid-based layout. Places nodes in rows."""
        if not diagram.nodes:
            return

        # Build adjacency
        children: Dict[str, List[str]] = {n.id: [] for n in diagram.nodes}
        parents: Dict[str, List[str]] = {n.id: [] for n in diagram.nodes}
        for edge in diagram.edges:
            if edge.from_id in children:
                children[edge.from_id].append(edge.to_id)
            if edge.to_id in parents:
                parents[edge.to_id].append(edge.from_id)

        # Topological layering (simple BFS from roots)
        levels: Dict[str, int] = {}
        roots = [n.id for n in diagram.nodes if not parents[n.id]]
        if not roots:
            roots = [diagram.nodes[0].id]

        queue = list(roots)
        for r in roots:
            levels[r] = 0

        while queue:
            current = queue.pop(0)
            for child in children.get(current, []):
                new_level = levels[current] + 1
                if child not in levels or levels[child] < new_level:
                    levels[child] = new_level
                    queue.append(child)

        # Assign missing nodes to level 0
        for node in diagram.nodes:
            if node.id not in levels:
                levels[node.id] = 0

        # Group by level
        level_groups: Dict[int, List[Node]] = {}
        for node in diagram.nodes:
            lvl = levels[node.id]
            level_groups.setdefault(lvl, []).append(node)

        # Calculate positions
        max_width = 0
        max_height = 0
        y = self.MARGIN_Y + (30 if diagram.title else 0)

        for lvl in sorted(level_groups.keys()):
            nodes = level_groups[lvl]
            total_w = sum(n.width for n in nodes) + self.NODE_SPACING_X * (len(nodes) - 1)
            start_x = self.MARGIN_X
            x = start_x

            for node in nodes:
                node.x = x
                node.y = y
                x += node.width + self.NODE_SPACING_X

            max_width = max(max_width, x - self.NODE_SPACING_X + self.MARGIN_X)
            y += max(n.height for n in nodes) + self.NODE_SPACING_Y

        max_height = y
        self.width = max(self.width, max_width)
        self.height = max(self.height, max_height + self.MARGIN_Y)

    def _render_svg(self, diagram: FlowchartDiagram) -> str:
        root = self._create_root()
        self._add_background(root)
        self._add_title(root, diagram.title)

        # Render edges first (behind nodes)
        for edge in diagram.edges:
            self._render_edge(root, edge, diagram)

        # Render nodes
        for node in diagram.nodes:
            self._render_node(root, node)

        return self._to_string(root)

    def _render_node(self, root: ET.Element, node: Node) -> None:
        cx = node.x + node.width // 2
        cy = node.y + node.height // 2

        if node.type == "rect":
            rect = ET.SubElement(root, "rect")
            rect.set("x", str(node.x))
            rect.set("y", str(node.y))
            rect.set("width", str(node.width))
            rect.set("height", str(node.height))
            rect.set("rx", "4")
            rect.set("fill", self.theme.node_fill)
            rect.set("stroke", self.theme.node_stroke)
            rect.set("stroke-width", "2")
        elif node.type == "pill":
            rect = ET.SubElement(root, "rect")
            rect.set("x", str(node.x))
            rect.set("y", str(node.y))
            rect.set("width", str(node.width))
            rect.set("height", str(node.height))
            rect.set("rx", str(node.height // 2))
            rect.set("fill", self.theme.node_fill_alt)
            rect.set("stroke", self.theme.node_stroke)
            rect.set("stroke-width", "2")
        elif node.type == "diamond":
            pts = [
                (cx, node.y),
                (node.x + node.width, cy),
                (cx, node.y + node.height),
                (node.x, cy),
            ]
            poly = ET.SubElement(root, "polygon")
            poly.set("points", " ".join(f"{x},{y}" for x, y in pts))
            poly.set("fill", self.theme.node_fill_alt)
            poly.set("stroke", self.theme.node_stroke)
            poly.set("stroke-width", "2")
        elif node.type == "circle":
            r = node.width // 2
            circle = ET.SubElement(root, "circle")
            circle.set("cx", str(cx))
            circle.set("cy", str(cy))
            circle.set("r", str(r))
            circle.set("fill", self.theme.node_fill)
            circle.set("stroke", self.theme.node_stroke)
            circle.set("stroke-width", "2")

        # Label
        text = ET.SubElement(root, "text")
        text.set("x", str(cx))
        text.set("y", str(cy + 5))
        text.set("text-anchor", "middle")
        text.set("fill", self.theme.text)
        text.set("font-size", str(self.theme.font_size))
        text.text = node.label

    def _render_edge(self, root: ET.Element, edge: Edge, diagram: FlowchartDiagram) -> None:
        from_node = next((n for n in diagram.nodes if n.id == edge.from_id), None)
        to_node = next((n for n in diagram.nodes if n.id == edge.to_id), None)
        if not from_node or not to_node:
            return

        # Determine connection points
        x1, y1 = self._edge_start(from_node, to_node)
        x2, y2 = self._edge_end(from_node, to_node)

        # Simple Manhattan routing: go down then across
        if abs(y2 - y1) > abs(x2 - x1):
            # Vertical dominant
            mid_y = (y1 + y2) // 2
            path_d = f"M {x1} {y1} L {x1} {mid_y} L {x2} {mid_y} L {x2} {y2}"
        else:
            # Horizontal dominant
            mid_x = (x1 + x2) // 2
            path_d = f"M {x1} {y1} L {mid_x} {y1} L {mid_x} {y2} L {x2} {y2}"

        path = ET.SubElement(root, "path")
        path.set("d", path_d)
        path.set("fill", "none")
        path.set("stroke", self.theme.edge_color)
        path.set("stroke-width", "2")
        path.set("marker-end", "url(#arrowhead)")

        # Arrowhead marker (define once)
        if not root.find(".//{http://www.w3.org/2000/svg}marker[@id='arrowhead']"):
            defs = ET.SubElement(root, "defs")
            marker = ET.SubElement(defs, "marker")
            marker.set("id", "arrowhead")
            marker.set("markerWidth", "10")
            marker.set("markerHeight", "7")
            marker.set("refX", "9")
            marker.set("refY", "3.5")
            marker.set("orient", "auto")
            poly = ET.SubElement(marker, "polygon")
            poly.set("points", "0 0, 10 3.5, 0 7")
            poly.set("fill", self.theme.edge_color)

        # Edge label
        if edge.label:
            mid_x = (x1 + x2) // 2
            mid_y = (y1 + y2) // 2
            # Background for label
            lw = self._text_width_estimate(edge.label) + 8
            lh = self.theme.font_size_small + 6
            rect = ET.SubElement(root, "rect")
            rect.set("x", str(mid_x - lw // 2))
            rect.set("y", str(mid_y - lh // 2 - 2))
            rect.set("width", str(lw))
            rect.set("height", str(lh))
            rect.set("fill", self.theme.edge_label_bg)
            rect.set("rx", "3")

            text = ET.SubElement(root, "text")
            text.set("x", str(mid_x))
            text.set("y", str(mid_y + 3))
            text.set("text-anchor", "middle")
            text.set("fill", self.theme.text_secondary)
            text.set("font-size", str(self.theme.font_size_small))
            text.text = edge.label

    def _edge_start(self, from_node: Node, to_node: Node) -> Tuple[int, int]:
        """Get the starting point of an edge on the source node."""
        cx = from_node.x + from_node.width // 2
        cy = from_node.y + from_node.height // 2
        if to_node.y > from_node.y:
            return (cx, from_node.y + from_node.height)
        elif to_node.y < from_node.y:
            return (cx, from_node.y)
        elif to_node.x > from_node.x:
            return (from_node.x + from_node.width, cy)
        else:
            return (from_node.x, cy)

    def _edge_end(self, from_node: Node, to_node: Node) -> Tuple[int, int]:
        """Get the ending point of an edge on the target node."""
        cx = to_node.x + to_node.width // 2
        cy = to_node.y + to_node.height // 2
        if from_node.y > to_node.y:
            return (cx, to_node.y + to_node.height)
        elif from_node.y < to_node.y:
            return (cx, to_node.y)
        elif from_node.x > to_node.x:
            return (to_node.x + to_node.width, cy)
        else:
            return (to_node.x, cy)
