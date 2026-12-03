#!/usr/bin/env python3
"""Build The Dreamers' offline season cache file.

Takes an official season cache JSON as a structural template (for example
patched/15_AQUARIUS_REDUX_2_SEASON_DATA_CACHE.JSON from the NMS Expedition
Generator), replaces its identity, text and milestones with ours from
expedition/season.json + expedition/text/en.json, strips every reward, and
writes build/SEASON_DATA_CACHE_S22.JSON.

We never commit or redistribute the template. See expedition/templates/README.md.

Usage:
  python3 tools/build_season.py --template expedition/templates/AQUARIUS_R2.JSON --profile gate1
  python3 tools/build_season.py --template ... --profile full --text-mode keys

Text modes (Gate 2 decides which one works in-game):
  keys          ^DREAMERS_P1M1_T style loc keys. Needs a language pak with our strings.
  raw           ^<English text>. Tests whether raw strings display.
  raw-noprefix  <English text> with no ^ prefix.

Standard library only.
"""
from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SEASON = ROOT / "expedition" / "season.json"
DEFAULT_TEXT = ROOT / "expedition" / "text" / "en.json"
DEFAULT_OUT = ROOT / "build" / "SEASON_DATA_CACHE_S22.JSON"
MISSION_LIST = ROOT / "docs" / "feasibility" / "mission-ids.tsv"

EMPTY = "^"
# Reward-bearing fields on a milestone or the season that must stay empty.
# Official phase/final rewards include GcRewardUnlockSeasonReward (account-wide).
MILESTONE_REWARD_FIELDS = ("Reward", "RewardSwitchAlt")
SEASON_REWARD_FIELDS = ("FinalReward", "FinalRewardSwitchAlt")


class BuildError(Exception):
    pass


