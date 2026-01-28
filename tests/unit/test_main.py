"""
Unit tests for main module
"""

import argparse
import logging
from unittest.mock import MagicMock, patch

import pytest

from ard_uno_proj_2.main import get_args, main


class TestGetArgs:
    """Test cases for get_args() function."""

    @patch("sys.argv", ["prog", "test_input"])
    def test_get_args_with_input_only(self):
        """Test that get_args parses input argument correctly."""
        args = get_args()
        assert args.input == "test_input"
        assert args.verbose is False

    @patch("sys.argv", ["prog", "test_input", "--verbose"])
    def test_get_args_with_verbose_flag(self):
        """Test that get_args parses verbose flag correctly."""
        args = get_args()
        assert args.input == "test_input"
        assert args.verbose is True

    @patch("sys.argv", ["prog", "test_input", "-v"])
    def test_get_args_with_short_verbose_flag(self):
        """Test that get_args parses -v flag correctly."""
        args = get_args()
        assert args.input == "test_input"
        assert args.verbose is True

    @patch("sys.argv", ["prog"])
    def test_get_args_without_input_raises_error(self):
        """Test that get_args raises SystemExit when input is missing."""
        with pytest.raises(SystemExit):
            get_args()

    @patch("sys.argv", ["prog", "hello world"])
    def test_get_args_with_spaces_in_input(self):
        """Test that get_args handles input with spaces."""
        args = get_args()
        assert args.input == "hello world"

    @patch("sys.argv", ["prog", "unicode_测试_🚀"])
    def test_get_args_with_unicode_input(self):
        """Test that get_args handles unicode input."""
        args = get_args()
        assert args.input == "unicode_测试_🚀"


class TestMainFunction:
    """Test cases for main() function."""

    @patch("ard_uno_proj_2.main.get_args")
    @patch("ard_uno_proj_2.main.validate_input")
    @patch("ard_uno_proj_2.main.Core")
    def test_main_with_valid_input_returns_zero(
        self, mock_core_class, mock_validate, mock_get_args
    ):
        """Test that main() returns 0 with valid input."""
        mock_get_args.return_value = argparse.Namespace(
            input="test_input", verbose=False
        )
        mock_validate.return_value = True
        mock_core_instance = MagicMock()
        mock_core_instance.process.return_value = "Processed: test_input"
        mock_core_class.return_value = mock_core_instance

        result = main()

        assert result == 0
        mock_validate.assert_called_once_with("test_input")
        mock_core_class.assert_called_once_with("test_input")
        mock_core_instance.process.assert_called_once()

    @patch("ard_uno_proj_2.main.get_args")
    @patch("ard_uno_proj_2.main.validate_input")
    def test_main_with_invalid_input_returns_one(
        self, mock_validate, mock_get_args
    ):
        """Test that main() returns 1 with invalid input."""
        mock_get_args.return_value = argparse.Namespace(
            input="   ", verbose=False
        )
        mock_validate.return_value = False

        result = main()

        assert result == 1
        mock_validate.assert_called_once_with("   ")

    @patch("ard_uno_proj_2.main.get_args")
    @patch("ard_uno_proj_2.main.validate_input")
    @patch("ard_uno_proj_2.main.logging.basicConfig")
    def test_main_verbose_sets_debug_level(
        self, mock_logging_config, mock_validate, mock_get_args
    ):
        """Test that main() sets DEBUG logging level with verbose flag."""
        mock_get_args.return_value = argparse.Namespace(
            input="test", verbose=True
        )
        mock_validate.return_value = False

        main()

        mock_logging_config.assert_called_once()
        call_kwargs = mock_logging_config.call_args[1]
        assert call_kwargs["level"] == logging.DEBUG

    @patch("ard_uno_proj_2.main.get_args")
    @patch("ard_uno_proj_2.main.validate_input")
    @patch("ard_uno_proj_2.main.logging.basicConfig")
    def test_main_non_verbose_sets_info_level(
        self, mock_logging_config, mock_validate, mock_get_args
    ):
        """Test that main() sets INFO logging level without verbose flag."""
        mock_get_args.return_value = argparse.Namespace(
            input="test", verbose=False
        )
        mock_validate.return_value = False

        main()

        mock_logging_config.assert_called_once()
        call_kwargs = mock_logging_config.call_args[1]
        assert call_kwargs["level"] == logging.INFO

    @patch("ard_uno_proj_2.main.get_args")
    @patch("ard_uno_proj_2.main.validate_input")
    @patch("ard_uno_proj_2.main.Core")
    def test_main_calls_core_process(
        self, mock_core_class, mock_validate, mock_get_args
    ):
        """Test that main() calls Core.process() method."""
        mock_get_args.return_value = argparse.Namespace(
            input="data", verbose=False
        )
        mock_validate.return_value = True
        mock_core_instance = MagicMock()
        mock_core_instance.process.return_value = "Processed: data"
        mock_core_class.return_value = mock_core_instance

        main()

        mock_core_instance.process.assert_called_once()

    @patch("ard_uno_proj_2.main.get_args")
    @patch("ard_uno_proj_2.main.validate_input")
    @patch("ard_uno_proj_2.main.Core")
    @patch("ard_uno_proj_2.main.logger")
    def test_main_logs_result(
        self, mock_logger, mock_core_class, mock_validate, mock_get_args
    ):
        """Test that main() logs the processed result."""
        mock_get_args.return_value = argparse.Namespace(
            input="test", verbose=False
        )
        mock_validate.return_value = True
        mock_core_instance = MagicMock()
        mock_core_instance.process.return_value = "Processed: test"
        mock_core_class.return_value = mock_core_instance

        main()

        mock_logger.info.assert_called_with("Processed: test")

    @patch("ard_uno_proj_2.main.get_args")
    @patch("ard_uno_proj_2.main.validate_input")
    @patch("ard_uno_proj_2.main.logger")
    def test_main_logs_error_on_invalid_input(
        self, mock_logger, mock_validate, mock_get_args
    ):
        """Test that main() logs error message on invalid input."""
        mock_get_args.return_value = argparse.Namespace(
            input="", verbose=False
        )
        mock_validate.return_value = False

        main()

        mock_logger.error.assert_called_with("Invalid input")

    @patch("ard_uno_proj_2.main.get_args")
    @patch("ard_uno_proj_2.main.validate_input")
    @patch("ard_uno_proj_2.main.logger")
    def test_main_logs_debug_on_verbose(
        self, mock_logger, mock_validate, mock_get_args
    ):
        """Test that main() logs debug message when verbose."""
        mock_get_args.return_value = argparse.Namespace(
            input="test", verbose=True
        )
        mock_validate.return_value = False

        main()

        mock_logger.debug.assert_called_with("Running ard_uno_proj_2...")


class TestMainIntegration:
    """Integration-style tests for main() without mocking Core."""

    @patch("sys.argv", ["prog", "real_input"])
    def test_main_end_to_end_valid(self):
        """Test main() end-to-end with valid input."""
        result = main()
        assert result == 0

    @patch("sys.argv", ["prog", "   "])
    def test_main_end_to_end_invalid(self):
        """Test main() end-to-end with invalid input."""
        result = main()
        assert result == 1

    @patch("sys.argv", ["prog", "test", "--verbose"])
    def test_main_end_to_end_verbose(self):
        """Test main() end-to-end with verbose flag."""
        result = main()
        assert result == 0
