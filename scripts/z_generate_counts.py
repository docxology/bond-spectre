#!/usr/bin/env python3
"""Regenerate measured rows of docs/_generated/COUNTS.md from a live run."""

from __future__ import annotations

import json
import platform
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

import _boot  # noqa: F401 (adds src/ to sys.path)
from spectre.manuscript_variables import generate_variables, measured_tokens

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
            "--cov-fail-under=90",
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
    variables = generate_variables()
    measured = measured_tokens(variables)
    ledger = yaml.safe_load((ROOT / "data" / "claim_ledger.yaml").read_text(encoding="utf-8"))
    text = re.sub(
        r"(?m)^\| Manuscript tokens \|.*\|$",
        f"| Manuscript tokens | {len(variables)} ({len(measured)} measured + "
        f"{len(variables) - len(measured)} environment; see `ENVIRONMENT_TOKENS`) |",
        text,
        count=1,
    )
    text = re.sub(
        r"(?m)^\| Claim-ledger rows \|.*\|$",
        f"| Claim-ledger rows | {len(ledger['claims'])} (one per measured token, reconciled by `tests/test_claim_ledger.py`) |",
        text,
        count=1,
    )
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
        r"(?ms)^Generated (?:snapshot|on CPython).*?(?=\n\n|\Z)",
        f"Generated on CPython {platform.python_version()} by `scripts/z_generate_counts.py`.\n"
        "Regenerate this snapshot before quoting it. The generator reads the test and\n"
        "coverage reports, counts the generated tokens and counts the claim-ledger rows.\n"
        "`tests/test_claim_ledger.py` compares every measured value to its recorded row.\n"
        "`TestMeasuredInventories` independently checks the module, gadget and plan-step counts.\n",
        text,
        count=1,
    )
    COUNTS.write_text(text, encoding="utf-8")
    print(f"updated {COUNTS.relative_to(ROOT)}: {passed.group(1)} passed, {totals['percent_covered']:.2f}% coverage")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
