nms expedition

# The Dreamers

> *The universe was not made merely to be witnessed.*

An **unofficial**, offline No Man's Sky community expedition, built as a lean native data mod for PC/Steam. Not affiliated with or endorsed by Hello Games. It grants no official expedition rewards.

**Status:** draft. The Gate 1 profile is ready to test. See [docs/run-checklist.md](docs/run-checklist.md) (Windows) and [design/milestones.md](design/milestones.md) (the 5 x 4 milestone map).

## Layout

```
expedition/
  season.json     5 phases x 4 milestones, profiles gate1 / gate1b / full
  text/en.json    every string: titles, done-text, *_LONG story text, final transmission
  templates/      local-only official season file used as structure (git-ignored)
tools/
  build_season.py     season.json + text + template -> build/SEASON_DATA_CACHE_S22.JSON
  install_season.py   copy into the NMS cache folder, and put the original back
  backup_restore/     save snapshot / verify / restore
  check_integrity.py  flags changes Claude didn't make (see collab/)
tests/            python -m unittest discover -s tests
docs/feasibility/mission-ids.tsv   425 native mission IDs (from Beneath the Void)
design/           milestone map
collab/           notes area for other collaborators
```

The tools are adapted from [Beneath the Void](https://github.com/kalifurd/Beneath-the-Void) (season ID 901 here, so it never collides with that mod's 900).

## Safety rules

- Rewards are all empty. The builder refuses to write any non-empty reward, and `accountdata.hg` must stay unchanged.
- Take a fresh save snapshot before any install.
- Play with Steam in **Offline mode** and with a firewall rule blocking `NMS.exe`. Going online replaces the cache file with the live official season.
- Restore Beneath the Void (if installed) before installing this one. The installer refuses otherwise.

## Collaboration

Only Claude changes the project. Other collaborators leave notes in `collab/notes/`. See [collab/README.md](collab/README.md).
