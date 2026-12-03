#!/usr/bin/env python3
"""AoC 2026 day 2 part 2: greedy rearrangement of the robot's program."""
import sys
from collections import Counter

COLORS = "roygbv"


def dist(cur: int, target: int) -> int:
    # Distance to the *next* waypoint of target color (same color = 6, never 0).
    return (target - cur - 1) % 6 + 1


def greedy(program: str) -> int:
    counts = Counter(COLORS.index(ch) for ch in program)
    cur, total = 0, 0  # start at red
    for _ in range(len(program)):
        best = max((c for c in range(6) if counts[c]), key=lambda c: dist(cur, c))
        total += dist(cur, best)
        counts[best] -= 1
        cur = best
    return total


def closed_form(program: str) -> int:
    # Greedy uses up current color (6 each), then steps backward one color
    # at a time (r, v, b, g, y, o) skipping absent colors. Total backward
    # steps = backward distance from r to the last present color in that order.
    if not program:
        return 0
    present = set(program)
    back = max(k for k, ch in enumerate("rvbgyo") if ch in present)
    return 6 * len(program) - back


EXAMPLES = {"rybryb": 32, "vrvbvg": 33, "groovyyoyo": 55, "roygbvroygbvroygbv": 103}

if __name__ == "__main__":
    for prog, want in EXAMPLES.items():
        g, c = greedy(prog), closed_form(prog)
        assert g == want == c, (prog, g, c, want)
    print("examples ok")
    path = sys.argv[1] if len(sys.argv) > 1 else "days/02/input.txt"
    program = open(path).read().strip()
    g, c = greedy(program), closed_form(program)
    assert g == c, (g, c)
    print(len(program), Counter(program), g)
