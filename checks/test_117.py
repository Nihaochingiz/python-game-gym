import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, stack_modifiers(lambda f: lambda: 'a' + f(), lambda f: lambda: 'b' + f())(lambda: 'x')(), 'abx')

    def test_02(self):
        exact(self, stack_modifiers()(abs) is abs, True)

    def test_03(self):
        exact(self, stack_modifiers(lambda f: lambda value: f(value) * 2, lambda f: lambda value: f(value) + 3)(abs)(-2), 10)
