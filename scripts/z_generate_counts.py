#!/usr/bin/env python3
"""Regenerate measured rows of docs/_generated/COUNTS.md from a live run."""

from __future__ import annotations

import datetime as dt
import json
import platform
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COUNTS = ROOT / "docs" / "_generated" / "COUNTS.md"


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        cov_json = Path(tmp) / "coverage.json"
        cmd = [
            sys.executable,
            "-m",
            "pytest",
            "tests/",
            "--cov=src",
            "--cov-branch",
            f"--cov-report=json:{cov_json}",
            "-q",
            "-p",
            "no:cacheprovider",
            "--cov-fail-under=0",
        ]
        result = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, check=False)
        output = result.stdout + result.stderr
        passed = re.search(r"(\d+) passed", output)
        if result.returncode != 0 or not passed or not cov_json.is_file():
            sys.stderr.write(output[-4000:])
            print("z_generate_counts: pytest/coverage did not produce measurable results", file=sys.stderr)
            return 1
        totals = json.loads(cov_json.read_text(encoding="utf-8"))["totals"]
    text = COUNTS.read_text(encoding="utf-8")
    today = dt.date.today().isoformat()
    text = re.sub(r"(?m)^\| Test count \|.*\|$", f"| Test count | {passed.group(1)} |", text, count=1)
    text = re.sub(
        r"(?m)^\| Coverage \(line\+branch on `src/`\) \|.*\|$",
        f"| Coverage (line+branch on `src/`) | {totals['percent_covered']:.2f}% |",
        text,
        count=1,
    )
    text = re.sub(
        r"(?m)^\| Statements / branches measured \|.*\|$",
        f"| Statements / branches measured | {totals['num_statements']} / {totals['num_branches']} |",
        text,
        count=1,
    )
    text = re.sub(
        r"Hand-recorded snapshot, dated \*\*[0-9-]+\*\* \([^)]*\)",
        f"Generated snapshot, refreshed {today} on CPython {platform.python_version()} by `scripts/z_generate_counts.py`",
        text,
        count=1,
    )
    COUNTS.write_text(text, encoding="utf-8")
    print(f"updated {COUNTS.relative_to(ROOT)}: {passed.group(1)} passed, {totals['percent_covered']:.2f}% coverage")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
