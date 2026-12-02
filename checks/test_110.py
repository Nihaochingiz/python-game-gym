import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, (lambda log: (list(watch_alerts(['alarm'], lambda: log.append('done'))), log))([]), (['alarm'], ['done']))

    def test_02(self):
        exact(self, (lambda log: (stream := watch_alerts(['a', 'b'], lambda: log.append('done')), next(stream), stream.close(), stream.close(), log)[1:])([]), ('a', None, None, ['done']))

    def test_03(self):
        exact(self, (lambda log: (watch_alerts([], lambda: log.append('done')), list(log))[-1])([]), [])
