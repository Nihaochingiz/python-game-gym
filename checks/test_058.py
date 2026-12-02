import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, FactoryQueue().next_recipe(), None)

    def test_02(self):
        exact(self, (lambda q: (q.enqueue('gear'), q.enqueue('wire'), [q.next_recipe() for _ in range(3)])[-1])(FactoryQueue()), ['gear', 'wire', None])

    def test_03(self):
        exact(self, (lambda q: (q.enqueue('gear'), FactoryQueue().next_recipe())[-1])(FactoryQueue()), None)
