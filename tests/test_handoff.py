import unittest
from importlib.util import find_spec


class HandoffTest(unittest.TestCase):
    def test_returned_pictures_are_not_the_film(self):
        self.assertIsNotNone(find_spec('studio.handoff'), 'No continuation after receipt')
        from studio.handoff import decide
        state = dict(expected=['first'], verified=['first'], failed=[], paused=False,
                     sound=False, timing=False, coverage=False, assembled=False, reviewed=False)
        for step in ('sound', 'timing', 'coverage', 'assembled', 'reviewed'):
            self.assertEqual(step, decide(state)['action'])
            state[step] = True
        self.assertEqual('hold', decide(state)['action'])
        state.update(paused=True, sound=False)
        self.assertEqual('paused', decide(state)['action'])
        state.update(paused=False, verified=[])
        self.assertEqual('receive', decide(state)['action'])
        state.update(failed=['first'])
        self.assertEqual('repair', decide(state)['action'])
        for invalid in (dict(expected=[]), dict(expected=['a', 'a']), dict(sound='false')):
            with self.assertRaises(ValueError):
                decide({**state, **invalid})