def load_json(path: Path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def known_missions(path: Path = MISSION_LIST) -> set[str]:
    if not path.exists():
        return set()
    with open(path, encoding="utf-8", newline="") as f:
        return {row["mission"] for row in csv.DictReader(f, delimiter="\t")}


class Text:
    """Resolves our string keys into the form the chosen text mode needs.

    Template fields differ: some carry a ^ prefix (string IDs), some don't. `put`
    keeps whatever convention the template field already uses, except in
    raw-noprefix mode, which never adds one.
    """

    def __init__(self, strings: dict, mode: str):
        if mode not in ("keys", "raw", "raw-noprefix"):
            raise BuildError(f"unknown text mode {mode!r}")
        self.strings = strings
        self.mode = mode
        self.missing: list[str] = []

    def value(self, key: str, upper: bool = False) -> str:
        if self.mode == "keys":
            return key + ("_U" if upper else "")
        if key not in self.strings:
            self.missing.append(key)
            v = key
        else:
            v = self.strings[key]
        return v.upper() if upper else v

    def put(self, obj: dict, field: str, key: str, upper: bool = False) -> None:
        prefixed = str(obj.get(field, "^")).startswith("^") and self.mode != "raw-noprefix"
        obj[field] = ("^" if prefixed else "") + self.value(key, upper)


def find_templates(template: dict) -> tuple[dict, dict, dict | None]:
    """Return (plain milestone, stage-control milestone, rendezvous milestone or None)."""
    plain = stage = rdv = None
    for st in template.get("Stages", []):
        for m in st.get("Milestones", []):
            if m.get("IsStageControl") or m.get("Mission", "").lstrip("^").startswith("STAGE"):
                stage = stage or m
            elif m.get("IsRendezvous"):
                rdv = rdv or m
            else:
                plain = plain or m
    if plain is None or stage is None:
        raise BuildError("template has no plain milestone or no STAGE milestone")
    return plain, stage, rdv


def select_milestones(season: dict, profile_name: str) -> dict[str, dict]:
    profiles = season.get("profiles", {})
    if profile_name not in profiles:
        raise BuildError(f"unknown profile {profile_name!r}; have {sorted(profiles)}")
    profile = profiles[profile_name]
    wanted = profile["milestones"]
    overrides = profile.get("overrides", {})
    all_ids = [m["id"] for st in season["stages"] for m in st["milestones"]]
    if wanted != "*":
        unknown = set(wanted) - set(all_ids)
        if unknown:
            raise BuildError(f"profile {profile_name} names unknown milestones {sorted(unknown)}")
    chosen = {}
    for st in season["stages"]:
        for m in st["milestones"]:
            if wanted == "*" or m["id"] in wanted or m.get("stage_control"):
                chosen[m["id"]] = {**m, **overrides.get(m["id"], {})}
    return chosen


def build(template: dict, season: dict, strings: dict, profile: str = "gate1",
          text_mode: str = "raw", missions: set[str] | None = None,
          allow_todo: bool = False) -> tuple[dict, list[str]]:
    """Return (season cache dict, warnings)."""
    warnings: list[str] = []
    t = Text(strings, text_mode)
    out = copy.deepcopy(template)
    plain_tpl, stage_tpl, rdv_tpl = find_templates(template)
    meta = season["season"]

    prefix = meta.get("key_prefix", "BTV")
    out["_generatedBy"] = "The Dreamers tools/build_season.py (unofficial; template structure from an official season)"
    for field in ("SeasonId", "SeasonNumber"):
        out[field] = meta["season_id"]
    out["DisplayNumber"] = meta.get("display_number", meta["season_id"])
    out["EndTimeUTC"] = meta["end_time_utc"]
    t.put(out, "Description", meta["description_key"])
    t.put(out, "Summary", meta["summary_key"])
    t.put(out, "SeasonName", meta["name_key"])
    t.put(out, "SeasonNameUpper", meta["name_key"], upper=True)
    t.put(out, "MainMissionTitle", meta["main_mission_title_key"])
    t.put(out, "MainMissionMessage", meta["main_mission_message_key"])

    intro = meta["intro"]
    for box_name in ("InitialJoaoBox", "InitialJoaoBoxNoMainSave"):
        box = out.get(box_name)
        if not isinstance(box, dict):
            continue
        t.put(box, "Title", intro["title_key"])
        t.put(box, "Description", intro["description_key"])
        points = box.get("Points") or []
        point_tpl = copy.deepcopy(points[0]) if points else {"PointState": "Statement", "InsertItemName": EMPTY}
        box["Points"] = []
        for key in intro["points"]:
            p = copy.deepcopy(point_tpl)
            t.put(p, "Text", key)
            box["Points"].append(p)

    chosen = select_milestones(season, profile)
    stages_out = []
    for s_idx, st in enumerate(season["stages"]):
        rows = [m for m in st["milestones"] if m["id"] in chosen]
        rows = [chosen[m["id"]] for m in rows]
        if not rows or not rows[-1].get("stage_control"):
            rows.append({"id": f'{st["key"]}_STAGE', "mission": f"STAGE{s_idx + 1}",
                         "stage_control": True, "amount": 1})
        milestones = []
        for m_idx, row in enumerate(rows):
            mission = row["mission"]
            param = row.get("param", "")
            if param.startswith("TODO") and not allow_todo:
                raise BuildError(f'{row["id"]}: param {param} not filled in (use --allow-todo to build anyway)')
            if missions and mission not in missions:
                warnings.append(f'{row["id"]}: mission {mission} not seen in current generator files')
            if row.get("stage_control"):
                base = stage_tpl
            elif row.get("rendezvous") and rdv_tpl is not None:
                base = rdv_tpl
            else:
                base = plain_tpl
            ms = copy.deepcopy(base)
            key = f'{prefix}_{row["id"]}'
            ms["Mission"] = "^" + mission
            t.put(ms, "Title", key + "_T")
            t.put(ms, "TitleUpper", key + "_T", upper=True)
            t.put(ms, "Description", key + "_D")
            t.put(ms, "DescriptionDone", key + "_DD")
            ms["Amount"] = row.get("amount", 1)
            ms["IdToUseInMissionData"] = "^" + param if param else EMPTY
            ms["StageIndex"] = s_idx
            ms["MilestoneIndex"] = m_idx
            ms["IsStageControl"] = bool(row.get("stage_control"))
            ms["IsRendezvous"] = bool(row.get("rendezvous"))
            for f in MILESTONE_REWARD_FIELDS:
                ms[f] = EMPTY
            ms["RewardDescription"] = ""
            milestones.append(ms)
        stage_out = {"Title": "^", "Description": "^"}
        t.put(stage_out, "Title", st["title_key"])
        t.put(stage_out, "Description", st["description_key"])
        stage_out["Milestones"] = milestones
        stages_out.append(stage_out)
    out["Stages"] = stages_out

    for f in SEASON_REWARD_FIELDS:
        out[f] = EMPTY
    out["FinalRewardDescription"] = ""

    if t.missing:
        warnings.append("missing text keys: " + ", ".join(sorted(set(t.missing))))
    warnings.extend(long_text_warnings(out))
    check_rewards(out)
    return out, warnings


# Gate 1 (2026-11-28, build 26924890): these fields are fixed-size in game and show
# only the first 31 visible characters (the ^ prefix doesn't count). Gate 2: the cut
# happens before %CURRENT%/%AMOUNT% are filled in, so tokens count at full length.
FIXED_TEXT_LIMIT = 31
FIXED_SEASON_FIELDS = ("Description",)
FIXED_MILESTONE_FIELDS = ("Description", "DescriptionDone")


def long_text_warnings(cache: dict) -> list[str]:
    def too_long(v) -> bool:
        return isinstance(v, str) and len(v.lstrip("^")) > FIXED_TEXT_LIMIT

    out = [f"season.{f} is over {FIXED_TEXT_LIMIT} chars and will be cut off in game"
           for f in FIXED_SEASON_FIELDS if too_long(cache.get(f))]
    for st in cache.get("Stages", []):
        for m in st.get("Milestones", []):
            for f in FIXED_MILESTONE_FIELDS:
                if too_long(m.get(f)):
                    out.append(f'{m.get("Mission")}.{f} is over {FIXED_TEXT_LIMIT} chars and will be cut off in game')
    return out


def check_rewards(cache: dict) -> None:
    """Fail if any reward field is non-empty. This is the main account-safety gate."""
    bad = [f for f in SEASON_REWARD_FIELDS if cache.get(f, EMPTY) not in (EMPTY, "")]
    for st in cache.get("Stages", []):
        for m in st.get("Milestones", []):
            for f in MILESTONE_REWARD_FIELDS:
                if m.get(f, EMPTY) not in (EMPTY, ""):
                    bad.append(f'{m.get("Mission")}.{f}={m[f]}')
    if bad:
        raise BuildError("non-empty rewards would be written: " + "; ".join(bad))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--template", required=True, type=Path, help="official season cache JSON to use as structure")
    ap.add_argument("--season", type=Path, default=DEFAULT_SEASON)
    ap.add_argument("--text", type=Path, default=DEFAULT_TEXT)
    ap.add_argument("--profile", default="gate1")
    ap.add_argument("--text-mode", default="raw", choices=["keys", "raw", "raw-noprefix"])
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--allow-todo", action="store_true", help="build even if some params are TODO placeholders")
    args = ap.parse_args(argv)

    try:
        cache, warnings = build(load_json(args.template), load_json(args.season), load_json(args.text),
                                profile=args.profile, text_mode=args.text_mode,
                                missions=known_missions(), allow_todo=args.allow_todo)
    except BuildError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    for w in warnings:
        print(f"warning: {w}", file=sys.stderr)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    data = json.dumps(cache, indent=1, ensure_ascii=False).encode("utf-8")
    args.out.write_bytes(data)
    n = sum(len(s["Milestones"]) for s in cache["Stages"])
    print(f"wrote {args.out} ({n} milestones, profile={args.profile}, text={args.text_mode}, "
          f"sha256={hashlib.sha256(data).hexdigest()[:16]})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
