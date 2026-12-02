import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, list(valid_laps([25, 27, 30, 21], 30)), [25, 27])

    def test_02(self):
        exact(self, list(valid_laps([30, 20], 30)), [])

    def test_03(self):
        exact(self, (lambda samples: (list(valid_laps(samples, 30)), next(samples)))(iter([25, 31, 28])), ([25], 28))
