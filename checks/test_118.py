import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, (lambda f: (f(1, a=2, b=3), f(1, b=3, a=2), f(2, a=2, b=3)))(cache_drop((lambda n: lambda *a, **k: next(n))(iter([10, 20, 30])))), (10, 10, 20))

    def test_02(self):
        exact(self, (lambda f: (f(1), f(1), f(2)))(cache_drop((lambda n: lambda key: next(n))(iter([None, 42])))), (None, None, 42))

    def test_03(self):
        exact(self, (cache_drop(int).__wrapped__ is int, cache_drop(lambda x: x + 1)(2), cache_drop(lambda x: x + 3)(2)), (True, 3, 5))
