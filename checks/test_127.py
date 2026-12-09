import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, first_item(iter(['blink', 'boots'])), 'blink')

    def test_02(self):
        exact(self, first_item([]), None)

    def test_03(self):
        exact(self, (lambda items: (first_item(items), next(items)))(iter([7, 9])), (7, 9))

    def test_04(self):
        exact(self, isinstance(T, __import__('typing').TypeVar), True)

    def test_05(self):
        exact(self, __import__('typing').get_type_hints(first_item), {'items': __import__('collections.abc', fromlist=['Iterable']).Iterable[T], 'return': T | None})
