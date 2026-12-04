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

## Day 3: squares at any rotation (observe vs. enumerate)

**Part 1.** Fix the upper-left corner `(i, j)` and loop over side length k,
checking `(i+k, j)`, `(i, j+k)` and `(i+k, j+k)`. She liked putting the bounds
test first, `j+k < row_size and forest[i+k][j] == '#'`, so that `and`
short-circuits before the index can go out of range.

**Part 2: the picture without the mechanism.** Her first reaction was "what
the hell does ROTATED actually MEAN. Because those aren't squares anymore."
Then, in `thinking_trace.md`, she worked out the right geometric picture by
hand: in the n-box `(0,0) (0,4) (4,0) (4,4)`, slide each corner one step
along its side to get `(0,1) (1,4) (3,0) (4,3)`, and so on. She could see
that the corners move, but didn't have a way to *generate* rotated corners
from a loop — the shift picture was an observation, not an algorithm. Without
the vector form `(a, b) → (b, -a)`, the shifts couldn't become code, and each
rung of the ladder felt like further evidence the problem was intractable
rather than confirmation she was close.

**The click** was the vector rotation — the missing mechanism that turned the
shift picture into an enumeration. At rung 5 it was presented tied to her own
part 1 loop ("you never saw k on the map, you looped over it"). That anchor
mattered: at rung 2, the abstract statement "only the four corners need to be
trees" didn't land. The same fact connected to her own code did.

What she confirmed: the trace had the geometric observation but not the
algebraic mechanism. It wasn't "had it and dropped it"; it was "had half of
it and didn't know what the other half was."

**The algebra, no picture needed.** A square is a start point p plus one
side vector v = (dr, dc). The quarter-turn is the linear map
`(dr, dc) → (dc, −dr)` in (row, col) coordinates; with complex coordinates it
is multiplying by `-1j`. The corners are p, p+v, p+v+Rv, p+Rv.

**Her final code is the standard count-once rule, reached on her own.** Her
vectors are `(i, n-i)` for `i in range(n)`. That is every v with dr ≥ 0 and
dc ≥ 1, where her box size is n = dr + dc. Each square has exactly one of
its four side vectors in that half-open quadrant, so nothing is counted twice.
That is exactly the restriction the private solver used. She got there by
building up from the box picture, not from the textbook method.

**Python trap she avoided:** `grid[r][c]` with a negative `c` doesn't fail,
it wraps around to the far side of the row, and that can count squares that
don't exist. Her `c[1] >= 0` check prevents it. A `set` of tree coordinates
avoids the problem entirely: off-grid points just aren't in it.

**Compared with the solver:** it loops over ordered pairs of trees, takes
each pair as one side, and looks up the other two corners in a `set`. That's
O(trees²), about 1.7M pairs. She loops over geometry instead (tree × n × i,
about 10⁷). Both are fast enough. Looping over pairs wins when the grid is
sparse; it was about 7% trees. Hidden structure in the input: the squares
look planted (far more than random points would give), but there's nothing
to exploit.

**Pattern (confirmed):** day 2 was "noticed a collapsing structure, then
enumerated instead of pushing to the formula." Day 3 is a different shape:
the geometric picture was necessary but not sufficient — it needed an
algebraic mechanism (the vector rotation) to become code. The ladder rungs
read as escalation ("this must be hard") rather than convergence ("you're
close"), because from her side the missing piece wasn't visible yet.

**Python, in passing:** a comprehension (`[list(l.strip()) for l in f]`)
reads better than `map` unless you already have a named function to apply
(`map(str.strip, f)`). A list of `str` already supports `grid[i][j]`, so
`list(...)` per row isn't needed when the grid is never mutated.

**Open / optional:**
- The full 7×7 grid has 196 squares: Σ k·(7−k)² for k = 1..6. That is (box
  size k) × (number of positions for that box) × (k offsets per box). It's
  her shift model, counted by hand.
- Tidying `part2.py`: the local `corners` list shadows the function of the
  same name; unpacking `for _, (br, bc), (cr, cc), (dr, dc) in …` would
  replace `corner[1][0]`; `col` is never used.
