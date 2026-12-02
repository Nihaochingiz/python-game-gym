import unittest
from solution import *
from support import after_error, capture, database, exact, fixture, run_roster


class Behavior(unittest.TestCase):
    def test_01(self):
        exact(self, database("CREATE TABLE guilds(id INTEGER PRIMARY KEY, name TEXT); CREATE TABLE members(guild_id INTEGER, name TEXT); INSERT INTO guilds VALUES (1,'Z'),(2,'A'),(3,'C'); INSERT INTO members VALUES (3,'Fox');", empty_guilds), ['A', 'Z'])

    def test_02(self):
        exact(self, database("CREATE TABLE guilds(id INTEGER PRIMARY KEY, name TEXT); CREATE TABLE members(guild_id INTEGER, name TEXT);", empty_guilds), [])

    def test_03(self):
        exact(self, database("CREATE TABLE guilds(id INTEGER PRIMARY KEY, name TEXT); CREATE TABLE members(guild_id INTEGER, name TEXT); INSERT INTO guilds VALUES (1,'A'),(2,'A');", empty_guilds), ['A', 'A'])
