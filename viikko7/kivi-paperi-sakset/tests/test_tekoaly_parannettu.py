import unittest

from tekoaly_parannettu import TekoalyParannettu


class TekoalyParannettuTest(unittest.TestCase):
    def test_counters_the_most_common_following_move(self):
        moves = ["k", "k", "k", "p", "k", "s", "k", "p", "k", "p", "k"]
        tekoaly = TekoalyParannettu(len(moves))
        for move in moves:
            tekoaly.aseta_siirto(move)

        self.assertEqual(tekoaly.anna_siirto(), "s")

    def test_uses_rock_when_following_moves_are_tied(self):
        moves = ["p", "s", "p", "k", "p"]
        tekoaly = TekoalyParannettu(len(moves))
        for move in moves:
            tekoaly.aseta_siirto(move)

        self.assertEqual(tekoaly.anna_siirto(), "k")


if __name__ == "__main__":
    unittest.main()