import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, tag_mode(lambda a, b=1: a + b)(5, b=4), ('ranked', 9))

    def test_02(self):
        exact(self, (tag_mode(abs).__name__, tag_mode(abs).__doc__ == abs.__doc__, tag_mode(abs).__wrapped__ is abs), ('abs', True, True))

    def test_03(self):
        exact(self, (lambda log: (tag_mode(log.append)('goal'), log))([]), (('ranked', None), ['goal']))
