import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, duration_seconds(125), '2:05')

    def test_02(self):
        exact(self, duration_seconds('0:09'), 9)

    def test_03(self):
        exact(self, duration_seconds(0), '0:00')

    def test_04(self):
        exact(self, [__import__('typing').get_type_hints(signature) for signature in __import__('typing').get_overloads(duration_seconds)], [{'value': int, 'return': str}, {'value': str, 'return': int}])

    def test_05(self):
        exact(self, __import__('typing').get_type_hints(duration_seconds), {'value': int | str, 'return': int | str})
