"""
Unit tests for utils
"""

from ard_uno_proj_2.utils import validate_input


class TestValidateInput:
    """Test cases for validate_input function."""

    def test_valid_string_returns_true(self):
        """Test that a valid non-empty string returns True."""
        assert validate_input("test_value") is True

    def test_empty_string_returns_false(self):
        """Test that an empty string returns False."""
        assert validate_input("") is False

    def test_whitespace_only_returns_false(self):
        """Test that whitespace-only string returns False."""
        assert validate_input("   ") is False

    def test_tabs_only_returns_false(self):
        """Test that tabs-only string returns False."""
        assert validate_input("\t\t") is False

    def test_newlines_only_returns_false(self):
        """Test that newlines-only string returns False."""
        assert validate_input("\n\n") is False

    def test_non_string_returns_false(self):
        """Test that non-string types return False."""
        assert validate_input(123) is False
        assert validate_input(None) is False
        assert validate_input([]) is False
        assert validate_input({}) is False
        assert validate_input(3.14) is False

    def test_valid_string_with_leading_whitespace(self):
        """Test that string with leading whitespace is valid."""
        assert validate_input("  hello") is True

    def test_valid_string_with_trailing_whitespace(self):
        """Test that string with trailing whitespace is valid."""
        assert validate_input("hello  ") is True

    def test_unicode_string_is_valid(self):
        """Test that unicode strings are valid."""
        assert validate_input("Hello 世界") is True
        assert validate_input("🚀") is True

    def test_single_character_is_valid(self):
        """Test that single character string is valid."""
        assert validate_input("a") is True
