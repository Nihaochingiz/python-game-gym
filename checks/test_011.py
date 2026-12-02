import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, callsign('  Blue   Crew '), 'blue-crew')

    def test_02(self):
        exact(self, callsign('Red\tMEDIC'), 'red-medic')

    def test_03(self):
        exact(self, callsign('   '), '')
