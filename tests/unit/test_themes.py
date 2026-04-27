"""Unit tests for theme module."""

from svgraph.themes import Theme, get_theme, THEMES


class TestGetTheme:
    def test_default_theme(self):
        t = get_theme("default")
        assert t.name == "default"
        assert t.background == "#ffffff"

    def test_dark_theme(self):
        t = get_theme("dark")
        assert t.name == "dark"
        assert t.background == "#1a1a2e"

    def test_minimal_theme(self):
        t = get_theme("minimal")
        assert t.name == "minimal"
        assert t.font_family == "monospace"

    def test_unknown_theme_fallback(self):
        t = get_theme("nonexistent")
        assert t.name == "default"

    def test_all_themes_have_required_fields(self):
        for name, theme in THEMES.items():
            assert isinstance(theme, Theme)
            assert theme.font_size > 0
            assert theme.font_size_small > 0
            assert theme.font_size_title > 0
