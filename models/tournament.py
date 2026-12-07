import random
from datetime import date
from datetime import datetime
from models.tour import Tour
from models.player import Joueur
from models.match import Match

class Tournament:
    def __init__(self, nom_tournoi, lieu, date_de_debut, date_de_fin,
                 description="", nombre_de_tours=4):
        self._nom_tournoi = nom_tournoi
        self._lieu = lieu
        self._date_de_debut = date_de_debut      # datetime.date
        self._date_de_fin = date_de_fin          # datetime.date
        self._nombre_de_tours = nombre_de_tours  # 4 par défaut
        self._tour_actuel = 0                 # aucun tour joué au départ
        self._tours = []                     # list[Tour]
        self._joueurs = []                   # list[Joueur]
        self._description = description

    def creer_tournoi(self):
        print(f"Tournoi créé : {self._nom_tournoi} à {self._lieu} "
              f"({self._nombre_de_tours} tours)")

    def ajouter_joueur(self, joueur):
        self._joueurs.append(joueur)

    def calculer_scores(self):
        """Retourne un dict {identifiant du joueur: score total}."""
        scores = {j.identifiant: 0.0 for j in self._joueurs}
        for tour in self._tours:
            for match in tour.matchs:
                scores[match.joueur1.identifiant] += match.score1
                scores[match.joueur2.identifiant] += match.score2
        return scores

    def generer_paires(self):
        """Crée le prochain Tour avec ses Matchs et l'ajoute au tournoi."""
        if self._tour_actuel >= self._nombre_de_tours:
            print("Le tournoi est terminé.")
            return None

        joueurs = list(self._joueurs)  # copie, pour ne pas modifier l'original
        if self._tour_actuel == 0:
            # 1er tour : paires au hasard
            random.shuffle(joueurs)
        else:
            # Tours suivants : on trie par score décroissant
            scores = self.calculer_scores()
            random.shuffle(joueurs)  # départage les égalités au hasard
            joueurs.sort(key=lambda j: scores[j.identifiant],
                         reverse=True)

        # On associe les joueurs deux par deux
        matchs = []
        for i in range(0, len(joueurs) - 1, 2):
            matchs.append(Match(joueurs[i], joueurs[i + 1]))

        self._tour_actuel += 1
        tour = Tour(f"Round {self._tour_actuel}", matchs)
        self._tours.append(tour)
        return tour

    def to_dict(self):
        return {
            "nom_tournoi": self._nom_tournoi,
            "lieu": self._lieu,
            "date_de_debut": self._date_de_debut.isoformat(),
            "date_de_fin": self._date_de_fin.isoformat(),
            "nombre_de_tours": self._nombre_de_tours,
            "tour_actuel": self._tour_actuel,
            "tours": [t.to_dict() for t in self._tours],
            "joueurs": [j.to_dict() for j in self._joueurs],
            "description": self._description,
        }

    @classmethod
    def from_dict(cls, data):
        tournoi = cls(
            data["nom_tournoi"],
            data["lieu"],
            date.fromisoformat(data["date_de_debut"]),
            date.fromisoformat(data["date_de_fin"]),
            data["description"],
            data["nombre_de_tours"],
        )
        tournoi._tour_actuel = data["tour_actuel"]
        tournoi._tours = [Tour.from_dict(t) for t in data["tours"]]
        tournoi._joueurs = [Joueur.from_dict(j) for j in data["joueurs"]]
        return tournoi


    @property
    def nom(self):
        return self._nom

    @property
    def lieu(self):
        return self._lieu

    @property
    def date_de_debut(self):
        return self._date_de_debut

    @property
    def date_de_fin(self):
        return self._date_de_fin

    @property
    def description(self):
        return self._description

    @property
    def joueurs(self):
        return self._joueurs

    @property
    def tours(self):
        return self._tours