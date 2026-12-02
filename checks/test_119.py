import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, __import__('asyncio').run(raid_bonus(3)(__import__('asyncio').sleep)(0, result=7)), 10)

    def test_02(self):
        exact(self, __import__('inspect').iscoroutinefunction(raid_bonus(-2)(__import__('asyncio').sleep)), True)

    def test_03(self):
        exact(self, raid_bonus(0)(__import__('asyncio').sleep).__name__, 'sleep')
