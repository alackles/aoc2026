# Day 3 part 2: Foggy Forest (rotated squares)

## Shape
Point set on a 141x141 lattice (1316 trees). Count unordered sets of 4 trees
that form the corners of a square of **any** orientation. Part 1 was the
axis-aligned special case. Interior contents don't matter (the full 7x7 grid
gives 196 = sum over k of k*(7-k)^2).

## Canonical technique
"Count squares in a point set" — the standard approach is: hash the points
into a set, enumerate pairs as one side, and derive the other two corners by
rotating the side vector 90 degrees: for side a->b with v=(dr,dc), the other
corners are a+rot(v) and b+rot(v), with rot(dr,dc)=(-dc,dr). Two O(1) set
lookups per pair -> O(T^2) with T = number of trees.

Dedup: with a fixed rotation direction, each square is found once per each of
its 4 directed sides -> divide by 4 (if you try both rotation directions it's
8). Alternative used for cross-check: only accept side vectors in one
half-open quadrant (dc>0, dr>=0); exactly one of a square's 4 side vectors
lies there, so each square is counted once. Both give the same total.

A "lattice-square" fact makes this complete: any square with lattice-point
corners has an integer side vector (a,b), and rotating it gives (-b,a), still
integer, so enumerating tree pairs as sides covers every square.

Alternative: for each side vector, AND four shifted copies of the grid
(numpy/bitsets). ~20k vectors x 141x141; also fine. Not needed.

## Edge cases
- Skip a==b (zero vector would "find" degenerate squares of size 0).
- Dedup factor (4 vs 8) is the main trap; the 1-square examples catch it.
- Rotated corners can land outside the grid: set membership handles it (no
  index errors, no negative-index wraparound if using lists — a real trap if
  someone indexes `grid[r][c]` with negative r/c in Python, which silently
  wraps to the other side instead of failing).
- Squares whose side vector has gcd>1 (e.g. (2,2) diamond example) — nothing
  special, just noted since some people try to enumerate only primitive
  directions.
- Squares sharing corners/edges are counted separately (examples with 6).
- Examples don't exercise the negative-index wraparound case; an edge input
  like a tree in the top-left corner plus trees that would form a square
  only via wrapping would expose it.

## Hidden structure in the input
- 1316 trees in a 141x141 grid (density ~6.6%); only `#`, `.`.
- No symmetry (mirror/transposition/rotation overlap ~100/1316, i.e. none).
- Squares look planted: 327 axis-aligned squares vs ~18 expected for random
  points at this density; 915 rotated vs ~615 expected. 1287 of 1316 trees
  belong to at least one square (max 14 squares through one tree). Row
  counts vary 2..30.
- None of this needs exploiting: T^2 ~ 1.7M pairs runs in well under a
  second in plain Python. No trick beyond the rotation + dedup.

## Answer
Examples: all 8 part-2 examples pass (1,1,1,1,6,6,5,196).
Real input: **1242** (of which 327 are axis-aligned, i.e. the part-1 count).

Run: `python3 .aoc/private/3.2/solve.py days/03/input.txt`
