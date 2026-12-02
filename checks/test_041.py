import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, fixture('  Дракон\n # notes\n\nРуны\n', read_quests), ['Дракон', 'Руны'])

    def test_02(self):
        exact(self, fixture('A\r\nA\r\n', read_quests), ['A', 'A'])

    def test_03(self):
        exact(self, fixture('# only a comment\n', read_quests), [])
