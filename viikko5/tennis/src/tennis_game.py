class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.m_score1 = 0
        self.m_score2 = 0

    def is_player_one(self, player_name):
        return player_name == self.player1_name

    def won_point(self, player_name):
        if self.is_player_one(player_name):
            self.m_score1 = self.m_score1 + 1
        else:
            self.m_score2 = self.m_score2 + 1

    def get_score(self):
        if self.m_score1 == self.m_score2:
            return self.get_tied_score()

        if self.m_score1 >= 4 or self.m_score2 >= 4:
            return self.get_endgame_score()

        return f"{self.score_name(self.m_score1)}-{self.score_name(self.m_score2)}"

    def get_tied_score(self):
        if self.m_score1 < 3:
            return f"{self.score_name(self.m_score1)}-All"
        return "Deuce"

    def get_endgame_score(self):
        score_difference = self.m_score1 - self.m_score2

        if score_difference == 1:
            return f"Advantage {self.player1_name}"
        if score_difference == -1:
            return f"Advantage {self.player2_name}"
        if score_difference >= 2:
            return f"Win for {self.player1_name}"
        return f"Win for {self.player2_name}"

    def score_name(self, score):
        return ["Love", "Fifteen", "Thirty", "Forty"][score]
