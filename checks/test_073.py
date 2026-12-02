import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, balanced_layout('ship{pod[engine(x)]}'), True)

    def test_02(self):
        exact(self, balanced_layout('([)]'), False)

    def test_03(self):
        exact(self, balanced_layout(']'), False)

    def test_04(self):
        exact(self, balanced_layout('abc'), True)
