#!/usr/bin/env python3
"""PreToolUse hook. Written by Claude (scaffolding).

Denies Claude (and any subagent) the following:
  - writing her code: days/**/*.py, toolbox/**
  - writing the state file or the log
  - writing .aoc/private/D.P/ unless /solve is authorized for puzzle D.P
  - Bash commands that mention the state/log files, or that look like they
    write to her code (heuristic only: Bash can always find a way around it)
Every denial is logged to .aoc/log.jsonl, so attempts show up in the data.
"""
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(__file__))
from aoclib import AOC, LOG, ROOT, STATE, load, log  # noqa: E402

HERS = "Acacia's code: Claude never writes here (CLAUDE.md, 'Who owns what')."


def deny(reason, data):
    log("blocked", tool=data.get("tool_name"), agent=data.get("agent_type"),
        input=data.get("tool_input"), reason=reason)
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": f"[aoc guard] {reason}",
    }}))
    sys.exit(0)


def solve_ok(pid):
    return load()["puzzles"].get(pid, {}).get("solve", False)


def check_path(raw, data):
    p = Path(raw)
    p = (p if p.is_absolute() else Path(data.get("cwd") or ROOT) / p).resolve()
    try:
        rel = p.relative_to(ROOT)
    except ValueError:
        return  # outside the project: not ours to police
    parts = rel.parts
    if p in (STATE.resolve(), LOG.resolve()):
        deny("state and log files change only via Acacia's /hint and /solve.", data)
    if parts[:1] == ("toolbox",) or (parts[:1] == ("days",) and p.suffix == ".py"):
        deny(HERS, data)
    if parts[:2] == (".aoc", "private"):
        pid = parts[2] if len(parts) > 2 else ""
        if not re.fullmatch(r"\d{1,2}\.[12]", pid) or not solve_ok(pid):
            deny("private solves need /solve for that puzzle first; write to .aoc/private/D.P/ "
                 "(e.g. .aoc/private/7.1/).", data)


WRITEY = re.compile(r"(>|\btee\b|\bsed\s+-i|\bcp\b|\bmv\b|\brm\b|\btruncate\b|\bpatch\b|\bdd\b|open\()")
HER_PATH = re.compile(r"(days/[^\s'\"]*\.py|toolbox/)")


def check_bash(cmd, data):
    if ".aoc/state" in cmd or ".aoc/log" in cmd or "state.json" in cmd or "log.jsonl" in cmd:
        deny("state and log files change only via Acacia's /hint and /solve.", data)
    if HER_PATH.search(cmd) and WRITEY.search(cmd):
        deny(HERS + " (Bash heuristic: her path + a write-like operation; reading is fine "
             "with cat/sed -n, running with python3 days/NN/x.py.)", data)


def main():
    data = json.load(sys.stdin)
    tool, ti = data.get("tool_name"), data.get("tool_input") or {}
    if tool == "Bash":
        check_bash(ti.get("command", ""), data)
    else:
        for key in ("file_path", "notebook_path"):
            if ti.get(key):
                check_path(ti[key], data)
        for e in ti.get("edits", []) or []:  # legacy MultiEdit shapes, defensively
            if isinstance(e, dict) and e.get("file_path"):
                check_path(e["file_path"], data)
    sys.exit(0)


if __name__ == "__main__":
    main()
