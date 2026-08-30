#!/usr/bin/env python3
"""Unified calculator CLI — dispatches to add/subtract/multiply/divide.

Usage:
    python3 calc.py <op> <int1> <int2>

Where <op> is one of: add, sub, mul, div
"""
import sys

from mathutils import parse_two_ints

OPS = {
    "add": lambda a, b: a + b,
    "sub": lambda a, b: a - b,
    "mul": lambda a, b: a * b,
    "div": lambda a, b: a / b if b != 0 else None,
}


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in OPS:
        print(f"Usage: {sys.argv[0]} <{'|'.join(OPS)}> <int1> <int2>")
        sys.exit(1)

    op = sys.argv[1]
    a, b = parse_two_ints(sys.argv[2:], sys.argv[0])

    if op == "div" and b == 0:
        print("Error: division by zero.")
        sys.exit(1)

    print(OPS[op](a, b))


if __name__ == "__main__":
    main()
