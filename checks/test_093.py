import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, retry_results(lambda: None, 2), None)

    def test_02(self):
        with self.assertRaises(TimeoutError):
            retry_results(lambda: (_ for _ in ()).throw(TimeoutError('slow')), 2)

    def test_03(self):
        with self.assertRaises(KeyError):
            retry_results(lambda: (_ for _ in ()).throw(KeyError('x')), 3)

    def test_04(self):
        exact(self, (lambda calls: (retry_results(lambda: (_ for _ in ()).throw(TimeoutError()) if next(calls) == 1 else 'ok', 2), next(calls)))(iter([1, 2, 3])), ('ok', 3))
