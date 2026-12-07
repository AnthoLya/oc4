from models.player import Player


class Match:
    def __init__(self, player1, player2, score1=0.0, score2=0.0):
        self._player1 = player1  # objet Player
        self._player2 = player2  # objet Player
        self._score1 = score1
        self._score2 = score2

    def creer_match(self):
        print(f"Match créé : {self._player1.nom} vs {self._player2.nom}")

    def definir_resultat(self, score1, score2):
        self._score1 = score1
        self._score2 = score2

    def to_dict(self):
        return {
            "player1": self._player1.to_dict(),
            "player2": self._player2.to_dict(),
            "score1": self._score1,
            "score2": self._score2,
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
        return self._player1

    @property
    def player2(self):
        return self._player2

    @property
    def score1(self):
        return self._score1

    @property
    def score2(self):
        return self._score2