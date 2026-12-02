import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, list(discover_species(iter(['Abra', 'Eevee', 'Abra', 'abra']))), ['Abra', 'Eevee', 'abra'])

    def test_02(self):
        exact(self, list(discover_species([])), [])

    def test_03(self):
        exact(self, (lambda src: (out := discover_species(src), next(src), next(out), next(src))[1:])(iter(['skip', 'first', 'unread'])), ('skip', 'first', 'unread'))
