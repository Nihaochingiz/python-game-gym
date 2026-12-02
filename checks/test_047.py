import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, redact_tags('дело [ID:42] и [ID:007]'), 'дело [ID:***] и [ID:***]')

    def test_02(self):
        exact(self, redact_tags('[id:42] [ID:x]'), '[id:42] [ID:x]')

    def test_03(self):
        exact(self, redact_tags(''), '')
