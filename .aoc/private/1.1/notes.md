# Day 1 part 1: notes (private)

## Shape
Frequency counting / mode-finding. Read a list of integers (one per line),
count occurrences of each, take the three values with the highest counts,
multiply those *values* (not the counts) together.

## Canonical technique
Histogram / frequency table: `collections.Counter` + `most_common(3)`, or a
dict of counts then sort by count descending. O(n). No trick beyond that.
`math.prod` for the multiplication.

## Example check
Counts in the example: 57 x6, 43 x5, 76 x4, 78 x3, 45 x2, 55 x1.
76*57*43 = 186276. Note the puzzle lists them as "76, 57, 43", which is *not*
count order; the product makes order irrelevant.

## Edge cases
- Multiplying the counts instead of the IDs (example would give 6*5*4=120).
- Sorting by ID instead of by count, or ascending instead of descending.
- Trailing newline -> empty string -> `int('')` crash if splitting on `\n`
  without stripping. `str.split()` avoids it.
- Keeping IDs as strings is fine for counting but must be int'd before the
  product.
- Ties: a tie *inside* the top three is harmless (product). A tie between 3rd
  and 4th place would make the answer ambiguous. Example doesn't exercise ties
  at all; the real input has a tie inside the top three (two IDs at 6) but not
  at the 3rd/4th boundary. The solver asserts there's no boundary tie.

## Hidden structure in the input
- 1997 lines, all three-digit integers 102..992, no leading zeros, no blanks
  except the final newline.
- 500 distinct IDs. Count histogram: {1:2, 2:1, 3:167, 4:162, 5:165, 6:2, 7:1}.
  So nearly every ID appears 3-5 times, and exactly three outliers sit above
  (one at 7, two at 6) and exactly three below (one at 2, two at 1). The top
  three are cleanly separated from the 5-count bulk, so no tie-break rule is
  ever needed. Bottom side is built the same way, presumably for part 2.
- Top three: 826 (x7), 847 (x6), 982 (x6).

## Answer
826 * 847 * 982 = **687028804**
