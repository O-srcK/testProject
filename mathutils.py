"""Shared argument-parsing helpers for the arithmetic CLI scripts.

Every script in this repo (add.py, subtract.py, multiply.py, divide.py)
follows the same "two ints in, one result out" contract, so this module
keeps that boilerplate in one place.
"""
import sys


def parse_two_ints(argv, prog_name):
    """Parse exactly two integer args from argv (excluding the script name).

    Exits with a usage message on the wrong arg count or non-integer input.
    """
    if len(argv) != 2:
        print(f"Usage: {prog_name} <int1> <int2>")
        sys.exit(1)

    try:
        return int(argv[0]), int(argv[1])
    except ValueError:
        print("Error: both arguments must be integers.")
        sys.exit(1)
