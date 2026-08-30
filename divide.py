#!/usr/bin/env python3
"""Divide two integers: a / b (float result), with divide-by-zero handling."""
import sys


def main():
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} <int1> <int2>")
        sys.exit(1)

    try:
        a = int(sys.argv[1])
        b = int(sys.argv[2])
    except ValueError:
        print("Error: both arguments must be integers.")
        sys.exit(1)

    if b == 0:
        print("Error: division by zero.")
        sys.exit(1)

    print(a / b)


if __name__ == "__main__":
    main()
