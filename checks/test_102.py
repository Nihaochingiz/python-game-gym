import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, list(ChunkRoute([(1, 2), (1, 2), (7, 0)])), [(1, 2), (1, 2), (7, 0)])

    def test_02(self):
        exact(self, (lambda route: (next(iter(route)), list(route), list(route)))(ChunkRoute([(0, 0), (1, 0)])), ((0, 0), [(0, 0), (1, 0)], [(0, 0), (1, 0)]))

    def test_03(self):
        exact(self, (lambda chunks: (route := ChunkRoute(chunks), chunks.clear(), list(route))[-1])([(2, 3)]), [(2, 3)])
