import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import build_season as bs  # noqa: E402

TEMPLATE = json.loads((ROOT / "tests" / "fixtures" / "mini_template.json").read_text())
SEASON = json.loads((ROOT / "expedition" / "season.json").read_text())
TEXT = json.loads((ROOT / "expedition" / "text" / "en.json").read_text())


def all_milestones(cache):
    return [m for st in cache["Stages"] for m in st["Milestones"]]


class BuildSeasonTests(unittest.TestCase):
    def build(self, **kw):
        kw.setdefault("profile", "gate1")
        return bs.build(TEMPLATE, SEASON, TEXT, **kw)

    def test_season_has_20_authored_milestones(self):
        self.assertEqual(sum(len(s["milestones"]) for s in SEASON["stages"]), 20)
        self.assertEqual(len(SEASON["stages"]), 5)

    def test_all_rewards_empty(self):
        cache, _ = self.build(profile="full", allow_todo=True)
        self.assertEqual(cache["FinalReward"], "^")
        for m in all_milestones(cache):
            self.assertEqual(m["Reward"], "^", m["Mission"])

    def test_check_rewards_rejects_official_reward(self):
        cache, _ = self.build()
        cache["Stages"][0]["Milestones"][0]["Reward"] = "^RS_S15_PHASE1"
        with self.assertRaises(bs.BuildError):
            bs.check_rewards(cache)

    def test_every_stage_ends_with_stage_control(self):
        for profile in ("gate1", "gate1b"):
            cache, _ = self.build(profile=profile)
            for i, st in enumerate(cache["Stages"]):
                last = st["Milestones"][-1]
                self.assertTrue(last["IsStageControl"])
                self.assertEqual(last["Mission"], f"^STAGE{i + 1}")

    def test_full_profile_milestone_count(self):
        cache, _ = self.build(profile="full", allow_todo=True)
        # 20 authored + one auto STAGEn per phase
        self.assertEqual(len(all_milestones(cache)), 25)

    def test_todo_params_block_full_build(self):
        with self.assertRaises(bs.BuildError):
            self.build(profile="full")

    def test_indices_and_params(self):
        cache, _ = self.build(profile="full", allow_todo=True)
        for s_idx, st in enumerate(cache["Stages"]):
            for m_idx, m in enumerate(st["Milestones"]):
                self.assertEqual((m["StageIndex"], m["MilestoneIndex"]), (s_idx, m_idx))
        part = [m for m in all_milestones(cache) if m["Mission"] == "^BUILD_PART"][0]
        self.assertEqual(part["IdToUseInMissionData"], "^TODO_MONUMENT_PART_ID")

    def test_profile_overrides_amount(self):
        cache, _ = self.build(profile="gate1")
        dive = [m for m in all_milestones(cache) if m["Mission"] == "^DIVE_DEEP"][0]
        self.assertEqual(dive["Amount"], 20)

    def test_phase5_farmer_in_gate1(self):
        cache, _ = self.build(profile="gate1")
        self.assertIn("^FARMER", [m["Mission"] for m in all_milestones(cache)])

    def test_inline_text_within_cap(self):
        for k, v in TEXT.items():
            if k.endswith(("_T", "_D", "_DD")) and not k.startswith("DREAMERS_INTRO"):
                self.assertLessEqual(len(v), 31, k)

    def test_text_modes(self):
        raw, _ = self.build(text_mode="raw")
        self.assertEqual(raw["Stages"][0]["Milestones"][0]["Title"], "^Wake on the Silent World")
        self.assertEqual(raw["Description"], TEXT["DREAMERS_SEASON_DESC"])  # template field has no ^
        keys, _ = self.build(text_mode="keys")
        self.assertEqual(keys["Stages"][0]["Milestones"][0]["Title"], "^DREAMERS_P1M1_T")
        self.assertEqual(keys["Stages"][0]["Milestones"][0]["TitleUpper"], "^DREAMERS_P1M1_T_U")
        bare, _ = self.build(text_mode="raw-noprefix")
        self.assertEqual(bare["SeasonName"], "The Dreamers")

    def test_no_missing_text(self):
        _, warnings = self.build(profile="full", allow_todo=True)
        self.assertFalse([w for w in warnings if w.startswith("missing text")], warnings)

    def test_identity_replaced(self):
        cache, _ = self.build()
        self.assertEqual(cache["SeasonId"], SEASON["season"]["season_id"])
        self.assertIn("The Dreamers", cache["_generatedBy"])
        self.assertEqual(len(cache["InitialJoaoBox"]["Points"]), 4)

    def test_missions_are_known(self):
        missions = bs.known_missions()
        self.assertGreater(len(missions), 400)
        for st in SEASON["stages"]:
            for m in st["milestones"]:
                self.assertIn(m["mission"], missions, m["id"])


if __name__ == "__main__":
    unittest.main()
