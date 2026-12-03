# Day 1 part 2: notes (private solve)

## Shape
Frequency counting. Count how many times each ID occurs, take the three IDs
with the *smallest* counts, multiply the IDs (not the counts) together.
Part 2 is part 1 with the sort direction flipped.

## Canonical technique
Histogram / frequency table: `collections.Counter`, then sort items by count
(ascending) and take the first three. `Counter.most_common()` reversed works too
(`c.most_common()[:-4:-1]`). O(n log k) or O(n + k log k); input is tiny
(1997 lines, 500 distinct IDs), so performance is irrelevant.

No trick. The "name is the trick" concern doesn't apply. Rung 3 (naming:
"frequency count / histogram, Counter") is close to giving the whole solution,
since there's nothing past it.

## Edge cases
- **Multiply the IDs, not the counts.** Most likely mistake. In the example,
  the counts of the three least common are 1, 2, 3 (product 6), but the IDs
  are 55, 45, 78 (product 193050).
- **Ties at the rank-3 boundary.** If the 3rd and 4th least common shared a
  count, the answer would be ambiguous. The example has no ties at all
  (counts: 55:1, 45:2, 78:3, 76:4, 43:5, 57:6), so it never exercises tie
  handling. The real input has a tie *inside* the bottom three (two IDs with
  count 1). That's harmless, since the product doesn't depend on order, but
  code that assumes distinct counts (e.g. a dict keyed by count) would lose
  one of them.
- **Count-keyed dict bug:** inverting the Counter to `{count: id}` silently
  drops IDs that share a count. The example passes (all counts distinct), and
  the real input fails (the two count-1 IDs collide). The example can't catch
  this bug, so it's the most plausible "example passes, answer wrong" failure.
- **Reusing part 1's code with `most_common(3)`** and forgetting to reverse,
  or using `most_common()[-3:]` (correct set, which is fine for a product).
- Trailing newline / blank last line: `int('')` crashes if splitting on '\n'
  without stripping. `str.split()` avoids it.
- Parse as int vs. keep as str: either works for counting, but the product
  needs ints.

## Hidden structure in the input
- 1997 IDs, all 3-digit (102..992), 500 distinct, one per line.
- Count distribution: {1: 2 IDs, 2: 1 ID, 3: 167, 4: 162, 5: 165, 6: 2, 7: 1}.
  So the bulk sits at counts 3 to 5, with a hand-placed tail at each end: exactly
  three "rare" IDs (counts 1, 1, 2) and exactly three "common" IDs (counts
  7, 6, 6). The answer is unambiguous: a clean gap between count 2 and count 3,
  with 167 IDs tied at count 3 just past the boundary.
- The structure mirrors part 1 exactly (1+2 at one end, 2+1 at the other).
- Implication: any approach that picks "the IDs with count <= 2" would also work
  here. And because 167 IDs are tied at count 3, an off-by-one (taking 4,
  or the wrong boundary) picks an arbitrary count-3 ID, so the answer becomes
  input-order dependent.
- The two count-1 IDs tie with each other (see the count-keyed dict edge case
  above).

## Answer
Least common: 857 (x1), 705 (x1), 518 (x2).
857 * 705 * 518 = **312967830**

Solver: `.aoc/private/1.2/solve.py` (asserts the example's 193050, raises on an
ambiguous rank-3 tie).
