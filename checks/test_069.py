import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, list(running_block([3, 4, -2])), [3, 7, 5])

    def test_02(self):
        exact(self, list(running_block([])), [])

    def test_03(self):
        exact(self, (lambda cards: (stream := running_block(cards), next(cards), list(stream))[1:])(iter([1, 2, 3])), (1, [2, 5]))
