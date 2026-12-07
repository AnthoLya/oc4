import random
from datetime import date
from models.tour import Tour
from models.player import Player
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
        self._players = []                   # list[Player]
        self._description = description

    def create_tournament(self):
        print(f"Tournoi créé : {self._nom_tournoi} à {self._lieu} "
              f"({self._nombre_de_tours} tours)")

    def add_player(self, player):
        self._players.append(player)

    def calculer_scores(self):
        """Retourne un dict {identifiant du joueur: score total}."""
        scores = {j.identifiant: 0.0 for j in self._players}
        for tour in self._tours:
            for match in tour.matchs:
                scores[match.player1.identifiant] += match.score1
                scores[match.player2.identifiant] += match.score2
        return scores


    def generate_pairs(self):
        """Crée le prochain Tour avec ses Matchs et l'ajoute au tournoi."""
        if len(self._players) < 2 or len(self._players) % 2 != 0:
            print("Il faut un nombre pair de joueurs (minimum 2).")
            return None
        
        if self._tour_actuel >= self._nombre_de_tours:
            print("Le tournoi est terminé.")
            return None

        players = list(self._players)  # copie, pour ne pas modifier l'original
        if self._tour_actuel == 0:
            # 1er tour : paires au hasard
            random.shuffle(players)
        else:
            # Tours suivants : on trie par score décroissant
            scores = self.calculer_scores()
            random.shuffle(players)  # départage les égalités au hasard
            players.sort(key=lambda j: scores[j.identifiant],
                         reverse=True)

        # On associe les joueurs deux par deux
        matchs = []
        for i in range(0, len(players) - 1, 2):
            matchs.append(Match(players[i], players[i + 1]))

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
            "joueurs": [j.to_dict() for j in self._players],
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
        tournoi._players = [Player.from_dict(j) for j in data["joueurs"]]
        return tournoi


    @property
    def nom_tournoi(self):
        return self._nom_tournoi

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
    def players(self):
        return self._players

    @property
    def tours(self):
        return self._tours