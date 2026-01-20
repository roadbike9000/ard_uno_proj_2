"""
Unit tests for utils
"""
import pytest
from ard_uno_proj_2.utils import Utils


class TestUtils:
    """Test cases for Utils class."""

    def test_init_stores_parameter(self):
        """Test that Utils stores initialization parameter."""
        instance = Utils("test_value")
        assert instance.param1 == "test_value"

    def test_process_returns_string(self):
        """Test that process() returns a string result."""
        instance = Utils("input_data")
        result = instance.process()
        assert isinstance(result, str)

    def test_process_includes_input_in_result(self):
        """Test that process() includes the input in its result."""
        instance = Utils("my_data")
        result = instance.process()
        assert "my_data" in result

    def test_process_with_empty_string(self):
        """Test process() handles empty string input."""
        instance = Utils("")
        result = instance.process()
        assert isinstance(result, str)
        assert "Processed:" in result
