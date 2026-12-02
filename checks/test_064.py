import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, memo_recipe(str).__name__, 'str')

    def test_02(self):
        exact(self, (lambda calls: (lambda f: (f('wood'), f('wood'), f('rock'), calls))(memo_recipe(lambda key: calls.append(key)) ))([]), (None, None, None, ['wood', 'rock']))

    def test_03(self):
        exact(self, (memo_recipe(lambda x: x + 1)(2), memo_recipe(lambda x: x + 2)(2)), (3, 4))
