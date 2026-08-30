#!/usr/bin/env python3
"""Simple CLI tool that sums two integers given as command-line arguments."""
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

    print(a + b)


if __name__ == "__main__":
    main()
