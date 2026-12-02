import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, tournament_report('player,track,time_ms\nA,X,44\nA,X,50\nB,X,40\nB,Y,20\n', 2), {'X': ('A', 44)})

    def test_02(self):
        exact(self, tournament_report('player,track,time_ms\nZ,X,20\nA,X,20\n"Lin, Jr.",Y,25\n'), {'X': ('A', 20), 'Y': ('Lin, Jr.', 25)})

    def test_03(self):
        exact(self, tournament_report('player,track,time_ms\n'), {})
