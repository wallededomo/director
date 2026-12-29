import tempfile
import unittest

from studio.files import PlanError, format_names, read, read_format
from studio.plan import check
from studio.start import create
from tests.support import film, form, scratch


class PlanTest(unittest.TestCase):
    def findings(self, change):
        plan = film()
        change(plan)
        return " ".join(check(plan, form()))

    def test_example_passes(self):
        self.assertEqual(check(film(), form()), [])

    def test_short_film_is_refused(self):
        self.assertIn("length:", self.findings(lambda plan: plan["scenes"][1].update(seconds=-60)))

    def test_term_used_too_early_is_refused(self):
        def early(plan):
            plan["scenes"][0]["talk"] = "The characteristic tells you."

        self.assertIn("before it is explained", self.findings(early))

    def test_guest_must_speak_most(self):
        def loud_host(plan):
            plan["scenes"][1]["speech"] = {"narrator": 1, "host": 59}

        self.assertIn("host speaks as much", self.findings(loud_host))

    def test_long_stretch_without_illustration_is_refused(self):
        def bare(plan):
            plan["shots"][1]["technique"] = "plain"

        self.assertIn("without illustration", self.findings(bare))

    def test_open_end_is_refused(self):
        self.assertIn("last scene", self.findings(lambda plan: plan.update(question_returns="limit")))

    def test_missing_key_is_named(self):
        plan = film()
        del plan["question"]
        with self.assertRaisesRegex(PlanError, "question"):
            check(plan, form())

    def test_every_format_starts_a_plan_of_allowed_length(self):
        for name in format_names():
            with self.subTest(name), tempfile.TemporaryDirectory() as folder:
                create(name, "en", scratch(folder))
                found = check(read(scratch(folder)), read_format(name))
                self.assertEqual([line for line in found if not line.startswith("story: no")], [])
                with self.assertRaises(PlanError):
                    create(name, "en", scratch(folder))
