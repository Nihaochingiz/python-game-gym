import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, round_card('Ada', 3, True), {'player': 'Ada', 'kills': 3, 'survived': True})

    def test_02(self):
        exact(self, round_card('Lin', 0, False), {'player': 'Lin', 'kills': 0, 'survived': False})

    def test_03(self):
        exact(self, (__import__('typing').is_typeddict(RoundCard), RoundCard.__required_keys__, __import__('typing').get_type_hints(RoundCard)), (True, frozenset({'player', 'kills', 'survived'}), {'player': str, 'kills': int, 'survived': bool}))

    def test_04(self):
        exact(self, __import__('typing').get_type_hints(round_card), {'player': str, 'kills': int, 'survived': bool, 'return': RoundCard})
