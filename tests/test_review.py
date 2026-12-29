import unittest

from studio.files import digest
from studio.review import gate, wanted
from tests.support import PLAN, form


def review(score, stage):
    return {
        "plan_sha256": digest(PLAN),
        "scores": [
            {"criterion": item["id"], "score": score, "place": "model", "change": "say it shorter"}
            for item in wanted(form(), stage)
        ],
    }


class GateTest(unittest.TestCase):
    def test_good_scores_pass(self):
        self.assertEqual(gate(PLAN, review(4, "cut"), form(), "cut"), [])

    def test_one_weak_score_stops(self):
        judged = review(5, "script")
        judged["scores"][0]["score"] = 3
        self.assertEqual(len(gate(PLAN, judged, form(), "script")), 1)

    def test_script_review_does_not_clear_the_sample(self):
        self.assertTrue(gate(PLAN, review(5, "script"), form(), "sample"))

    def test_review_of_another_version_counts_nothing(self):
        judged = {**review(5, "cut"), "plan_sha256": "0"}
        self.assertEqual(len(gate(PLAN, judged, form(), "cut")), 1)
