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
