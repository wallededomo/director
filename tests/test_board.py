import json
import tempfile
import unittest
from pathlib import Path

from studio.board import write
from tests.support import film


class BoardTest(unittest.TestCase):
    def setUp(self):
        room = tempfile.TemporaryDirectory()
        self.addCleanup(room.cleanup)
        self.path = Path(room.name) / "film.whiteboard"
        write(film(), self.path)

    def elements(self):
        return json.loads(self.path.read_text())["elements"]

    def test_boxes_do_not_overlap(self):
        boxes = [item for item in self.elements() if item["type"] == "rectangle"]
        for number, one in enumerate(boxes):
            for other in boxes[number + 1 :]:
                apart = (
                    one["x"] + one["width"] <= other["x"]
                    or other["x"] + other["width"] <= one["x"]
                    or one["y"] + one["height"] <= other["y"]
                    or other["y"] + other["height"] <= one["y"]
                )
                self.assertTrue(apart, (one["id"], other["id"]))

    def test_notes_of_people_stay(self):
        board = json.loads(self.path.read_text())
        board["elements"].append({"id": "note", "type": "text", "text": "slower"})
        self.path.write_text(json.dumps(board))
        write(film(), self.path)
        ids = [item["id"] for item in self.elements()]
        self.assertIn("note", ids)
        self.assertEqual(len(ids), len(set(ids)))
