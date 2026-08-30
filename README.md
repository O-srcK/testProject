# testProject

A tiny, dependency-free arithmetic CLI toolkit — add, subtract, multiply,
and divide two integers from the command line.

## Backstory

This started as a throwaway sanity check while I was prototyping a billing
reconciliation script for a freelance client. Their old Excel-macro-based
invoice tool kept silently truncating large sums, and I needed a dead
simple, zero-dependency way to double check arithmetic on two numbers at a
time from a terminal — no spreadsheet, no floating point surprises, just
`python3 add.py 1500 2300` and trust the output.

It grew from one script (`add.py`) into a small family of arithmetic
helpers (`subtract.py`, `multiply.py`, `divide.py`) once I found myself
needing to spot-check discounts and per-unit pricing too, and eventually
into `calc.py`, a single dispatcher so I didn't have to remember which
file did what. It's intentionally minimal — no argparse, no external
packages — since the whole point was something I could `scp` to any box
and run immediately without a setup step.

Kept around now as a reference example / integer-arithmetic sanity check
tool, and as the base test project I use for verifying dev environment
setup on new machines.

## Contents

- `add.py` — add two integers
- `subtract.py` — subtract two integers
- `multiply.py` — multiply two integers
- `divide.py` — divide two integers (float result, guards divide-by-zero)
- `mathutils.py` — shared argument-parsing helper used by the scripts above
- `calc.py` — single dispatcher CLI covering all four operations

## Usage

Standalone scripts:

```bash
python3 add.py <int1> <int2>
python3 subtract.py <int1> <int2>
python3 multiply.py <int1> <int2>
python3 divide.py <int1> <int2>
```

Unified dispatcher:

```bash
python3 calc.py <add|sub|mul|div> <int1> <int2>
```

### Examples

```bash
$ python3 add.py 3 5
8

$ python3 calc.py mul 6 7
42

$ python3 divide.py 10 0
Error: division by zero.
```
