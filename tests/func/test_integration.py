"""
Functional/integration tests for ard_uno_proj_2
"""
import pytest
import subprocess
import sys


class TestModuleImport:
    """Test that modules can be imported correctly."""

    def test_main_module_import(self):
        """Test that main module can be imported."""
        from ard_uno_proj_2 import main
        assert hasattr(main, 'main')

    def test_main_function_exists(self):
        """Test that main() function exists and is callable."""
        from ard_uno_proj_2.main import main
        assert callable(main)


class TestCLI:
    """Test command-line interface."""

    def test_cli_runs_successfully(self):
        """Test that CLI runs and exits with code 0."""
        result = subprocess.run(
            [sys.executable, '-m', 'ard_uno_proj_2.main', 'test_input'],
            capture_output=True,
            text=True
        )
        assert result.returncode == 0

    def test_cli_help(self):
        """Test that CLI help works."""
        result = subprocess.run(
            [sys.executable, '-m', 'ard_uno_proj_2.main', '--help'],
            capture_output=True,
            text=True
        )
        assert result.returncode == 0
        assert 'usage:' in result.stdout.lower()
