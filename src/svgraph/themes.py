"""Theme definitions for SVG output."""

from dataclasses import dataclass
from typing import Dict


@dataclass
class Theme:
    """Visual theme configuration."""

    name: str
    background: str
    text: str
    text_secondary: str
    node_fill: str
    node_stroke: str
    node_fill_alt: str
    edge_color: str
    edge_label_bg: str
    font_family: str
    font_size: int
    font_size_small: int
    font_size_title: int
    participant_fill: str
    participant_stroke: str
    lifeline_color: str
    message_color: str
    arrow_fill: str
    stripe_color: str


THEMES: Dict[str, Theme] = {
    "default": Theme(
        name="default",
        background="#ffffff",
        text="#1a1a2e",
        text_secondary="#4a4a6a",
        node_fill="#e8f4f8",
        node_stroke="#2c3e50",
        node_fill_alt="#fff3e0",
        edge_color="#34495e",
        edge_label_bg="#ffffff",
        font_family="Arial, Helvetica, sans-serif",
        font_size=14,
        font_size_small=11,
        font_size_title=18,
        participant_fill="#e3f2fd",
        participant_stroke="#1565c0",
        lifeline_color="#90a4ae",
        message_color="#263238",
        arrow_fill="#263238",
        stripe_color="#f5f5f5",
    ),
    "dark": Theme(
        name="dark",
        background="#1a1a2e",
        text="#eaeaea",
        text_secondary="#a0a0b0",
        node_fill="#16213e",
        node_stroke="#0f3460",
        node_fill_alt="#1f2833",
        edge_color="#a0a0b0",
        edge_label_bg="#1a1a2e",
        font_family="Arial, Helvetica, sans-serif",
        font_size=14,
        font_size_small=11,
        font_size_title=18,
        participant_fill="#0d1b2a",
        participant_stroke="#415a77",
        lifeline_color="#415a77",
        message_color="#eaeaea",
        arrow_fill="#eaeaea",
        stripe_color="#1f2833",
    ),
    "minimal": Theme(
        name="minimal",
        background="#ffffff",
        text="#000000",
        text_secondary="#666666",
        node_fill="#ffffff",
        node_stroke="#000000",
        node_fill_alt="#f0f0f0",
        edge_color="#000000",
        edge_label_bg="#ffffff",
        font_family="monospace",
        font_size=13,
        font_size_small=10,
        font_size_title=16,
        participant_fill="#ffffff",
        participant_stroke="#000000",
        lifeline_color="#cccccc",
        message_color="#000000",
        arrow_fill="#000000",
        stripe_color="#fafafa",
    ),
}


def get_theme(name: str) -> Theme:
    """Get a theme by name, falling back to default if unknown."""
    return THEMES.get(name, THEMES["default"])
