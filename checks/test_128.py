import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, select_events(['rune:haste', 'ward', 'rune:regen'], lambda event: event.startswith('rune:')), ['rune:haste', 'rune:regen'])

    def test_02(self):
        exact(self, select_events([], lambda _: True), [])

    def test_03(self):
        exact(self, (lambda calls: (select_events(['a', 'b'], lambda event: calls.append(event) is None), calls))([]), (['a', 'b'], ['a', 'b']))

    def test_04(self):
        exact(self, __import__('typing').get_type_hints(select_events), {'events': list[str], 'keep': __import__('collections.abc', fromlist=['Callable']).Callable[[str], bool], 'return': list[str]})
