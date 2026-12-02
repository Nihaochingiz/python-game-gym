import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, match_report(iter([{'player':'A','team':'CT','kills':1},{'player':'A','team':'T','kills':3},{'player':'B','team':'CT','kills':3}])), {'teams': {'CT': 4, 'T': 3}, 'top': 'A'})

    def test_02(self):
        exact(self, match_report([]), {'teams': {'CT': 0, 'T': 0}, 'top': None})

    def test_03(self):
        exact(self, match_report([{'player':'Z','team':'T','kills':0},{'player':'A','team':'CT','kills':0}]), {'teams': {'CT': 0, 'T': 0}, 'top': 'A'})
