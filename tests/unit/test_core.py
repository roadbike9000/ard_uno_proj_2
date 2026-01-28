"""
Unit tests for core
"""

import pytest

from ard_uno_proj_2.core import Core


class TestCore:
    """Test cases for Core class."""

    def test_init_stores_parameter(self):
        """Test that Core stores initialization parameter."""
        instance = Core("test_value")
        assert instance.param1 == "test_value"

    def test_process_returns_string(self):
        """Test that process() returns a string result."""
        instance = Core("input_data")
        result = instance.process()
        assert isinstance(result, str)

    def test_process_includes_input_in_result(self):
        """Test that process() includes the input in its result."""
        instance = Core("my_data")
        result = instance.process()
        assert "my_data" in result

    def test_process_with_empty_string(self):
        """Test process() handles empty string input."""
        instance = Core("")
        result = instance.process()
        assert isinstance(result, str)
        assert "Processed:" in result


class TestCoreValidation:
    """Test cases for Core input validation."""

    def test_init_rejects_none(self):
        """Test that Core raises ValueError for None input."""
        with pytest.raises(ValueError, match="param1 cannot be None"):
            Core(None)

    def test_init_rejects_integer(self):
        """Test that Core raises TypeError for integer input."""
        with pytest.raises(TypeError, match="param1 must be str, got int"):
            Core(123)

    def test_init_rejects_list(self):
        """Test that Core raises TypeError for list input."""
        with pytest.raises(TypeError, match="param1 must be str, got list"):
            Core([])

    def test_init_rejects_dict(self):
        """Test that Core raises TypeError for dict input."""
        with pytest.raises(TypeError, match="param1 must be str, got dict"):
            Core({})

    def test_init_accepts_unicode(self):
        """Test that Core accepts unicode strings."""
        instance = Core("Hello 世界 🚀")
        assert instance.param1 == "Hello 世界 🚀"

    def test_process_with_special_characters(self):
        """Test process() handles special characters."""
        instance = Core("<script>alert('xss')</script>")
        result = instance.process()
        assert "<script>" in result

    def test_process_with_newlines(self):
        """Test process() handles multiline input."""
        instance = Core("line1\nline2\nline3")
        result = instance.process()
        assert "line1\nline2\nline3" in result

    def test_process_with_very_long_string(self):
        """Test process() handles very long strings."""
        long_input = "x" * 10000
        instance = Core(long_input)
        result = instance.process()
        assert long_input in result
