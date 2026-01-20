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
