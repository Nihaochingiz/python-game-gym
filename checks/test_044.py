import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, valid_seed_code('END-0042'), True)

    def test_02(self):
        exact(self, valid_seed_code('END-４２４２'), False)

    def test_03(self):
        exact(self, valid_seed_code('END-0042\n'), False)

    def test_04(self):
        exact(self, valid_seed_code('End-0042'), False)
