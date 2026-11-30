#!/usr/bin/env python3
"""Run the ASO linter on listing JSON files changed in a pull request."""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_INVALID_EXAMPLE = "listing-before.json"


def load_linter_fields() -> set[str]:
    spec = importlib.util.spec_from_file_location("aso_lint", ROOT / "scripts" / "aso_lint.py")
    if spec is None or spec.loader is None:
        raise RuntimeError("Could not load scripts/aso_lint.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return set(module.FIELDS)


def changed_json_files(base: str, head: str) -> list[Path]:
    result = subprocess.run(
        ["git", "diff", "--name-only", "-z", "--diff-filter=ACMR", base, head],
        cwd=ROOT,
        check=True,
        capture_output=True,
    )
    paths = (Path(name) for name in result.stdout.decode("utf-8").split("\0") if name)
    return sorted(path for path in paths if path.suffix.casefold() == ".json")


def main() -> int:
    if len(sys.argv) != 3:
        print("Usage: python scripts/lint_changed_listings.py <base-sha> <head-sha>", file=sys.stderr)
        return 2

    fields = load_linter_fields()
    files = changed_json_files(sys.argv[1], sys.argv[2])
    if not files:
        print("No changed JSON files to inspect.")
        return 0

    linted = 0
    failures = 0
    for relative_path in files:
        path = ROOT / relative_path
        if not path.is_file():
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8-sig"))
        except (OSError, json.JSONDecodeError) as exc:
            print(f"Invalid JSON in {relative_path}: {exc}", file=sys.stderr)
            failures += 1
            continue

        if not isinstance(data, dict):
            if "listing" in path.stem.casefold():
                print(f"Listing file must contain a JSON object: {relative_path}", file=sys.stderr)
                failures += 1
            else:
                print(f"Skipping non-listing JSON: {relative_path}")
            continue

        if relative_path.name == EXPECTED_INVALID_EXAMPLE and relative_path.parent.name == "examples":
            print(f"Skipping intentional failing demonstration fixture: {relative_path}")
            continue
        if not fields.intersection(data):
            if "listing" not in path.stem.casefold():
                print(f"Skipping non-listing JSON: {relative_path}")
                continue

        print(f"Linting {relative_path}")
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "aso_lint.py"), str(path)],
            cwd=ROOT,
            check=False,
        )
        linted += 1
        if result.returncode:
            failures += 1

    if not linted and not failures:
        print("No changed listing JSON files found.")
    print(f"Checked {linted} listing JSON file(s); {failures} failure(s).")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
