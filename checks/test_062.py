import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, list(ore_stream([('rock', 'a'), ('ore', 'tin')])), ['tin'])

    def test_02(self):
        exact(self, list(ore_stream(iter([('ore', 'iron'), ('ore', 'iron')]))), ['iron', 'iron'])

    def test_03(self):
        exact(self, (lambda events: (stream := ore_stream(events), next(events), list(stream))[1:])(iter([('ore', 'first'), ('ore', 'second')])), (('ore', 'first'), ['second']))
