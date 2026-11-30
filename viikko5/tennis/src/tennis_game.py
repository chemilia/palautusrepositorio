class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0
        self.ranking = ["Love", "Fifteen", "Thirty", "Forty"]

    def won_point(self, player_name):
        if player_name == "player1":
            self.player1_score = self.player1_score + 1
        else:
            self.player2_score = self.player2_score + 1

    def get_tie_score(self):
        if self.player1_score <= 2:
            return self.ranking[self.player1_score] + "-All"
        return "Deuce"

    def get_advantage_or_win_score(self):
        source_difference = self.player1_score - self. player2_score

        if source_difference == 1:
            return "Advantage player1"
        elif source_difference == -1:
            return "Advantage player2"
        elif source_difference >= 2:
            return "Win for player1"
        return "Win for player2"

    def get_normal_score(self):
        return self.ranking[self.player1_score] + "-" + self.ranking[self.player2_score]

    def get_score(self):

        if self.player1_score == self.player2_score:
            return self.get_tie_score()

        elif self.player1_score >= 4 or self.player2_score >= 4:
            return self.get_advantage_or_win_score()

        else:
            return self.get_normal_score()
