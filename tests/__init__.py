"""
Test suite for ard_uno_proj_2

Shared fixtures and utilities for tests.
"""

import pytest


@pytest.fixture
def sample_input():
    """Provide a sample valid input string for tests."""
    return "test_data"


@pytest.fixture
def empty_input():
    """Provide an empty input string for tests."""
    return ""


@pytest.fixture
def whitespace_input():
    """Provide a whitespace-only input string for tests."""
    return "   "
