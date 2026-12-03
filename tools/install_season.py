#!/usr/bin/env python3
"""Copy a built season cache into the NMS cache folder (and put the old one back).

The game reads SEASON_DATA_CACHE_S22.JSON from
  Steam PC: %APPDATA%\\HelloGames\\NMS\\st_<steamid>\\cache\\
Steam must be in Offline mode when you launch, or the game overwrites the file
with the live official season.

Usage:
  python3 tools/install_season.py install [--cache-dir DIR] [--file build/SEASON_DATA_CACHE_S22.JSON]
  python3 tools/install_season.py restore [--cache-dir DIR]     # put the pre-install file back
  python3 tools/install_season.py where                         # list candidate cache folders

Install keeps the existing file as SEASON_DATA_CACHE_S22.JSON.dreamers-original
(only the first time, so repeated installs never overwrite the real original).
"""
from __future__ import annotations

import argparse
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "SEASON_DATA_CACHE_S22.JSON"
ORIGINAL_SUFFIX = ".dreamers-original"
OTHER_MODS = (".btv-original", ".btv-none")  # Beneath the Void markers


def nms_root() -> Path | None:
    appdata = os.environ.get("APPDATA")
    if appdata:
        return Path(appdata) / "HelloGames" / "NMS"
    mac = Path.home() / "Library" / "Application Support" / "HelloGames" / "NMS"
    return mac if mac.exists() else None


def candidate_cache_dirs() -> list[Path]:
    root = nms_root()
    if not root or not root.exists():
        return []
    dirs = [p / "cache" for p in sorted(root.iterdir()) if p.is_dir() and (p.name.startswith("st_") or p.name == "DefaultUser")]
    if (root / "cache").exists():
        dirs.append(root / "cache")
    return dirs


def resolve_cache_dir(arg: Path | None) -> Path:
    if arg:
        return arg
    dirs = candidate_cache_dirs()
    if len(dirs) == 1:
        return dirs[0]
    found = "\n  ".join(str(d) for d in dirs) or "(none found)"
    raise SystemExit(f"pass --cache-dir; candidates:\n  {found}")


def install(cache_dir: Path, src: Path) -> None:
    if not src.exists():
        raise SystemExit(f"{src} not found; run tools/build_season.py first")
    cache_dir.mkdir(parents=True, exist_ok=True)
    for suffix in OTHER_MODS:
        if (cache_dir / (NAME + suffix)).exists():
            raise SystemExit(f"Beneath the Void is still installed here ({NAME + suffix} exists). "
                             "Restore it first, or the real original season file would be lost.")
    target = cache_dir / NAME
    original = cache_dir / (NAME + ORIGINAL_SUFFIX)
    none_marker = cache_dir / (NAME + ".dreamers-none")
    if not original.exists() and not none_marker.exists():
        if target.exists():
            shutil.copy2(target, original)
            print(f"kept original as {original}")
        else:
            none_marker.write_text("no season cache existed before The Dreamers was installed\n")
    shutil.copy2(src, target)
    print(f"installed {src} -> {target}\nLaunch NMS with Steam in Offline mode.")


def restore(cache_dir: Path) -> None:
    target = cache_dir / NAME
    original = cache_dir / (NAME + ORIGINAL_SUFFIX)
    none_marker = cache_dir / (NAME + ".dreamers-none")
    if original.exists():
        shutil.copy2(original, target)
        original.unlink()
        print(f"restored original season cache to {target}")
    elif none_marker.exists():
        target.unlink(missing_ok=True)
        none_marker.unlink()
        print(f"removed {target} (there was none before install)")
    else:
        raise SystemExit(f"nothing to restore in {cache_dir}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("action", choices=["install", "restore", "where"])
    ap.add_argument("--cache-dir", type=Path)
    ap.add_argument("--file", type=Path, default=ROOT / "build" / NAME)
    args = ap.parse_args(argv)
    if args.action == "where":
        for d in candidate_cache_dirs():
            print(d)
        return 0
    cache_dir = resolve_cache_dir(args.cache_dir)
    install(cache_dir, args.file) if args.action == "install" else restore(cache_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
