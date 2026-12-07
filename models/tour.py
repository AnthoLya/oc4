from datetime import datetime
from models.match import Match

class Tour:
    def __init__(self, nom_de_tour, matchs=None):
        self._nom_de_tour = nom_de_tour
        self._matchs = matchs if matchs is not None else []  # list[Match]
        self._date_et_heure_debut = datetime.now()
        self._date_et_heure_fin = None  # pas encore terminé

    def creer_tour(self):
        print(f"Tour créé avec {len(self._matchs)} matchs")

    def terminer_tour(self):
        self._date_et_heure_fin = datetime.now()

    def to_dict(self):
        return {
            "nom_de_tour": self._nom_de_tour,
            "matchs": [m.to_dict() for m in self._matchs],
            "date_et_heure_debut": self._date_et_heure_debut.isoformat(),
            "date_et_heure_fin": (self._date_et_heure_fin.isoformat()
                                  if self._date_et_heure_fin else None),
        }

    @classmethod
    def from_dict(cls, data):
        matchs = [Match.from_dict(m) for m in data["matchs"]]
        tour = cls(data["nom_de_tour"], matchs)
        tour._date_et_heure_debut = datetime.fromisoformat(data["date_et_heure_debut"])
        if data["date_et_heure_fin"]:
            tour._date_et_heure_fin = datetime.fromisoformat(data["date_et_heure_fin"])
        return tour

    @property
    def matchs(self):
        return self._matchs
    
    @property
    def nom_de_tour(self):
        return self._nom_de_tour

    @property
    def date_et_heure_debut(self):
        return self._date_et_heure_debut

    @property
    def date_et_heure_fin(self):
        return self._date_et_heure_fin

    @property
    def tour_est_termine(self):
        return self._date_et_heure_fin is not None
    