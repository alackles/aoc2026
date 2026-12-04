#!/usr/bin/env python3
"""AoC 2026 day 3 part 2: count squares (any rotation) whose 4 corners are trees."""
import sys


def parse(text):
    return {(r, c) for r, line in enumerate(text.split()) for c, ch in enumerate(line) if ch == "#"}


def count_squares(trees):
    # For each ordered pair (a, b), treat a->b as one side; rotate it 90 degrees
    # (always the same way) to get the other two corners. Each square has exactly
    # 4 directed sides with the square on that same side, so divide by 4.
    total = 0
    pts = list(trees)
    for ar, ac in pts:
        for br, bc in pts:
            dr, dc = br - ar, bc - ac
            if dr == 0 and dc == 0:
                continue
            # rotate (dr, dc) by 90 degrees: (-dc, dr)
            if (ar - dc, ac + dr) in trees and (br - dc, bc + dr) in trees:
                total += 1
    assert total % 4 == 0
    return total // 4


EXAMPLES = [
    ("#...#\n.....\n.....\n.....\n#...#", 1),
    (".#...\n....#\n.....\n#....\n...#.", 1),
    ("..#..\n.....\n#...#\n.....\n..#..", 1),
    ("....#..\n.......\n#......\n.......\n......#\n.......\n..#....", 1),
    ("#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#", 6),
    ("..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..", 6),
    ("#.###\n.##.#\n##.##\n.#.#.\n.##.#", 5),
    ("\n".join(["#######"] * 7), 196),
]


def main():
    for text, want in EXAMPLES:
        got = count_squares(parse(text))
        assert got == want, (text, got, want)
    print("examples ok")
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as f:
            print(count_squares(parse(f.read())))


if __name__ == "__main__":
    main()
