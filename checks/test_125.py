import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, list(won_rounds(iter('LWWL'))), [2, 3])

    def test_02(self):
        exact(self, list(won_rounds('')), [])

    def test_03(self):
        exact(self, (lambda results: (next(won_rounds(results)), next(results)))(iter('LWL')), (2, 'L'))

    def test_04(self):
        exact(self, __import__('typing').get_type_hints(won_rounds), {'results': __import__('collections.abc', fromlist=['Iterable']).Iterable[str], 'return': __import__('collections.abc', fromlist=['Iterator']).Iterator[int]})
