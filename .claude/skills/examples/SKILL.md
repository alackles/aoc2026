---
name: examples
description: Copy a day's worked examples (example inputs and their stated answers) out of the puzzle text into days/NN/ex*.txt and days/NN/examples.toml, for ./check.py.
argument-hint: "[day]"
disable-model-invocation: true
---

Acacia typed `/examples $ARGUMENTS`. The day is the argument, or the day in
`[aoc state]` if there isn't one. Read `days/NN/puzzle.md` and copy its worked
examples into files that `./check.py NN` can run her code against.

This is **copying, not interpreting**, so it's allowed at any rung: everything
you write is already literally in the text she has read. Keep it that way.

## What counts

- **An example input** is something the text presents as a complete puzzle
  input, in the same format as `input.txt`: "For example:" followed by a
  block, "suppose the program were `obbvb`", a list of "a program `x` would
  give `**N**`". It can be a `<pre>` block or inline code.
- **Not inputs:** illustrations, step-by-step traces, diagrams, intermediate
  states, fragments of a larger input.
- **An expected answer** is the text's final answer to that part's question for
  that input. Skip intermediate values, even when they're bold.
- **When unsure, leave it out** and list it under "skipped" in your reply, with
  one line of reason. She decides.
- Never add an example the text doesn't state. Edge cases are a separate thing,
  only when she asks (CLAUDE.md).

## Files

- `days/NN/exK.txt`, numbered in order of appearance in the page. Content is
  the input exactly as shown, ending in exactly one newline (as real inputs
  do). For a multi-line block, copy the lines out of `puzzle.md` with
  `sed -n 'A,Bp'` instead of retyping them; for inline code use `printf`.
  If a closing fence is glued to the last line of a block (`...```` on one
  line), `puzzle.md` predates a fetch.py fix: ask her to re-run
  `./fetch.py NN` rather than guessing.
- `days/NN/examples.toml`:

  ```toml
  [[example]]
  file  = "ex1.txt"
  where = "the list after 'For example:'"   # short pointer into the text, no explanation
  part1 = "186276"                          # always strings
  part2 = "193050"
  ```

## Part 2

Run again after the part 2 re-fetch. Keep the existing files and their
numbers. When part 2 states an answer for an existing input ("in the example
above…"), add `part2` to that entry. New part-2 inputs get the next numbers.
If `puzzle.md` has no Part Two yet, only do part 1.

## Reply

A short table: file, `where`, expected values. Then "skipped" items, if any.
Don't run her code: `./check.py NN` is hers to run.
