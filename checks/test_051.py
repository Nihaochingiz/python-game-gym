import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, Orc('Grom', 50).take_damage(12), 38)

    def test_02(self):
        exact(self, (lambda orc: (orc.name, orc.take_damage(9), orc.is_alive(), orc.hp))(Orc('Duro', 8)), ('Duro', 0, False, 0))

    def test_03(self):
        exact(self, Orc('New', 1).is_alive(), True)

    def test_04(self):
        exact(self, (lambda orc: (orc.take_damage(2), orc.take_damage(2), orc.hp))(Orc('X', 5)), (3, 1, 1))
