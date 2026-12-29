import shutil
import tempfile
import unittest
from pathlib import Path

from studio.files import PlanError
from studio.shots import cost, frames, keep, read_kept, todo
from tests.support import FOLDER, film


class ShotTest(unittest.TestCase):
    def setUp(self):
        room = tempfile.TemporaryDirectory()
        self.addCleanup(room.cleanup)
        self.folder = Path(room.name) / "film"
        shutil.copytree(FOLDER, self.folder)
        self.kept = self.folder / "kept.json"

    def names(self, plan):
        return [name for name, _ in todo(plan, self.folder, read_kept(self.kept))]

    def keep_all(self, plan):
        for shot in plan["shots"]:
            keep(plan, self.folder, self.kept, shot["id"])

    def test_kept_shots_are_not_drawn_again(self):
        plan = film()
        self.assertEqual(len(self.names(plan)), len(plan["shots"]))
        self.keep_all(plan)
        self.assertEqual(self.names(plan), [])

    def test_only_the_changed_shot_is_drawn_again(self):
        plan = film()
        self.keep_all(plan)
        plan["shots"][2]["frames"] -= 1
        self.assertEqual(self.names(plan), [plan["shots"][2]["id"]])

    def test_longer_loop_needs_no_new_frames(self):
        plan = film()
        self.keep_all(plan)
        loop = next(shot for shot in plan["shots"] if shot["technique"] == "loop")
        loop["seconds"] += 5
        self.assertEqual(self.names(plan), [])

    def test_changed_drawing_is_noticed(self):
        plan = film()
        self.keep_all(plan)
        (self.folder / "lamp.svg").write_text("<svg/>")
        self.assertEqual(len(self.names(plan)), len(plan["shots"]))

    def test_missing_drawing_stops_the_render(self):
        (self.folder / "lamp.svg").unlink()
        with self.assertRaisesRegex(PlanError, "deliver it"):
            self.names(film())

    def test_cost_counts_drawn_frames_only(self):
        self.assertEqual(cost(film(), [("a", 100)], 3)["minutes"], 6.0)

    def test_spare_frames_are_refused(self):
        plan = film()
        plan["shots"][0]["frames"] = 10_000
        with self.assertRaises(PlanError):
            frames(plan, plan["shots"][0])
