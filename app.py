"""Fractions separated by spaces.

Run python app.py --demo or python app.py < input.txt
Example input:
3/4 2/4 1/2
"""
import sys


EXAMPLE = "3/4 2/4 1/2"


def require(condition):
    if not condition:
        raise ValueError("Check input range or format")


def report(raw):
    require(raw.strip())
    words = raw.split()
    from fractions import Fraction
    groups = {}
    for token in words:
        groups.setdefault(Fraction(token), []).append(token)
    for value in sorted(groups):
        print(" = ".join(groups[value]), "→", value)


if __name__ == "__main__":
    if sys.argv[1:] == ["--help"]:
        print(__doc__)
    else:
        try:
            report(EXAMPLE if sys.argv[1:] == ["--demo"] else sys.stdin.read())
        except (ValueError, ArithmeticError, IndexError, RecursionError):
            sys.exit("Invalid input. Run python app.py --help for an example.")
