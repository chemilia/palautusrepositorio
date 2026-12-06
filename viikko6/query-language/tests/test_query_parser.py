import unittest

from player import Player
from query_parser import parse_query


class TestQueryParser(unittest.TestCase):
    def test_parses_team_condition(self):
        matcher = parse_query("team = NYR")

        self.assertTrue(matcher.test(Player("Player", "NYR", 10, 5)))
        self.assertFalse(matcher.test(Player("Player", "BOS", 10, 5)))

    def test_rejects_empty_or_malformed_query(self):
        for query in ("", "team =", "team NYR"):
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse_query(query)

    def test_parses_numeric_conditions_at_boundaries(self):
        player = Player("Player", "NYR", 10, 5)

        self.assertTrue(parse_query("goals >= 10").test(player))
        self.assertFalse(parse_query("goals >= 11").test(player))
        self.assertFalse(parse_query("assists < 5").test(player))
        self.assertTrue(parse_query("points >= 15").test(player))

    def test_rejects_unsupported_numeric_conditions(self):
        for query in ("saves >= 1", "name < 2", "goals > 2", "goals >= nope"):
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse_query(query)

    def test_parses_not_condition(self):
        player_on_team = Player("Player", "NYR", 10, 5)
        player_off_team = Player("Player", "BOS", 9, 5)

        self.assertFalse(parse_query("not team = NYR").test(player_on_team))
        self.assertTrue(parse_query("not team = NYR").test(player_off_team))
        self.assertFalse(parse_query("not goals >= 10").test(player_on_team))
        self.assertTrue(parse_query("not goals >= 10").test(player_off_team))

    def test_rejects_incomplete_not_condition(self):
        with self.assertRaises(ValueError):
            parse_query("not")

    def test_and_binds_more_tightly_than_or(self):
        matcher = parse_query("team = NYR or goals >= 20 and assists >= 10")

        self.assertTrue(matcher.test(Player("Player", "NYR", 0, 0)))
        self.assertTrue(matcher.test(Player("Player", "BOS", 20, 10)))
        self.assertFalse(matcher.test(Player("Player", "BOS", 20, 9)))

    def test_not_binds_more_tightly_than_and(self):
        matcher = parse_query("not goals >= 20 and assists >= 10")

        self.assertTrue(matcher.test(Player("Player", "BOS", 19, 10)))
        self.assertFalse(matcher.test(Player("Player", "BOS", 20, 10)))
        self.assertFalse(matcher.test(Player("Player", "BOS", 19, 9)))

    def test_rejects_incomplete_logical_expressions(self):
        for query in (
            "team = NYR and",
            "team = NYR or",
            "or team = NYR",
            "not and team = NYR",
        ):
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse_query(query)


if __name__ == "__main__":
    unittest.main()