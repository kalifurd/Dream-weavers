#!/usr/bin/env python3
"""Gate 0: back up, verify and restore the No Man's Sky save folder.

  snapshot  Zip the whole save root (%APPDATA%\\HelloGames\\NMS) into backups/
            with a manifest of SHA-256 hashes for every file.
  verify    Compare the live save folder against a snapshot manifest. Use it
            after each test session: accountdata.hg and your main save slots
            must be unchanged.
  restore   Put a snapshot back. Takes a fresh safety snapshot first.
  list      List snapshots.

Close NMS before snapshot or restore. Turn off Steam Cloud for NMS during
development, or Steam may sync files behind your back.

Usage:
  python3 tools/backup_restore/nms_backup.py snapshot --label before-gate1
  python3 tools/backup_restore/nms_backup.py verify --snapshot backups/<name>.zip [--only accountdata.hg]
  python3 tools/backup_restore/nms_backup.py restore --snapshot backups/<name>.zip
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_BACKUPS = ROOT / "backups"
MANIFEST = "btv-manifest.json"


def default_save_root() -> Path:
    appdata = os.environ.get("APPDATA")
    if appdata:
        return Path(appdata) / "HelloGames" / "NMS"
    return Path.home() / "Library" / "Application Support" / "HelloGames" / "NMS"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def hash_tree(root: Path) -> dict[str, str]:
    return {p.relative_to(root).as_posix(): sha256(p) for p in sorted(root.rglob("*")) if p.is_file()}


def nms_running() -> bool:
    try:
        if os.name == "nt":
            out = subprocess.run(["tasklist", "/FI", "IMAGENAME eq NMS.exe"], capture_output=True, text=True).stdout
            return "NMS.exe" in out
        out = subprocess.run(["pgrep", "-f", "NMS"], capture_output=True, text=True).stdout
        return bool(out.strip())
    except OSError:
        return False


def snapshot(save_root: Path, backups: Path, label: str = "") -> Path:
    if not save_root.exists():
        raise SystemExit(f"save root {save_root} not found")
    backups.mkdir(parents=True, exist_ok=True)
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    name = f"nms-{stamp}" + (f"-{label}" if label else "")
    zpath = backups / f"{name}.zip"
    hashes = hash_tree(save_root)
    manifest = {"created": stamp, "label": label, "save_root": str(save_root), "files": hashes}
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in hashes:
            z.write(save_root / rel, rel)
        z.writestr(MANIFEST, json.dumps(manifest, indent=1))
    # Check the archive matches what we hashed.
    with zipfile.ZipFile(zpath) as z:
        for rel, h in hashes.items():
            if hashlib.sha256(z.read(rel)).hexdigest() != h:
                raise SystemExit(f"backup verification failed on {rel}; do not trust {zpath}")
    print(f"snapshot {zpath} ({len(hashes)} files, verified)")
    return zpath


def read_manifest(zpath: Path) -> dict:
    with zipfile.ZipFile(zpath) as z:
        return json.loads(z.read(MANIFEST))


def verify(save_root: Path, zpath: Path, only: list[str] | None = None) -> int:
    old = read_manifest(zpath)["files"]
    new = hash_tree(save_root)
    if only:
        keep = lambda k: any(k == o or k.endswith("/" + o) for o in only)
        old = {k: v for k, v in old.items() if keep(k)}
        new = {k: v for k, v in new.items() if keep(k)}
    changed = sorted(k for k in old.keys() & new.keys() if old[k] != new[k])
    added = sorted(new.keys() - old.keys())
    removed = sorted(old.keys() - new.keys())
    for label, items in (("CHANGED", changed), ("ADDED", added), ("REMOVED", removed)):
        for k in items:
            print(f"{label:8} {k}")
    # Exact file name only: mf_accountdata.hg is a small metadata file the game rewrites freely.
    acct = [k for k in changed + removed if k.rsplit("/", 1)[-1] == "accountdata.hg"]
    if acct:
        print("!! accountdata.hg differs from the snapshot. Stop and check before playing further.")
    if not (changed or added or removed):
        print("identical to snapshot")
    return 1 if acct else 0


def restore(save_root: Path, zpath: Path, backups: Path) -> None:
    safety = snapshot(save_root, backups, "pre-restore") if save_root.exists() else None
    tmp = save_root.with_name(save_root.name + ".btv-restoring")
    if tmp.exists():
        shutil.rmtree(tmp)
    with zipfile.ZipFile(zpath) as z:
        names = [n for n in z.namelist() if n != MANIFEST]
        z.extractall(tmp, names)
    if save_root.exists():
        shutil.rmtree(save_root)
    tmp.rename(save_root)
    print(f"restored {zpath} -> {save_root}" + (f" (safety snapshot: {safety})" if safety else ""))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("action", choices=["snapshot", "verify", "restore", "list"])
    ap.add_argument("--save-root", type=Path, default=default_save_root())
    ap.add_argument("--backups", type=Path, default=DEFAULT_BACKUPS)
    ap.add_argument("--snapshot", type=Path)
    ap.add_argument("--label", default="")
    ap.add_argument("--only", nargs="*", help="verify only these file names, e.g. accountdata.hg")
    ap.add_argument("--force", action="store_true", help="skip the NMS-running check")
    args = ap.parse_args(argv)

    if args.action == "list":
        for p in sorted(args.backups.glob("*.zip")):
            print(p)
        return 0
    if args.action in ("snapshot", "restore") and not args.force and nms_running():
        raise SystemExit("NMS looks like it is running; close it first (or --force)")
    if args.action == "snapshot":
        snapshot(args.save_root, args.backups, args.label)
        return 0
    if not args.snapshot:
        raise SystemExit("--snapshot is required")
    if args.action == "verify":
        return verify(args.save_root, args.snapshot, args.only)
    restore(args.save_root, args.snapshot, args.backups)
    return 0


if __name__ == "__main__":
    sys.exit(main())
