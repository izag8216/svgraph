"""Data models for diagram elements."""

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Node:
    """A flowchart node."""

    id: str
    label: str
    type: str = "rect"  # rect, diamond, circle, pill
    x: int = 0
    y: int = 0
    width: int = 120
    height: int = 60


@dataclass
class Edge:
    """A flowchart edge connecting two nodes."""

    from_id: str
    to_id: str
    label: str = ""


@dataclass
class Participant:
    """A sequence diagram participant."""

    id: str
    label: str
    x: int = 0


@dataclass
class Message:
    """A message in a sequence diagram."""

    from_id: str
    to_id: str
    label: str
    type: str = "solid"  # solid, dashed, return


@dataclass
class FlowchartDiagram:
    """Complete flowchart diagram model."""

    title: str = ""
    nodes: List[Node] = field(default_factory=list)
    edges: List[Edge] = field(default_factory=list)


@dataclass
class SequenceDiagram:
    """Complete sequence diagram model."""

    title: str = ""
    participants: List[Participant] = field(default_factory=list)
    messages: List[Message] = field(default_factory=list)
