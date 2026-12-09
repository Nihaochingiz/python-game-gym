import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, player_ping({'Ada': 21, 'Lin': 0}, 'Lin'), 0)

    def test_02(self):
        exact(self, player_ping({'Ada': 21}, 'Lin'), None)

    def test_03(self):
        exact(self, player_ping({'Ada': 21}, 'Ada'), 21)

    def test_04(self):
        exact(self, __import__('typing').get_type_hints(player_ping), {'pings': dict[str, int], 'player': str, 'return': int | None})
