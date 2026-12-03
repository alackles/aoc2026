# Day 2 part 2 — private notes

## Shape
Counting / greedy simulation on a cyclic alphabet of 6 colors. Order of the
input doesn't matter at all in part 2: only the multiset of letters (counts per
color) does. At each step pick the remaining color with the largest forward
distance from the current color; distances from any color are all distinct
(6,5,4,3,2,1), so there are never ties.

Distance rule (from part 1): from color index c to color d is
`(d - c - 1) % 6 + 1`; same color = 6, never 0. Order is r o y g b v.

## Canonical technique
- Straightforward: greedy simulation over a Counter, O(6n). Nothing fancy needed.
- Insight that collapses it to a formula: the best move is always "same color"
  (6), so the robot burns all copies of its current color, then moves to the
  color one step *behind* it (5), or the next one behind that's present. It
  walks backward through the cycle r -> v -> b -> g -> y -> o, skipping absent
  colors, exactly once. Each switch costs (6 - k) for k backward steps, so
  total = 6*n - D, where D = backward distance from r to the last present
  color in the order (v, b, g, y, o) — i.e. D = 5 if any `o` is present.
- Check: rybryb -> 36-4=32; vrvbvg -> 36-3=33; groovyyoyo -> 60-5=55;
  roygbv*3 -> 108-5=103. All match.

## Edge cases
- Same-color distance is 6, not 0 (carried over from part 1).
- No `r` in program: first move is still to the best other color (v=5, etc.);
  formula still holds (D counts from r even if r absent).
- Only one color: total 6n if it's r; otherwise distance to it once, then 6s.
- Absent colors must be skipped (input has one absent; example vrvbvg lacks o/y,
  rybryb lacks o/g/v).
- Trailing newline in input.txt — strip it, or a '\n' breaks the color lookup.
- Greedy is "maximize the next step" as the puzzle defines it; no need to
  question optimality — the puzzle specifies the greedy rule.

## Hidden structure in the input
- Single line, 948 characters (plus trailing newline).
- Counts: b 248, r 211, v 204, o 170, y 115. **No `g` at all.**
- `o` is present, so D = 5 and the answer is 6*948 - 5. Absence of g is a mild
  trap only for code that assumes every color appears (e.g. indexing a list of
  counts without checking for zero, or max() over an empty selection).

## Answer
5683 (greedy simulation and closed form agree).
