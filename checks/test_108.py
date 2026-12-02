import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, list(assembly_ticks([iter('ABC'), [], iter('xy')])), ['A', 'x', 'B', 'y', 'C'])

    def test_02(self):
        exact(self, list(assembly_ticks([])), [])

    def test_03(self):
        exact(self, (lambda output: [next(output) for _ in range(4)])(assembly_ticks([iter(range(10**12)), ['x', 'y']])), [0, 'x', 1, 'y'])
