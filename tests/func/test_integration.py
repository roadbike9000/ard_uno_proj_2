"""
Functional/integration tests for ard_uno_proj_2
"""

import subprocess
import sys


class TestModuleImport:
    """Test that modules can be imported correctly."""

    def test_main_module_import(self):
        """Test that main module can be imported."""
        from ard_uno_proj_2 import main

        assert hasattr(main, "main")

    def test_main_function_exists(self):
        """Test that main() function exists and is callable."""
        from ard_uno_proj_2.main import main

        assert callable(main)

    def test_core_module_import(self):
        """Test that core module can be imported."""
        from ard_uno_proj_2.core import Core

        assert callable(Core)

    def test_utils_module_import(self):
        """Test that utils module can be imported."""
        from ard_uno_proj_2.utils import validate_input

        assert callable(validate_input)


class TestCLI:
    """Test command-line interface."""

    def test_cli_runs_successfully(self):
        """Test that CLI runs and exits with code 0."""
        result = subprocess.run(
            [sys.executable, "-m", "ard_uno_proj_2.main", "test_input"],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0

    def test_cli_help(self):
        """Test that CLI help works."""
        result = subprocess.run(
            [sys.executable, "-m", "ard_uno_proj_2.main", "--help"],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0
        assert "usage:" in result.stdout.lower()

    def test_cli_with_verbose_flag(self):
        """Test that CLI verbose flag produces expected output."""
        result = subprocess.run(
            [sys.executable, "-m", "ard_uno_proj_2.main", "test", "--verbose"],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0
        # Logging output goes to stderr
        assert "Running ard_uno_proj_2" in result.stderr

    def test_cli_with_invalid_input(self):
        """Test that CLI handles invalid input correctly."""
        result = subprocess.run(
            [sys.executable, "-m", "ard_uno_proj_2.main", "   "],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 1
        # Error logging goes to stderr
        assert "Invalid input" in result.stderr

    def test_cli_output_contains_processed(self):
        """Test that CLI output contains processed result."""
        result = subprocess.run(
            [sys.executable, "-m", "ard_uno_proj_2.main", "mydata"],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0
        assert "Processed: mydata" in result.stderr
