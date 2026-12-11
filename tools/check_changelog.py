#!/usr/bin/env python3
"""Check that CHANGELOG.md is well formed and, optionally, that a diff touches it.

    python tools/check_changelog.py --self
    python tools/check_changelog.py --diff origin/main...HEAD
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHANGELOG = ROOT / "CHANGELOG.md"

SECTIONS = ("Added", "Changed", "Deprecated", "Removed", "Fixed", "Security")


def check_self() -> int:
    if not CHANGELOG.is_file():
        print("CHANGELOG.md is missing", file=sys.stderr)
        return 1
    text = CHANGELOG.read_text(encoding="utf-8")
    problems = []
    if not text.startswith("# Changelog"):
        problems.append("file must start with '# Changelog'")
    if "## [Unreleased]" not in text:
        problems.append("missing '## [Unreleased]' section")
    for match in re.finditer(r"^### (.+)$", text, re.MULTILINE):
        heading = match.group(1).strip()
        if heading not in SECTIONS:
            problems.append(f"unknown section '### {heading}'")
    for match in re.finditer(r"^## \[(.+?)\]", text, re.MULTILINE):
        label = match.group(1)
        if label != "Unreleased" and not re.fullmatch(r"\d+\.\d+\.\d+", label):
            problems.append(f"version '{label}' is not semver")
    for problem in problems:
        print(problem, file=sys.stderr)
    if problems:
        return 1
    print("CHANGELOG.md is well formed")
    return 0


def check_diff(rev_range: str) -> int:
    result = subprocess.run(
        ["git", "diff", "--name-only", rev_range],
        capture_output=True,
        text=True,
        cwd=ROOT,
    )
    if result.returncode != 0:
        print(f"git diff failed: {result.stderr.strip()}", file=sys.stderr)
        return 1
    changed = result.stdout.split()
    if "CHANGELOG.md" not in changed:
        print(
            "CHANGELOG.md was not updated. Add an entry under 'Unreleased'.",
            file=sys.stderr,
        )
        return 1
    print("CHANGELOG.md was updated")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self", action="store_true", help="validate the file")
    parser.add_argument("--diff", metavar="RANGE", help="require CHANGELOG.md in a diff")
    args = parser.parse_args()
    if args.diff:
        return check_diff(args.diff)
    return check_self()


if __name__ == "__main__":
    raise SystemExit(main())
