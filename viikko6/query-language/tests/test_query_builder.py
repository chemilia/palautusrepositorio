import unittest

from player import Player
from query_builder import QueryBuilder
from matchers import PlaysIn


class TestQueryBuilder(unittest.TestCase):
    def test_not_negates_matcher(self):
        matcher = QueryBuilder().not_(PlaysIn("NYR")).build()

        self.assertFalse(matcher.test(Player("Player", "NYR", 10, 5)))
        self.assertTrue(matcher.test(Player("Player", "BOS", 10, 5)))


if __name__ == "__main__":
    unittest.main()