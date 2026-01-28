"""
core module for ard_uno_proj_2.
"""


class Core:
    """
    Core handles processing operations.

    Args:
        param1: Input parameter for processing

    Attributes:
        param1: Stored input parameter

    Raises:
        TypeError: If param1 is not a string
        ValueError: If param1 is None
    """

    def __init__(self, param1: str) -> None:
        """Initialize Core with parameters."""
        if param1 is None:
            raise ValueError("param1 cannot be None")
        if not isinstance(param1, str):
            raise TypeError(f"param1 must be str, got {type(param1).__name__}")
        self.param1 = param1

    def process(self) -> str:
        """
        Process the input data.

        Returns:
            Processed result as a string
        """
        return f"Processed: {self.param1}"
