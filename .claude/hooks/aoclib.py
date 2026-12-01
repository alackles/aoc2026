"""Shared state + log helpers for the AoC hooks. Written by Claude (scaffolding)."""
import json
import os
from datetime import datetime
from pathlib import Path

ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR", Path(__file__).resolve().parents[2])).resolve()
AOC = ROOT / ".aoc"
STATE = AOC / "state.json"
LOG = AOC / "log.jsonl"

RUNGS = {
    0: ("Rubber duck", "questions and reflections only; no new information, no leading questions"),
    1: ("Keywords", "point at sentences to reread (quote/locate); don't rephrase or say why they matter"),
    2: ("Restatement", "restate the problem in other words; don't name its shape"),
    3: ("Naming", "name and describe the standard algorithm in general; not how it maps here, no edge cases or trick"),
    4: ("Identification", "shape of the problem, edge cases, hidden structure; may nudge toward the trick"),
    5: ("Unrestricted", "help however is most pedagogically useful; still never write into her files"),
}


def now():
    return datetime.now().astimezone().isoformat(timespec="seconds")


def load():
    try:
        return json.loads(STATE.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return {"current": "1.1", "puzzles": {}}


def save(state):
    AOC.mkdir(exist_ok=True)
    STATE.write_text(json.dumps(state, indent=2) + "\n")


def puzzle(state, pid=None):
    pid = pid or state["current"]
    return state["puzzles"].setdefault(pid, {"rung": 0, "solve": False, "since": now()})


def log(event, **fields):
    AOC.mkdir(exist_ok=True)
    with LOG.open("a") as f:
        f.write(json.dumps({"ts": now(), "event": event, **fields}) + "\n")
