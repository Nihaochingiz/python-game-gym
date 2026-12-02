import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, list(encounters(['hall', ['shop', [], ['boss']], 'exit'])), ['hall', 'shop', 'boss', 'exit'])

    def test_02(self):
        exact(self, list(encounters('boss')), ['boss'])

    def test_03(self):
        exact(self, list(encounters([[], [[]]])), [])
