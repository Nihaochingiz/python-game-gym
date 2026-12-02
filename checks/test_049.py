import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, fixture('old', lambda path: (write_army(path, ['Зилот', 'Probe']), path.read_bytes().decode('utf-8'))), (2, 'Зилот\nProbe\n'))

    def test_02(self):
        exact(self, fixture('old', lambda path: (write_army(path, []), path.read_bytes())), (0, b''))

    def test_03(self):
        exact(self, fixture('', lambda path: (write_army(path, ['A']), path.read_bytes())), (1, b'A\n'))
