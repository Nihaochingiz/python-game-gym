import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, load_class(29, 100), 'light')

    def test_02(self):
        exact(self, load_class(30, 100), 'medium')

    def test_03(self):
        exact(self, load_class(70, 100), 'heavy')

    def test_04(self):
        exact(self, load_class(90, 90), 'overloaded')
