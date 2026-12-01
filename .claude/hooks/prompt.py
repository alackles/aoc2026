#!/usr/bin/env python3
"""UserPromptSubmit hook. Written by Claude (scaffolding).

Runs on every prompt Acacia submits, *before* Claude sees it:
  - `/hint ...` and `/solve` change .aoc/state.json HERE, in the harness,
    so the rung only ever moves because she typed something. Claude is
    blocked from touching the state file (see guard.py).
  - every prompt is appended to .aoc/log.jsonl
  - prints an [aoc state] line, which Claude Code adds to Claude's context

/hint forms:
  /hint 3        set rung 3 on the current puzzle
  /hint 7.2      switch to day 7 part 2 (its stored rung, else 0)
  /hint 7.2 1    switch and set rung 1
  /hint          just show the state
"""
import json
import re
import sys

sys.path.insert(0, __import__("os").path.dirname(__file__))
from aoclib import RUNGS, load, log, now, puzzle, save  # noqa: E402


def apply_hint(state, args):
    """Return an error string, or None on success."""
    for a in args:
        if re.fullmatch(r"\d{1,2}\.[12]", a):
            day, part = a.split(".")
            state["current"] = f"{int(day)}.{part}"
        elif re.fullmatch(r"[0-5]", a):
            p = puzzle(state)
            if p["rung"] != int(a):
                p["rung"], p["since"] = int(a), now()
        else:
            return f"didn't understand `{a}` (want D.P and/or a rung 0-5)"
    puzzle(state)  # make sure the current puzzle has an entry
    return None


def main():
    data = json.load(sys.stdin)
    prompt = data.get("prompt", "")
    state = load()
    words = prompt.strip().split()
    note = None
    event = "prompt"

    if words and words[0] == "/hint":
        event = "hint"
        note = apply_hint(state, words[1:])
    elif words and words[0] == "/solve":
        event = "solve"
        p = puzzle(state)
        p["solve"] = True
    save(state)

    p = puzzle(state)
    day, part = state["current"].split(".")
    log(event, puzzle=state["current"], rung=p["rung"], solve=p["solve"],
        session=data.get("session_id"), prompt=prompt, error=note)

    name, rule = RUNGS[p["rung"]]
    print(f"[aoc state] day {day} part {part} · rung {p['rung']} ({name}) since {p['since']} · "
          f"/solve {'AUTHORIZED' if p['solve'] else 'not authorized'} for this part")
    print(f"[aoc rung {p['rung']}] {rule}")
    if note:
        print(f"[aoc] /hint error: {note}. State unchanged for that argument; tell Acacia.")


if __name__ == "__main__":
    main()
