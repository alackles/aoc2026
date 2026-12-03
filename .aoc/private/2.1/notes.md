# Day 2 Part 1: Fulminating Farmland (private solve)

## Shape
Simulation on a cyclic sequence (modular arithmetic). Positions are indices
mod 6 into `roygbv`; robot starts at index 0 (red). For each instruction with
color index `c`, step = `(c - pos) mod 6`, except 0 becomes 6 (same color means a
full lap, never stand still). Sum the steps.

Equivalent view: the total equals the robot's absolute position along the
infinite strip at the end. Each step is in 1..6.

## Canonical technique
None beyond modular arithmetic plus a single linear pass. O(n). The only "trick"
is the `or 6` / zero-maps-to-six case.

## Edge cases
- Same color twice in a row (or the first instruction `r` from the start): the
  distance is 6, not 0. `vvvvvv` exercises this (5 + 5*6 = 35). The real input
  has 236 adjacent repeats, so getting it wrong changes the answer a lot.
- First instruction relative to the start position (red, index 0): `roygbv`
  begins with `r` = distance 6, which is how that example totals 11.
- Wrapping backwards (target index < current index): `vbgyor` is all
  wrap-arounds of 5 each = 30. Python's `%` already returns non-negative;
  languages with truncating mod would need care.
- Trailing newline in input.txt must be stripped (otherwise `'\n'` breaks a
  color lookup).
- Off-by-one trap: treating `r` at start as 0 instead of 6.

## Hidden structure in the input
- One line, 948 instructions, trailing newline.
- The input contains **no `g` (green)** at all. Counts: b 248, r 211, v 204,
  o 170, y 115. Not relevant to part 1's arithmetic, but notable (and could
  matter for a later part).
- First instruction is `y` (distance 2 from start), so the start-at-red rule is
  exercised only mildly by the real input.
- Nothing requires optimization; brute-force simulation is instant.

## Answer
3544

Solver: `.aoc/private/2.1/solve.py` (asserts all four examples, then
`python3 .aoc/private/2.1/solve.py days/02/input.txt`).
