from datetime import date
from utils import stockage


class Player:
    def __init__(self, nom, prenom, identifiant_national_d_echecs,
                 date_de_naissance):
        # Attributs privés (convention : un underscore)
        self._nom = nom
        self._prenom = prenom
        self._identifiant = identifiant_national_d_echecs  # Type AB12345
        self._date_de_naissance = date_de_naissance  # objet datetime.date

    def to_dict(self):
        return {
            "nom": self._nom,
            "prenom": self._prenom,
            "identifiant_national_d_echecs": self._identifiant,
            "date_de_naissance": self._date_de_naissance.isoformat(),
        }

    def save(self):
        """Ajoute le joueur au fichier JSON.

        Lève une ValueError si l'identifiant existe déjà.
        """
        players = stockage.load_players()
        cle = "identifiant_national_d_echecs"
        if any(p[cle] == self._identifiant for p in players):
            raise ValueError(
                f"L'identifiant {self._identifiant} existe déjà."
            )
        players.append(self.to_dict())
        stockage.save_players(players)

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["nom"],
            data["prenom"],
            data["identifiant_national_d_echecs"],
            date.fromisoformat(data["date_de_naissance"]),
        )

    @classmethod
    def load_all(cls):
        return [cls.from_dict(p) for p in stockage.load_players()]

    @property  # équivalent d'un getter
    def nom(self):
        return self._nom

    @property
    def prenom(self):
        return self._prenom

    @property
    def identifiant(self):
        return self._identifiant
