import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, top_alerts(iter([(1, 'door'), (3, 'air'), (3, 'fire'), (2, 'med')]), 2), ['air', 'fire'])

    def test_02(self):
        exact(self, top_alerts([(3, 'air')], 0), [])

    def test_03(self):
        exact(self, top_alerts([(1, 'a'), (2, 'b')], 10), ['b', 'a'])
