import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, (lambda log: (log_harvest(log)(abs)(-4), log))([]), (4, [('start', 'abs'), ('end', 'abs')]))

    def test_02(self):
        exact(self, (lambda log: after_error(lambda: log_harvest(log)(int)('bad'), lambda: log))([]), [('start', 'int'), ('end', 'int')])

    def test_03(self):
        exact(self, (lambda log: (log_harvest(log)(abs).__name__, log))([]), ('abs', []))
