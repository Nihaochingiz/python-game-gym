import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, shared_heroes(['Mercy', 'Ana', 'Ana'], ['Mercy', 'Ana', 'Dva']), ['Ana', 'Mercy'])

    def test_02(self):
        exact(self, shared_heroes([], ['Ana']), [])

    def test_03(self):
        exact(self, shared_heroes(['Ana'], ['ana']), [])
