import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, (lambda sensor: (next(sensor), sensor.send(5), sensor.send(-9)))(depth_sensor(2)), (2, 7, 0))

    def test_02(self):
        exact(self, (lambda sensor: (next(sensor), next(sensor), sensor.send(0)))(depth_sensor(7)), (7, 7, 7))

    def test_03(self):
        exact(self, next(depth_sensor(0)), 0)
