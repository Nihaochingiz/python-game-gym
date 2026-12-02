import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, capture(main, ['stacks', '65']), (0, 'full=1 left=1\n', ''))

    def test_02(self):
        exact(self, capture(main, ['stacks', '-1']), (2, '', 'usage: stacks BLOCKS\n'))

    def test_03(self):
        exact(self, capture(main, ['bad']), (2, '', 'usage: stacks BLOCKS\n'))

    def test_04(self):
        exact(self, capture(main, ['stacks', 'oops']), (2, '', 'usage: stacks BLOCKS\n'))
