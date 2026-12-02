#!/usr/bin/env python3
"""Detect changes to the repo that Claude did not make.

Rule (Brad, 2026-11-28): only Claude changes this repo. ChatGPT and other
collaborators may only add or edit files under collab/notes/.

Two checks:
  manifest   Every tracked file outside collab/notes/ must match the SHA-256 in
             collab/MANIFEST.sha256. Claude regenerates it with --update as part
             of each of its own commits.
  commits    Every commit in a range that touches files outside collab/notes/
             must carry Claude's "Claude-Session:" trailer.

Usage:
  python3 tools/check_integrity.py                 # manifest check
  python3 tools/check_integrity.py --update        # Claude only: rewrite manifest
  python3 tools/check_integrity.py --commits A..B  # also check commit trailers
Exit code 1 means something needs flagging.
"""
from __future__ import annotations

import argparse
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "collab" / "MANIFEST.sha256"
OPEN_PREFIXES = ("collab/notes/",)
EXCLUDED = {"collab/MANIFEST.sha256"}
TRAILER = "Claude-Session:"


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, check=True).stdout


def guarded(path: str) -> bool:
    return path not in EXCLUDED and not path.startswith(OPEN_PREFIXES)


def current_hashes() -> dict[str, str]:
    files = [f for f in git("ls-files", "-z").split("\0") if f and guarded(f)]
    out = {}
    for f in files:
        p = ROOT / f
        if p.is_file():
            out[f] = hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    return out


def read_manifest() -> dict[str, str]:
    if not MANIFEST.exists():
        return {}
    rows = {}
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            h, path = line.split("  ", 1)
            rows[path] = h
    return rows


def write_manifest(hashes: dict[str, str]) -> None:
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    lines = ["# Written by tools/check_integrity.py --update. Only Claude updates this file."]
    lines += [f"{h}  {p}" for p, h in sorted(hashes.items())]
    MANIFEST.write_text("\n".join(lines) + "\n", encoding="utf-8")


def check_manifest() -> list[str]:
    old, new = read_manifest(), current_hashes()
    problems = [f"changed: {p}" for p in sorted(old.keys() & new.keys()) if old[p] != new[p]]
    problems += [f"added: {p}" for p in sorted(new.keys() - old.keys())]
    problems += [f"removed: {p}" for p in sorted(old.keys() - new.keys())]
    return problems


def check_commits(rng: str) -> list[str]:
    problems = []
    for sha in git("rev-list", "--no-merges", rng).split():
        files = [f for f in git("show", "--name-only", "--format=", sha).splitlines() if f]
        touched = [f for f in files if guarded(f)]
        if touched and TRAILER not in git("show", "-s", "--format=%B", sha):
            author = git("show", "-s", "--format=%an <%ae>", sha).strip()
            problems.append(f"commit {sha[:10]} by {author} changed {', '.join(touched[:5])} without Claude's trailer")
    return problems


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--update", action="store_true")
    ap.add_argument("--commits", metavar="RANGE")
    args = ap.parse_args(argv)
    if args.update:
        write_manifest(current_hashes())
        print(f"manifest updated ({len(read_manifest())} files)")
        return 0
    problems = check_manifest()
    if args.commits:
        problems += check_commits(args.commits)
    for p in problems:
        print("FLAG", p)
    if not problems:
        print("integrity ok")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
