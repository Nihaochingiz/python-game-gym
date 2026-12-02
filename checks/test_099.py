import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, database('CREATE TABLE catches(event_id TEXT PRIMARY KEY, species TEXT NOT NULL);', lambda db: import_catches(db, '[{"event_id":"x","species":"Abra"},{"event_id":"x","species":"Eevee"}]')), 1)

    def test_02(self):
        exact(self, database('CREATE TABLE catches(event_id TEXT PRIMARY KEY, species TEXT NOT NULL);', lambda db: (import_catches(db, '[]'), db.execute('SELECT * FROM catches').fetchall())), (0, []))

    def test_03(self):
        exact(self, database('CREATE TABLE catches(event_id TEXT PRIMARY KEY, species TEXT NOT NULL);', lambda db: after_error(lambda: import_catches(db, '[{"event_id":"x","species":"Abra"},{}]'), lambda: db.execute('SELECT * FROM catches').fetchall())), [])
