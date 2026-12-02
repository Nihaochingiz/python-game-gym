import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, normalize_visitor(lambda name, town: (name, town))('  Straße  ', town='ISLE'), ('strasse', 'ISLE'))

    def test_02(self):
        exact(self, normalize_visitor(lambda name: name)(name='  ЛУНА '), 'луна')

    def test_03(self):
        exact(self, normalize_visitor(lambda name: len(name))(' '), 0)
