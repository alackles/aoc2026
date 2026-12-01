---
name: solve
description: Authorize Claude to privately solve the current puzzle part, to calibrate its hints. The hook records the authorization.
disable-model-invocation: true
---

Acacia typed `/solve`. The hook has marked the current puzzle (see
`[aoc state]`) as authorized for a private solve. The guard now allows writes
to `.aoc/private/D.P/` for **that puzzle only**.

1. Launch one **background** `general-purpose` subagent. Its prompt contains
   no guesses about the solution (she may see the prompt in the approval
   dialog). Give it:
   - the puzzle text path `days/NN/puzzle.md` and the input `days/NN/input.txt`,
     with the part to solve
   - the instruction to write its solver and a `notes.md` only under
     `.aoc/private/D.P/` (e.g. `.aoc/private/7.1/`). `notes.md` covers the
     problem's shape, the canonical technique if any, the edge cases, any
     hidden structure in the input, and the answer.
   - the instruction to report back only "done", or what failed, with no
     content. The notes file carries the content.
2. Tell her in one line that it's running. Then carry on at the current rung.
3. When it finishes, read `notes.md` **silently**. Use it only to calibrate
   hints at her current rung. Never reveal the answer, and never compare her
   answer to it unless she asks.
