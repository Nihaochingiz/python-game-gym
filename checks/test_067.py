import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, list(order_chain([['A', 'B'], [], ['C']])), ['A', 'B', 'C'])

    def test_02(self):
        exact(self, list(order_chain(iter([iter('XY'), iter('Z')]))), ['X', 'Y', 'Z'])

    def test_03(self):
        exact(self, (lambda src: (out := order_chain(src), list(next(src)), list(out))[1:])(iter([['first'], ['second']])), (['first'], ['second']))
