import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, raid_damage(['Hit Kit for 12', 'heal', 'Hit Kit for 8']), {'Kit': 20})

    def test_02(self):
        exact(self, raid_damage(['Hit No7 for 1', 'Hit Ada for 0']), {'Ada': 0})

    def test_03(self):
        exact(self, raid_damage(['Hit Ada for 1 extra']), {})
