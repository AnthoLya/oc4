import random
from datetime import date
from models.tour import Tour
from models.player import Player
from models.match import Match
from utils import stockage
from utils.constantes import (
    ERROR_TOURNAMENT_FINISHED,
    ERROR_EVEN_PLAYERS,
    ERROR_ROUND_IN_PROGRESS,
    ROUND_NAME,
)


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

    def add_player(self, player):
        self._players.append(player)

    def calculer_scores(self):
        """Retourne un dict {identifiant du joueur: score total}."""
        scores = {j.identifiant: 0.0 for j in self._players}
        for tour in self._tours:
            for match in tour.matchs:
                scores[match.player1.identifiant] += match.score1 or 0.0
                scores[match.player2.identifiant] += match.score2 or 0.0
        return scores

    def _player_has_already_played(self, player_a, player_b):
        pair = {player_a.identifiant, player_b.identifiant}
        for tour in self._tours:
            for match in tour.matchs:
                if {match.player1.identifiant, match.player2.identifiant} == pair:
                    return True
        return False

    def generate_pairs(self):
        """Crée le prochain Tour. Lève ValueError si c'est impossible."""
        if self._tour_actuel >= self._nombre_de_tours:
            raise ValueError(ERROR_TOURNAMENT_FINISHED)
        if len(self._players) < 2 or len(self._players) % 2 != 0:
            raise ValueError(ERROR_EVEN_PLAYERS)
        if self._tours and not self._tours[-1].tour_est_termine:
            raise ValueError(ERROR_ROUND_IN_PROGRESS)

        players = list(self._players)
        random.shuffle(players)  # départage aléatoire des égalités
        if self._tour_actuel > 0:
            scores = self.calculer_scores()
            players.sort(key=lambda j: scores[j.identifiant], reverse=True)

        matchs = []
        while players:
            player1 = players.pop(0)
            opponent = next((p for p in players
                            if not self._player_has_already_played(player1, p)), players[0])
            players.remove(opponent)
            matchs.append(Match(player1, opponent))

        self._tour_actuel += 1
        tour = Tour(ROUND_NAME.format(number=self._tour_actuel), matchs)
        self._tours.append(tour)
        return tour

    def get_ranking(self):
        """Retourne une liste de (player, score) triée par score décroissant."""
        scores = self.calculer_scores()
        ranking = [(p, scores[p.identifiant]) for p in self._players]
        return sorted(ranking, key=lambda item: (-item[1], item[0].nom, item[0].prenom))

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

    def save(self):
        stockage.save_tournament(self.to_dict())

    @classmethod
    def load_all(cls):
        return [cls.from_dict(d) for d in stockage.load_tournaments()]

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

    @property
    def tour_actuel(self):
        return self._tour_actuel

    @property
    def nombre_de_tours(self):
        return self._nombre_de_tours

    @property
    def est_termine(self):
        return (
            self._tour_actuel >= self._nombre_de_tours
            and bool(self._tours)
            and self._tours[-1].tour_est_termine
        )
