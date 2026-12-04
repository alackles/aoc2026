#!/usr/bin/env python3
"""Run your solution on the puzzle's worked examples. Written by Claude (scaffolding).

    ./check.py 7        # both parts
    ./check.py 7 1      # part 1 only

Reads days/NN/examples.toml (written by /examples in Claude). For each example
with an expected answer for the part, runs your days/NN/partP.py, unchanged, in
a scratch directory where input.txt is the example (every other file in the day
folder is linked in too, so relative opens still work). Passes if the last line
it prints equals the expected answer. Never touches the real input.
"""
import os
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TIMEOUT = 10  # seconds per run


def run(day_dir, script, example):
    """Return (passed, last_line_or_reason, full_output)."""
    with tempfile.TemporaryDirectory(prefix="aoc-check-") as tmp:
        tmp = Path(tmp)
        for f in day_dir.iterdir():
            if f.name != "input.txt":
                (tmp / f.name).symlink_to(f)
        (tmp / "input.txt").symlink_to(example)
        env = dict(os.environ)
        env["PYTHONPATH"] = os.pathsep.join(filter(None, [str(ROOT), env.get("PYTHONPATH")]))
        try:
            r = subprocess.run([sys.executable, script.name], cwd=tmp, env=env,
                               capture_output=True, text=True, timeout=TIMEOUT)
        except subprocess.TimeoutExpired:
            return False, f"timed out after {TIMEOUT}s", ""
    output = r.stdout + (("\n--- stderr ---\n" + r.stderr) if r.stderr else "")
    lines = [l for l in r.stdout.splitlines() if l.strip()]
    if r.returncode != 0:
        return False, f"exited with status {r.returncode}", output
    if not lines:
        return False, "printed nothing", output
    return None, lines[-1].strip(), output


def main():
    a = sys.argv[1:]
    if not (1 <= len(a) <= 2 and a[0].isdigit() and (len(a) == 1 or a[1] in ("1", "2"))):
        sys.exit(__doc__)
    day = int(a[0])
    parts = [int(a[1])] if len(a) == 2 else [1, 2]
    day_dir = ROOT / "days" / f"{day:02d}"
    manifest = day_dir / "examples.toml"
    if not manifest.exists():
        sys.exit(f"no days/{day:02d}/examples.toml yet: run /examples {day} in Claude")
    examples = tomllib.loads(manifest.read_text()).get("example", [])

    failed = 0
    for part in parts:
        key = f"part{part}"
        cases = [e for e in examples if key in e]
        script = day_dir / f"part{part}.py"
        if not cases:
            print(f"part {part}: no examples with an expected answer")
            continue
        if not script.exists():
            print(f"part {part}: no part{part}.py yet")
            continue
        for e in cases:
            want = str(e[key]).strip()
            ok, got, output = run(day_dir, script, day_dir / e["file"])
            if ok is None:
                ok = got == want
                detail = f"{got}" if ok else f"expected {want}, got {got}"
            else:
                detail = f"expected {want}, {got}"
            print(f"part {part}  {e['file']:<10} {'ok  ' if ok else 'FAIL'}  {detail}")
            if not ok:
                failed += 1
                if e.get("where"):
                    print(f"    example: {e['where']}")
                if output.strip():
                    print("    " + output.rstrip().replace("\n", "\n    "))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
