from models.joueur import Joueur


class Match:
    def __init__(self, joueur1, joueur2, score1=0.0, score2=0.0):
        self._joueur1 = joueur1  # objet Joueur
        self._joueur2 = joueur2  # objet Joueur
        self._score1 = score1
        self._score2 = score2

    def creer_match(self):
        print(f"Match créé : {self._joueur1.nom} vs {self._joueur2.nom}")

    def definir_resultat(self, score1, score2):
        self._score1 = score1
        self._score2 = score2

    def to_dict(self):
        return {
            "joueur1": self._joueur1.to_dict(),
            "joueur2": self._joueur2.to_dict(),
            "score1": self._score1,
            "score2": self._score2,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            Joueur.from_dict(data["joueur1"]),
            Joueur.from_dict(data["joueur2"]),
            data["score1"],
            data["score2"],
        )

    @property
    def joueur1(self):
        return self._joueur1

    @property
    def joueur2(self):
        return self._joueur2

    @property
    def score1(self):
        return self._score1

    @property
    def score2(self):
        return self._score2