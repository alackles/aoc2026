# Learning log

## Python: what `key=` actually wants (Day 1)

`sorted(xs, key=f)` calls `f` once on each element of `xs` and sorts the
elements by whatever `f` returns. `f` can be any one-argument function. A
lambda is one way to write it; it's a function literal and nothing more.

To sort a dict's keys by their values, all three of these are the same
function from key to value:

```python
sorted(d, key=d.get)            # d.get is already a function key -> value
sorted(d, key=lambda k: d[k])   # the same function, written in place
def count_of(k): return d[k]
sorted(d, key=count_of)         # the same function, with a name
```

The version that's easy to half-remember iterates over something different:

```python
sorted(d.items(), key=lambda kv: kv[1])   # elements are (key, value) pairs
```

Here the elements are pairs, so `key` has to pull the value out of each pair,
and the result is a list of pairs rather than a list of keys.

So the question to ask is always **"what are the elements I'm sorting, and
what function maps one element to its sort value?"** The lambda is just how
you write that function when it doesn't already have a name.

Related: `collections.Counter(xs).most_common(n)` does the tally and the
sort-by-count in one step, returning `(item, count)` pairs.

- *Tried:* `defaultdict(int)` to tally, then `sorted(d, key=d.get, reverse=True)`.
- *Stuck on:* why the lambda version looks different. Answer: it's sorting
  `.items()` (pairs), not keys.

## Day 2: seeing the collapse, then working around it

**Part 1.** Built a 6×6 table of distances (from color → to color) in a CSV
and summed table lookups along the program. A flipped answer (`roygbv` gave
31, `vbgyor` gave 10) came from pandas indexing: `df[a][b]` picks the column
first, then the row, so the table's orientation has to match how it's read.

The table is a formula written out in full. With `i = "roygbv".index`:
`d(from, to) = (i(to) - i(from) - 1) % 6 + 1`. The `-1 … +1` shift makes
same-color come out as 6, not 0, the same move as clock hours running 1–12.
She knew a modulo was in there somewhere because of the circle, but couldn't
make the translation. Python's `%` takes the sign of the divisor
(`-3 % 6 == 3`), so the formula works for negative differences; in C or Java
it wouldn't.

**Part 2.** Sorting by the fixed order `r v b g y o` is the whole greedy
rule: use up the current color (distance 6), then step to the nearest color
behind it on the wheel that's still present, going around backwards once. She
first expected the robot to bounce back and forth (r-v-o-…), and writing the
sequence out showed that wasn't the furthest. She can't say exactly how she
reached the order; writing the table out the first time seemed to help.

**Telescoping.** Closed form: `6n − D`, where D is the backward distance
from `r` to the last color present in the order `v b g y o`. She had nearly
got there: "6 × each run (which adds up to 6n), minus the switches." She
dropped it because each switch costs a different amount depending on how far
it jumps, and working that out per switch looked messy. The per-switch costs
don't need working out: the jumps join end to end around the wheel, so they
add up to just the endpoint.

**The pattern (she confirmed this matches how it felt):** twice she noticed a
collapsing structure, then switched to enumerating instead of pushing to the
formula.
- In the trace: "o - v (so you could chain o -r and r - v)" is the additive,
  potential-difference property, followed straight by "maybe a lookup table
  here."
- In part 2: the 6n-minus-switches idea, then simulating instead.

Enumerating is a sensible trade in AoC, but the structure shows up in her
notes before it shows up in her code. The thinking trace is the place to look
for what she nearly saw.

Telescoping in general: a sum of `f(next) − f(prev)` collapses to
`f(end) − f(start)`, and the work is finding f. Other instances: Leibniz's
sum of reciprocal triangular numbers (Huygens' challenge, c. 1672), the
fundamental theorem of calculus, prefix sums, amortized analysis with a
potential function, Hess's law and state functions. Open problem she was
offered: Σ k·k! for k = 1..n.

**Pinned, now being discussed:** her first idea was to find the shortest
stretch of `roygbvroygbv…` that contains the program as a subsequence. It's
correct: it's subsequence matching, not LCS, and the table encodes it.
