#!/usr/bin/env python3
"""AoC 2026 day 1 part 2: product of the three least common IDs."""
import sys
from collections import Counter
from math import prod

EXAMPLE = """57 57 55 57 76 78 57 45 43 78 43 76 43 78 57 45 57 76 43 43 76"""


def least_common_three(ids):
    counts = Counter(ids)
    ranked = sorted(counts.items(), key=lambda kv: kv[1])
    bottom = ranked[:3]
    # Tie check: the boundary between 3rd and 4th must be strict for a unique answer.
    if len(ranked) > 3 and ranked[2][1] == ranked[3][1]:
        raise ValueError(f"ambiguous tie at rank 3: {ranked[:6]}")
    return [k for k, _ in bottom], ranked


def solve(text):
    ids = [int(x) for x in text.split()]
    keys, _ = least_common_three(ids)
    return prod(keys)


if __name__ == "__main__":
    assert solve(EXAMPLE) == 193050, solve(EXAMPLE)
    print("example ok")
    path = sys.argv[1] if len(sys.argv) > 1 else "days/01/input.txt"
    print(solve(open(path).read()))
