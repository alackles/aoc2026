#!/usr/bin/env python3
"""AoC 2026 day 1 part 1: product of the three most common IDs."""
import sys
from collections import Counter
from math import prod

EXAMPLE = """57 57 55 57 76 78 57 45 43 78 43 76 43 78 57 45 57 76 43 43 76"""


def solve(text: str) -> int:
    counts = Counter(int(tok) for tok in text.split())
    ranked = counts.most_common()
    top3 = ranked[:3]
    # Guard: the 3rd and 4th place must not be tied, or the answer is ambiguous.
    if len(ranked) > 3 and ranked[2][1] == ranked[3][1]:
        raise ValueError(f"tie at 3rd place: {ranked[2]} vs {ranked[3]}")
    return prod(v for v, _ in top3)


if __name__ == "__main__":
    assert solve(EXAMPLE) == 186276, solve(EXAMPLE)
    print("example ok")
    if len(sys.argv) > 1:
        print(solve(open(sys.argv[1]).read()))
