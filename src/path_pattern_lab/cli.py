from __future__ import annotations

import argparse
import fnmatch
from pathlib import PurePosixPath

SAMPLE_PATHS = [
    "src/app.py",
    "src/lib/helpers.py",
    "tests/test_app.py",
    "README.md",
    "assets/logo.svg",
    "src/windows\\paths.py",
]


def compare(path: str, pattern: str) -> tuple[bool, bool]:
    normalized = path.replace("\\", "/").lstrip("./")
    return (
        fnmatch.fnmatchcase(normalized, pattern),
        PurePosixPath(normalized).match(pattern),
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compare fnmatch and pathlib matching for a list of paths."
    )
    parser.add_argument("--pattern", required=True, help="Pattern to compare, e.g. '**/*.py'")
    parser.add_argument("paths", nargs="*", help="Paths to test (sample paths are used when omitted)")
    args = parser.parse_args()

    paths = args.paths or SAMPLE_PATHS
    print(f"Pattern: {args.pattern}\n")
    print(f"{'PATH':38} {'FNMATCH':10} {'PATHLIB':10}")
    print("-" * 62)
    for path in paths:
        fnmatch_result, pathlib_result = compare(path, args.pattern)
        print(f"{path.replace(chr(92), '/'):38} {str(fnmatch_result):10} {str(pathlib_result):10}")

    print("\nNote: these APIs have different semantics; choose the one matching your use case.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
