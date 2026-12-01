---
name: hint
description: Set the hint rung (0-5) and/or the current puzzle (D.P). The UserPromptSubmit hook applies the change before Claude sees it.
argument-hint: "[D.P] [rung 0-5]"
disable-model-invocation: true
---

Acacia typed `/hint $ARGUMENTS`. The `prompt.py` hook has **already** applied
this to `.aoc/state.json`, and the `[aoc state]` line in your context shows the
result. Don't run any command or edit any file. You couldn't change the state
anyway.

Reply with one line restating the state (day, part, rung name). If the hook
reported a `/hint error`, say what it didn't understand. Then, if she said
anything else, carry on at the new rung, exactly as CLAUDE.md defines it.
Don't explain the rung back to her. She wrote the ladder.
