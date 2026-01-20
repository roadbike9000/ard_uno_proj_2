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
    """

    def __init__(self, param1: str):
        """Initialize Core with parameters."""
        self.param1 = param1

    def process(self) -> str:
        """
        Process the input data.

        Returns:
            Processed result as a string
        """
        return f"Processed: {self.param1}"
