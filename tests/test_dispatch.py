import json
import subprocess
import sys
import tempfile
import unittest
from hashlib import sha256
from pathlib import Path

from studio.files import ROOT
from studio.handoff import dispatch


def sha(text):
    return sha256(text.encode()).hexdigest()


def plan(timeline, *ranges):
    clips, first = [], 1
    for beat, kind, length, done in ranges:
        last = first + length - 1
        key = sha(f"{timeline} {first} {last}")
        received = sha(f"received {key}") if done else None
        clips.append(dict(beat=beat, first=first, last=last, kind=kind, key=key, sha256=received))
        first = last + 1
    return dict(frames=first - 1, timeline=sha(timeline), sound=sha("sound"), ranges=clips)


def state(film, **changes):
    fresh = dict(paused=False, editorial_hold=False, claims=[],
                 sound=film["sound"], timing=film["timeline"])
    return {**fresh, **changes}


def spans(result):
    return [(o["beat"], o["kind"], o["first"], o["last"]) for o in result["orders"]]


def keys(result):
    return [clip["key"] for order in result["orders"] for clip in order["ranges"]]


FILM = plan("timeline", ("one", "station", 2, False), ("one", "station", 3, False),
            ("one", "private", 1, False), ("one", "local", 1, False),
            ("two", "local", 2, False), ("two", "local", 1, True),
            ("two", "local", 4, False))


class DispatchTest(unittest.TestCase):
    def test_one_call_compacts_all_missing_clips_by_beat_and_kind(self):
        result = dispatch(FILM, state(FILM))
        self.assertEqual("dispatch", result["action"])
        self.assertEqual([("one", "station", 1, 5), ("one", "private", 6, 6),
                          ("one", "local", 7, 7), ("two", "local", 8, 9),
                          ("two", "local", 11, 14)], spans(result))
        self.assertEqual(result, dispatch(FILM, state(FILM)))

    def test_claimed_clips_are_never_ordered_again(self):
        first = dispatch(FILM, state(FILM))
        again = dispatch(FILM, state(FILM, claims=keys(first)))
        self.assertEqual("receive", again["action"])
        self.assertNotIn("orders", again)
        claimed = dispatch(FILM, state(FILM, claims=[FILM["ranges"][1]["key"]]))
        self.assertEqual(("one", "station", 1, 2), spans(claimed)[0])
        self.assertNotIn(FILM["ranges"][1]["key"], keys(claimed))

    def test_partial_receipt_recovers_only_the_released_rest(self):
        film = plan("timeline", ("one", "station", 2, True), ("one", "station", 3, False),
                    ("one", "station", 1, False))
        lost, running = film["ranges"][1]["key"], film["ranges"][2]["key"]
        result = dispatch(film, state(film, claims=[running]))
        self.assertEqual([("one", "station", 3, 5)], spans(result))
        self.assertEqual([lost], keys(result))

    def test_edited_timing_needs_new_evidence_and_ignores_old_claims(self):
        old = plan("timeline", ("one", "station", 4, False))
        claims = keys(dispatch(old, state(old)))
        new = plan("edited", ("one", "station", 6, False))
        stale = dispatch(new, state(old, claims=claims))
        self.assertEqual("timing", stale["action"])
        self.assertNotIn("orders", stale)
        result = dispatch(new, state(new, claims=claims))
        self.assertEqual([("one", "station", 1, 6)], spans(result))
        self.assertEqual("sound", dispatch(new, state(new, sound=None))["action"])

    def test_pause_stops_orders_but_editorial_hold_does_not(self):
        self.assertEqual({"action": "paused"}, dispatch(FILM, state(FILM, paused=True)))
        held = dispatch(FILM, state(FILM, editorial_hold=True))
        self.assertEqual("dispatch", held["action"])
        self.assertTrue(held["editorial_hold"])

    def test_complete_coverage_goes_to_assembly(self):
        film = plan("timeline", ("one", "private", 3, True))
        self.assertEqual("assemble", dispatch(film, state(film))["action"])

    def test_broken_plans_are_refused(self):
        clip = FILM["ranges"][0]
        for broken in (dict(frames=15), dict(ranges=FILM["ranges"][1:]),
                       dict(ranges=[clip, clip]), dict(sound="short")):
            with self.subTest(broken=broken), self.assertRaises(ValueError):
                dispatch({**FILM, **broken}, state(FILM))

    def test_command_prints_the_same_bytes_and_fails_on_bad_input(self):
        with tempfile.TemporaryDirectory() as folder:
            film, evidence = Path(folder) / "plan.json", Path(folder) / "state.json"
            film.write_text(json.dumps(FILM))
            evidence.write_text(json.dumps(state(FILM)))
            command = [sys.executable, "-m", "studio.handoff", str(evidence), "--plan", str(film)]
            one, two = (subprocess.run(command, cwd=ROOT, capture_output=True, check=True)
                        for _ in range(2))
            self.assertEqual(one.stdout, two.stdout)
            self.assertEqual(dispatch(FILM, state(FILM)), json.loads(one.stdout))
            film.write_text("[]")
            self.assertEqual(2, subprocess.run(command, cwd=ROOT, capture_output=True).returncode)


if __name__ == "__main__":
    unittest.main()
