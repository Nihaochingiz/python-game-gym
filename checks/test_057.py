import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, Scoreboard(Score()).render(), '0:0')

    def test_02(self):
        exact(self, (lambda s: (lambda b: (s.goal('away'), s.goal('home'), s.goal('home'), b.render())[-1])(Scoreboard(s)))(Score()), '2:1')

    def test_03(self):
        with self.assertRaises(ValueError):
            Score().goal('blue')
