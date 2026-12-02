import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, craft_order({'engine':['gear','pipe'], 'gear':['iron'], 'pipe':['iron']}, 'engine'), ['iron', 'gear', 'pipe', 'engine'])

    def test_02(self):
        with self.assertRaises(ValueError):
            craft_order({'a':['b'], 'b':['a']}, 'a')

    def test_03(self):
        exact(self, craft_order({'loop':['loop']}, 'independent'), ['independent'])
