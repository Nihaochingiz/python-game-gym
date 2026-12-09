import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, gold_totals([('Axe', 100), ('Lina', 90), ('Axe', 20)]), {'Axe': 120, 'Lina': 90})

    def test_02(self):
        exact(self, gold_totals([]), {})

    def test_03(self):
        exact(self, GoldEvent, tuple[str, int])

    def test_04(self):
        exact(self, __import__('typing').get_type_hints(__import__('solution')).get('GoldEvent'), __import__('typing').TypeAlias)

    def test_05(self):
        exact(self, __import__('typing').get_type_hints(gold_totals), {'events': list[GoldEvent], 'return': dict[str, int]})
