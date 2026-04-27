"""Unit tests for models module."""

from svgraph.models import Edge, FlowchartDiagram, Message, Node, Participant, SequenceDiagram


class TestNode:
    def test_node_defaults(self):
        n = Node(id="a", label="A")
        assert n.type == "rect"
        assert n.x == 0
        assert n.y == 0

    def test_node_custom_type(self):
        n = Node(id="b", label="B", type="diamond")
        assert n.type == "diamond"


class TestEdge:
    def test_edge_defaults(self):
        e = Edge(from_id="a", to_id="b")
        assert e.label == ""


class TestParticipant:
    def test_participant_defaults(self):
        p = Participant(id="x", label="X")
        assert p.x == 0


class TestMessage:
    def test_message_defaults(self):
        m = Message(from_id="a", to_id="b", label="msg")
        assert m.type == "solid"


class TestFlowchartDiagram:
    def test_empty_diagram(self):
        d = FlowchartDiagram()
        assert d.nodes == []
        assert d.edges == []
        assert d.title == ""


class TestSequenceDiagram:
    def test_empty_diagram(self):
        d = SequenceDiagram()
        assert d.participants == []
        assert d.messages == []
        assert d.title == ""
