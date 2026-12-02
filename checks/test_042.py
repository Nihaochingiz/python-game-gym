import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, active_sims('[{"name":"Лия","active":true},{"name":"Max","active":false}]'), ['Лия'])

    def test_02(self):
        exact(self, active_sims('[]'), [])

    def test_03(self):
        exact(self, active_sims('[{"name":"B","active":true},{"name":"A","active":true}]'), ['B', 'A'])
