#!/usr/bin/env python3
"""
Main entry point for ard_uno_proj_2

Author: Jeff Smathers <roadbike.rjs@gmail.com>
Date: 2026-01-20
Purpose: Project 2 Spaceship Interface
"""

import argparse
import logging
import sys

from .core import Core
from .utils import validate_input

logger = logging.getLogger(__name__)


def get_args() -> argparse.Namespace:
    """
    Get command-line arguments.

    Returns:
        argparse.Namespace: Parsed command-line arguments
    """
    parser = argparse.ArgumentParser(
        description="Project 2 Spaceship Interface",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )

    parser.add_argument(
        "input", metavar="INPUT", type=str, help="Input parameter"
    )

    parser.add_argument(
        "-v", "--verbose", action="store_true", help="Enable verbose output"
    )

    return parser.parse_args()


def main() -> int:
    """
    Main function.

    Returns:
        int: Exit code (0 for success, 1 for failure)
    """
    args = get_args()

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    )

    logger.debug("Running ard_uno_proj_2...")

    if not validate_input(args.input):
        logger.error("Invalid input")
        return 1

    core = Core(args.input)
    result = core.process()
    logger.info(result)

    return 0


if __name__ == "__main__":
    sys.exit(main())
