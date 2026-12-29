import tempfile
import unittest
from pathlib import Path

from studio.files import digest
from studio.review import PASS, gate, wanted
from tests._film import PLAN, form


class GateTest(unittest.TestCase):
    def setUp(self):
        room = tempfile.TemporaryDirectory()
        self.addCleanup(room.cleanup)
        self.plan = Path(room.name) / "plan.toml"
        self.plan.write_bytes(PLAN.read_bytes())

    def review(self, score, stage):
        return {
            "plan_sha256": digest(self.plan),
            "scores": [
                {"criterion": item["id"], "score": score, "place": "model", "change": "shorter"}
                for item in wanted(form(), stage)
            ],
        }

    def findings(self, judged, stage):
        return gate(self.plan, judged, form(), stage)

    def test_good_scores_pass(self):
        self.assertFalse(self.findings(self.review(PASS, "cut"), "cut"))

    def test_one_weak_score_stops(self):
        judged = self.review(PASS, "script")
        weak = judged["scores"][0]
        weak["score"] = PASS - 1
        found = self.findings(judged, "script")
        self.assertTrue(all(weak["criterion"] in line for line in found) and found)

    def test_script_review_does_not_clear_the_sample(self):
        self.assertTrue(self.findings(self.review(PASS, "script"), "sample"))

    def test_changed_plan_voids_the_review(self):
        judged = self.review(PASS, "cut")
        with self.plan.open("a") as file:
            file.write("# changed\n")
        self.assertTrue(self.findings(judged, "cut"))
