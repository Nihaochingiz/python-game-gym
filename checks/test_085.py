import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, database("CREATE TABLE catches(species TEXT PRIMARY KEY);", lambda db: (add_catch(db, 'Abra'), add_catch(db, 'Abra'))), (True, False))

    def test_02(self):
        exact(self, database("CREATE TABLE catches(species TEXT PRIMARY KEY);", lambda db: (add_catch(db, 'A'), add_catch(db, 'a'))), (True, True))

    def test_03(self):
        exact(self, database("CREATE TABLE catches(species TEXT PRIMARY KEY); INSERT INTO catches VALUES ('Abra');", lambda db: add_catch(db, 'Abra')), False)
