#!/usr/bin/env python3
"""Run the Kryth conformance suite.

Layout, one directory per case:

    tests/conformance/<id>-<slug>/
        main.kryth       the program
        expected.txt     exact expected stdout
        meta.toml        optional: mode, exit_code, args

Usage:

    python tools/conformance.py --list
    python tools/conformance.py --run /path/to/nexil
    python tools/conformance.py --run nexil --filter 0001
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SUITE = ROOT / "tests" / "conformance"


def cases() -> list[Path]:
    if not SUITE.is_dir():
        return []
    return sorted(p for p in SUITE.iterdir() if p.is_dir() and not p.name.startswith("_"))


def load_meta(case: Path) -> dict:
    meta_file = case / "meta.toml"
    if not meta_file.is_file():
        return {}
    with meta_file.open("rb") as handle:
        return tomllib.load(handle)


def validate() -> int:
    problems = 0
    found = cases()
    if not found:
        print("no cases found in tests/conformance", file=sys.stderr)
        return 1
    for case in found:
        program = case / "main.kryth"
        expected = case / "expected.txt"
        if not program.is_file():
            print(f"{case.name}: missing main.kryth", file=sys.stderr)
            problems += 1
        if not expected.is_file():
            print(f"{case.name}: missing expected.txt", file=sys.stderr)
            problems += 1
        meta = load_meta(case)
        mode = meta.get("mode", "vm")
        if mode not in {"vm", "aot", "jit", "hybrid"}:
            print(f"{case.name}: unknown mode {mode!r}", file=sys.stderr)
            problems += 1
        if not case.name[:4].isdigit():
            print(f"{case.name}: name must start with a 4-digit id", file=sys.stderr)
            problems += 1
    print(f"{len(found)} case(s), {problems} problem(s)")
    return 1 if problems else 0


def run(nexil: str, pattern: str | None) -> int:
    failures = 0
    selected = [c for c in cases() if pattern is None or pattern in c.name]
    for case in selected:
        meta = load_meta(case)
        mode = meta.get("mode", "vm")
        expected_code = int(meta.get("exit_code", 0))
        args = [nexil, "run", f"--mode={mode}", "main.kryth"]
        try:
            result = subprocess.run(
                args, cwd=case, capture_output=True, text=True, timeout=60
            )
        except (OSError, subprocess.TimeoutExpired) as error:
            print(f"FAIL {case.name}: {error}")
            failures += 1
            continue
        expected = (case / "expected.txt").read_text(encoding="utf-8")
        if result.stdout != expected:
            print(f"FAIL {case.name}: stdout mismatch")
            print(f"  expected: {expected!r}")
            print(f"  actual:   {result.stdout!r}")
            failures += 1
        elif result.returncode != expected_code:
            print(f"FAIL {case.name}: exit {result.returncode}, expected {expected_code}")
            failures += 1
        else:
            print(f"ok   {case.name}")
    total = len(selected)
    print(f"\n{total - failures}/{total} passed")
    return 1 if failures else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list", action="store_true", help="validate the suite layout")
    parser.add_argument("--run", metavar="NEXIL", help="path to a nexil binary")
    parser.add_argument("--filter", metavar="SUBSTRING", help="only run matching cases")
    args = parser.parse_args()
    if args.run:
        return run(args.run, args.filter)
    return validate()


if __name__ == "__main__":
    raise SystemExit(main())
