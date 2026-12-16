#!/usr/bin/env python3
"""Apply the Batch 31 source delta to an exact Batch 30 Unity project."""
from __future__ import annotations
import argparse
import csv
import hashlib
import subprocess
import sys
from pathlib import Path

SCRIPT_ROOT = Path(__file__).resolve().parents[1]
PATCH_PATH = SCRIPT_ROOT / "BATCH_31_SOURCE_OVERLAY.patch"
DELTA_PATH = SCRIPT_ROOT / "BATCH_31_FILE_DELTA.csv"

def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, default=Path.cwd(), help="Batch 30 project root to patch")
    args = parser.parse_args()
    target = args.target.resolve()
    if not PATCH_PATH.is_file() or not DELTA_PATH.is_file():
        print("ERROR: Batch 31 patch or file-delta manifest is missing.", file=sys.stderr)
        return 2
    if not target.is_dir():
        print(f"ERROR: target directory does not exist: {target}", file=sys.stderr)
        return 2
    problems = []
    with DELTA_PATH.open("r", encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    for row in rows:
        relative = Path(row["path"])
        current = target / relative
        if row["status"] == "modified":
            if not current.is_file():
                problems.append(f"missing Batch30 parent file: {relative}")
            elif sha256(current) != row["batch30_sha256"]:
                problems.append(f"Batch30 parent SHA mismatch: {relative}")
        elif row["status"] == "added" and current.exists():
            problems.append(f"new Batch31 file already exists in target: {relative}")
    if problems:
        print("Preflight failed; no files were changed:", file=sys.stderr)
        for problem in problems:
            print(" - " + problem, file=sys.stderr)
        return 3
    check = subprocess.run(["git", "-C", str(target), "apply", "--check", str(PATCH_PATH)], capture_output=True, text=True)
    if check.returncode != 0:
        print("git apply --check failed; no files were changed:", file=sys.stderr)
        print(check.stderr or check.stdout, file=sys.stderr)
        return check.returncode or 4
    apply = subprocess.run(["git", "-C", str(target), "apply", str(PATCH_PATH)], capture_output=True, text=True)
    if apply.returncode != 0:
        print("git apply failed:", file=sys.stderr)
        print(apply.stderr or apply.stdout, file=sys.stderr)
        return apply.returncode or 5
    print(f"Batch 31 source overlay applied successfully to: {target}")
    print(f"Updated paths: {len(rows)}. Verify with the Batch 31 audit after application.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
