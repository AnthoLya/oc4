from models.player import Player


class Match:
    def __init__(self, player1, player2, score1=None, score2=None):
        self._data = ([player1, score1], [player2, score2])

    def definir_resultat(self, score1, score2):
        self._data[0][1] = score1
        self._data[1][1] = score2

    def to_dict(self):
        return {
            "player1": self.player1.to_dict(),
            "player2": self.player2.to_dict(),
            "score1": self.score1,
            "score2": self.score2,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            Player.from_dict(data["player1"]),
            Player.from_dict(data["player2"]),
            data["score1"],
            data["score2"],
        )

    @property
    def player1(self):
        return self._data[0][0]

    @property
    def player2(self):
        return self._data[1][0]

    @property
    def score1(self):
        return self._data[0][1]

    @property
    def score2(self):
        return self._data[1][1]

    @property
    def data(self):
        """Le match sous la forme demandée : ([joueur, score], [joueur, score])."""
        return self._data
