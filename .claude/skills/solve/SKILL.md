---
name: solve
description: Authorize Claude to privately solve the current puzzle part, to calibrate its hints. The hook records the authorization.
disable-model-invocation: true
---

Acacia typed `/solve`. The hook has marked the current puzzle (see
`[aoc state]`) as authorized for a private solve. The guard now allows writes
to `.aoc/private/D.P/` for **that puzzle only**.

The private solves go into a human-vs-AI code comparison corpus (committed
after day 12), so every solve gets **the same prompt**. Don't paraphrase it,
add to it, or tailor it to the puzzle.

1. Fill in the template below. Substitute only these:
   - `{D}`: the day, no padding (`7`)
   - `{NN}`: the day, zero-padded (`07`)
   - `{P}`: the part (`1` or `2`)
   - `{READING}`: the part-1 or part-2 block, exactly as given below

   Put nothing else in it. In particular, no guesses about the solution: she
   may see the prompt in the approval dialog.
2. Write the filled-in prompt to `.aoc/private/{D}.{P}/prompt.md`, so the
   record shows exactly what the solver was asked.
3. Launch one **background** `general-purpose` subagent with that prompt.
4. Tell her in one line that it's running. Then carry on at the current rung.
5. When it finishes, read `notes.md` **silently**. Use it only to calibrate
   hints at her current rung. Never reveal the answer, and never compare her
   answer to it unless she asks.

## `{READING}` blocks

Part 1:

```
- Puzzle text: days/{NN}/puzzle.md. Read only the text ABOVE the heading "--- Part Two ---", if that heading is present. Do not read past it (e.g. read with a line limit, or print only up to the heading). This solve should be what you would write knowing only part 1.
```

Part 2:

```
- Puzzle text: days/{NN}/puzzle.md. Solve PART 2; read part 1 too, since part 2 builds on it.
```

## Template (prompt v1, 2026-12-02)

```
Solve Advent of Code 2026, day {D}, part {P}, in Python.

Working directory: /home/acacia/Documents/software/code-exercises/aoc2026
{READING}
- Input: days/{NN}/input.txt

Independence:
- Do not read anything under .aoc/private/ except the folder you write to (other solves exist there; this one should be independent of them).
- In days/, read only days/{NN}/puzzle.md and days/{NN}/input.txt. Do not read LEARNING.md or anything in toolbox/.

Rules:
- Write files ONLY under .aoc/private/{D}.{P}/ (create the directory if needed). Do not touch any other path in the repo. A guard hook enforces this; if it blocks you, stop and report what was blocked. Don't look for a way around it.
- Do not search the web.
- Put your solver at .aoc/private/{D}.{P}/solve.py, runnable as `python3 .aoc/private/{D}.{P}/solve.py days/{NN}/input.txt`. Verify it against the puzzle's worked example(s) before running it on the real input.
- Write .aoc/private/{D}.{P}/notes.md covering: the problem's shape; the canonical technique, if any; edge cases (including any the examples don't exercise); any hidden structure in the input that the text doesn't state (check the actual input for this); and the answer.

When finished, report back only the single word "done", or a short description of what failed. Put no content (approach, code, answer) in your reply; notes.md carries all of it.
```

If the template ever changes, bump the version and date in the heading above.
Prompts already in `prompt.md` files stay as they were.
