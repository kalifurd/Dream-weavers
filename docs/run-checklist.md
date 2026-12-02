# Gate 1 run checklist (Windows)

Run from the repo root in PowerShell, with Python 3.11 or newer. Brad runs these on the PC. Tell Claude what happens at each "Record" line.

Save target: **Slot 4 "EXPEDITION - test2"** (`save7.hg`, Steam storage). Template: `C:\NMS\15_AQUARIUS_REDUX_2_SEASON_DATA_CACHE.JSON` (stays on the PC, never committed).

## Before anything

1. `git pull` on `main`.
2. If Beneath the Void is installed, put it back first: in that repo run `python tools\install_season.py restore`. (This repo's installer refuses to run otherwise.)
3. Steam > NMS > Properties > General: **Steam Cloud off**. Close NMS.

## Back up

```
python tools\backup_restore\nms_backup.py snapshot --label dreamers-baseline
```

The snapshot zips the whole `%APPDATA%\HelloGames\NMS` folder, including Slot 4 (`save7.hg`) and `accountdata.hg`. Copy the zip from `backups\` to another drive too.

## Build and install

```
python tools\build_season.py --template "C:\NMS\15_AQUARIUS_REDUX_2_SEASON_DATA_CACHE.JSON" --profile gate1
python tools\install_season.py install
```

`gate1` builds one milestone per phase (Phase V tests planting: `FARMER`, 5 plants). Expect a warning or two about text lengths; that's fine. If the build errors, send Claude the message.

## Play offline

1. Steam: Offline mode.
2. Windows Defender Firewall: outbound block rule for `NMS.exe`.
3. Launch NMS > Expeditions > **The Dreamers** > start a new expedition. When asked for a slot, choose **Slot 4** (it overwrites the old "test2" test save) or a free one.

Record:
- [ ] Does "The Dreamers" appear on the expedition screen, with readable text?
- [ ] Does it start, and do you see 5 phases?
- [ ] Phase I: `FIND_SHIP`
- [ ] Phase II: `DIVE_DEEP` 20u
- [ ] Phase III: `CRE_WEIRD` (discover 1 exotic creature)
- [ ] Phase IV: `MEDITATION` ("Be calm", 10 s). Does it count?
- [ ] Phase V: `FARMER`, 5 plants. Does it count? This is the first Phase V test.

## Afterwards

```
python tools\install_season.py restore
python tools\backup_restore\nms_backup.py verify --snapshot backups\<dreamers-baseline zip> --only accountdata.hg
```

Pass: `identical to snapshot`. If `accountdata.hg` is flagged, stop and tell Claude.

## Next test

If planting works, or doesn't, rebuild with `--profile gate1b` (same, but Phase V tests `DISCO_NAME`, "rename a discovery") and run again. Text-only rebuilds keep the expedition save, but changing milestones needs a new expedition.

The `full` profile is blocked until the two `BUILD_PART` IDs in `expedition/season.json` (`TODO_MONUMENT_PART_ID`, `TODO_SOUND_PART_ID`) are filled in. If you know a base part name for a monument or an instrument, tell Claude.
