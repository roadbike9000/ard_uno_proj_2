"""
utils module for ard_uno_proj_2.

Provides validation utilities for the Spaceship Interface.
"""

from typing import Any


def validate_input(value: Any) -> bool:
    """
    Validate that input is a non-empty string.

    Args:
        value: The input value to validate

    Returns:
        True if valid, False otherwise
    """
    return isinstance(value, str) and len(value.strip()) > 0
