# The Dreamers: milestone map (draft v0.2)

Status: DRAFT. 5 phases x 4 milestones = 20 (4/phase confirmed by Brad).
Rewards: every phase and final reward is `^` (no official reward IDs, no item transfers).

## Save target

Slot 4, "EXPEDITION - test2" (`save7.hg`, Steam storage, `%APPDATA%\HelloGames\NMS\st_<steamid>`). Back it up with `nms_backup.py snapshot` before any install, and verify `accountdata.hg` is unchanged afterwards.

## How to read this

- **Mission IDs are real.** Every ID below is taken from `docs/feasibility/mission-ids.tsv` in Beneath-the-Void (425 IDs read from the generator's official expedition files; the "Used in" column is expedition numbers).
- **Real is not the same as tested.** An ID existing in an official season doesn't prove it completes in a custom season on 7.15. Only `DIVE_DEEP` has been shown to work in a Beneath the Void test. Everything else is "candidate" until Gate 1.
- Amounts are starting guesses (official values where one exists). Tune them in test.
- Each phase also gets an auto-appended `STAGEn` control milestone from the builder (so the player sees 4 + a phase marker). Not counted in the 20.
- Inline titles are <=31 chars (count in brackets). Long text goes in `DREAMERS_P<phase>_M<n>_LONG` keys (language mod). Text key style follows Beneath the Void (`BTV_P1_TITLE` -> `DREAMERS_P1_TITLE`).
- Avoid story-bound IDs (`S10_*`, `S12_*`, `S16_*`, `ROGUE_*`, `SPOOKY_*`), community/multiplayer ones, and deep-space anomaly ones (all noted as flaky offline in the BTV feasibility doc).

---

## Phase I: The Silence
*Loneliness. You wake somewhere empty, and the only signal is music.*

| # | Inline title | Mission / param / amount | Used in | Fallback | `_LONG` draft |
|---|---|---|---|---|---|
| 1 | Wake on the Silent World [24] | `FIND_SHIP` / 1 | many (01,04,05...) | `S9_FIND_SHIP` | Nothing here answers you. Wind, dust, and the sound of your own breathing. Find your ship. |
| 2 | Find the Singing Structure [26] | `VISIT_RUINS` / 1 | 02,13,16 | `VISIT_ANY` | The signal is not a call for help. It has no coordinates and no plea. Something old is humming, and you are the first to hear it. |
| 3 | Listen to the Fragment [22] | `VISIT_TOWER` / 1 ("raise a signal") | 13 | `SIGNAL_BOOSTER` / 1 | A melody, eleven notes long, then silence. It stops in the middle of a phrase. Whoever wrote it meant to come back. |
| 4 | Leave the Silence Behind [24] | `LEAVE_SYSTEM` / 1 | many | `LEAVE_PLANET` / 1 | The fragment carries a direction, the way a song carries a mood. You follow it, because there is nothing else to follow. |

## Phase II: Echoes of Yesterday
*Archaeology. Gardens, monuments, settlements; a culture takes shape.*

| # | Inline title | Mission / param / amount | Used in | Fallback | `_LONG` draft |
|---|---|---|---|---|---|
| 1 | Walk the Abandoned Garden [25] | `W_PLANET_LUSH` / 80 ("paradise quotient over 80%") | 11 | `BASIC_SCAN_PLA` / 5 | Someone planted this in rows, in colours that make no sense for survival. It has outlived whoever planted it. |
| 2 | Record a Drowned Monument [25] | `DIVE_DEEP` / 60 (**proven**; Amount = depth units) | 06,11,15 | `UNWLOOT` / 1 | They built where almost no one would look. That was the point. Some things are made to be found, not seen. |
| 3 | Read the Memory Stones [22] | `RUIN_LOOT` / 3 | 18 | `PROC_PRODS` / 3 | Stones that remember. No walls, no armoury, only rooms facing outward, toward the sky. The Korvax logs flag it as an inefficient design. |
| 4 | Piece Together Their Culture [28] | `WORDS_ALL` / 15 | 01,02,12 | `WORDS_EXP` + `WORDS_TRA` + `WORDS_WAR` (one each) | A people of every kind, in every shape. The Gek tell stories of them. The Vy'keen call it curiosity. Something larger is still missing. |

## Phase III: The Unfinished Symphony
*Mystery deepens. They knew it was ending, and kept creating.*

| # | Inline title | Mission / param / amount | Used in | Fallback | `_LONG` draft |
|---|---|---|---|---|---|
| 1 | Unearth Unfinished Works [24] | `GOT_BURIED_PROP` / 3 | 02,03,06,07,09,12 | `VISIT_RUINS` / 1 | The scaffolds are still up. A tool lies where it was put down. Nobody came back to finish. |
| 2 | Catalogue Unfinished Life [25] | `CRE_WEIRD` / 1 | 02,05,11,12,16 | `BASIC_SCAN_CRE` / 10 | Not weapons, not livestock. Creatures designed to be beautiful and then left to wander. |
| 3 | Cross the Quiet Between Stars [29] | `DISC_SYSTEM` / 3 | 01,02 | `DISC_WAYPOINT` / 16 | Every site you find carries another bar of the same song, as if it were being passed hand to hand across the galaxy. |
| 4 | Hear the Second Movement [24] | `PROC_PRODS` / 3 ("collect ancient artifacts") | 01,09,11,12 | `ANALYSE_PROP` / 1 | The song has no ending, and was never meant to. The last bars were left blank for someone else. |

## Phase IV: The Last Dream
*Revelation. The final message, and what the unfinished works mean.*

| # | Inline title | Mission / param / amount | Used in | Fallback | `_LONG` draft |
|---|---|---|---|---|---|
| 1 | Follow the Final Signal [23] | `PARTY_PLANET1` / 600 (rendezvous; needs ScanEvent/UA target) | many | `DISC_WAYPOINT` / 16 | The last transmission is the loudest, and the most calm. |
| 2 | Descend to the Last Chamber [27] | `DIVE_DEEP` / 150 (**proven**; tune: deeper than Phase II) | 06,11,15 | `DIVE_WATERWORLD` / 1001 | They did not hide it. They put it where only someone who truly wanted to know would go. |
| 3 | Receive the Last Message [24] | `MEDITATION` / 60 ("Be calm", seconds) | 13,16 | `VISIT_TOWER` / 1 | See `DREAMERS_FINAL_TRANSMISSION_LONG`. |
| 4 | Accept What Cannot Last [23] | `SPACE_STATION` / 1 | 03 | `S13_STATION` / 1 | You expected an answer. You got a permission. Unfinished is not the same as failed. |

### Final transmission (language-mod key `DREAMERS_FINAL_TRANSMISSION_LONG`)

> We did not build because we believed our works would last forever.
> We built because, for one brief moment in eternity, something existed that otherwise never would have.
> And that was enough.
> Dream on, Traveller.

Also load it as the Phase V intro/`STAGE5` description if the milestone text can't carry it (Gate 3).

## Phase V: The Dream Continues
*Belonging. You don't defeat anything. You make something.*

**This is the riskiest phase** because NMS has no "make something beautiful" objective. The best native approximations are plant, build and name milestones. All three need Gate 1 testing.

| # | Inline title | Option A (preferred) | Option B | Option C |
|---|---|---|---|---|
| 1 | Plant Something New [19] | `FARMER` / 20 (farm plants) | `FARM_N_CRAFT` / `FARMPROD6` (param: a product ID) | `BUILD_PART` / garden part (ID TBD) |
| 2 | Raise a Monument [16] | `BUILD_PART` / decorative part ID **TBD** (BTV used `HOLO_DISCO_0`, exp 11,12, as a proven *shape*; check the part table for a statue/monument piece) | `BUILD_MULTI` / 1 ("Grow your base") | `BUILD_BASE` / 1 |
| 3 | Compose a Melody [16] | `BUILD_PART` / sound-making part ID **TBD** (e.g. a music/speaker base part) | `BUILD_PART` / `HOLO_DISCO_0` | `MEDITATION` / 60 (weakest, no creation) |
| 4 | Dream On, Traveller [19] | `DISCO_NAME` / 1 ("Rename a discovery"; exp 17 "Legacy"; leaves your name on something new) | `BUILD_MULTI` / 1 | `BUILD_BASE` / 1 |

Caveats:
- **`BUILD_PART` needs a real part ID.** I can't see the base-part tables from here. Look them up with MBINCompiler (`BASEBUILDINGOBJECTSTABLE`) or ask Brad for an existing in-game part name.
- **ByteBeat has no native completion signal.** If no sound part fits, #3 falls back to a `BUILD_PART` or `MEDITATION`.
- **`FARMER` / 20** was proven in official seasons (01, 11), but "farm 20 plants" is a chore, not a creative act. Consider 5.
- **`DISCO_NAME` is the best fit for the "final act"** if it works: it's a player-authored mark. Test that it completes in a custom season.

`_LONG` drafts (shared across options):

1. *Plant Something New:* "They left their gardens unfinished. You plant the next row."
2. *Raise a Monument:* "It does not need to be useful. It needs to exist."
3. *Compose a Melody:* "Eleven notes, and then yours. The song was never meant to end."
4. *Dream On, Traveller:* "No one will ask why you made it. That is the answer."

---

## Reusable from Beneath the Void

Repo: https://github.com/kalifurd/Beneath-the-Void (cloned locally; not changed).

| File | Use |
|---|---|
| `tools/build_season.py` | `season.json` + `text/en.json` + template -> `SEASON_DATA_CACHE_S22.JSON`. Refuses non-empty rewards. |
| `tools/install_season.py` | install/restore the cache file |
| `tools/backup_restore/nms_backup.py` | snapshot/verify/restore saves (`accountdata.hg` check) |
| `tools/check_integrity.py` + `collab/MANIFEST.sha256` | flag changes Claude didn't make |
| `docs/feasibility/mission-ids.tsv` | the 425-ID table used above |
| `expedition/season.json` | schema example: `stages[].milestones[]` with `id`, `mission`, `param`, `amount`, `score`, `notes`, `rendezvous` |
| `tests/test_build_season.py` | builder tests |

Template: the builder takes an official season file (`AQUARIUS_R2.JSON`) from `expedition/templates/`, which is git-ignored. Brad needs to supply it locally (generator output).

## Open questions for Brad

1. Which Phase V options to test first (my suggestion: `FARMER`, `BUILD_PART` for #2/#3, `DISCO_NAME` for #4).
2. Should I copy the helper scripts into this repo now, or keep them in Beneath-the-Void and reference them?
3. `main` doesn't exist yet in Dream-weavers. Push anything to it, or I'll open the PR against whatever you create.

## Status

The Gate 1 build config is in `expedition/season.json` (profiles `gate1`, `gate1b`, `full`). Run steps are in `docs/run-checklist.md`.

## Next steps

1. Gate 1 profile (done, awaiting a run): a tiny season with Phase I plus the Phase V candidates, to see what loads and completes.
2. Look up `BUILD_PART` IDs.
3. Language-mod stub for the `*_LONG` keys and the final transmission.
