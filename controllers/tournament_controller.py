from models.tournament import Tournament
from utils.constantes import (
    INVALID_CHOICE,
    NO_ACTIVE_TOURNAMENT_ERROR,
    NO_ROUND_IN_PROGRESS,
    NO_TOURNAMENT_SAVED,
    PLAYER_ADDED,
    PLAYER_ALREADY_REGISTERED,
    RANKING_FINAL,
    RANKING_PROVISIONAL,
    REGISTRATION_CLOSED,
    ROUND_FINISHED,
    TOURNAMENT_CREATED,
    TOURNAMENT_LOADED,
    TOURNAMENT_QUIT_CHOICE,
)


class TournamentController:

    def __init__(self, menu_view, tournament_view, players):
        self.menu_view = menu_view
        self.tournament_view = tournament_view
        self.players = players
        self.tournaments = Tournament.load_all()
        self.tournament = None  # tournoi actif

    def manage_tournaments(self):
        actions = {
            "1": self.create_tournament,
            "2": self.load_tournament,
            "3": self.add_player_to_tournament,
            "4": self.generate_round,
            "5": self.enter_results,
        }
        is_running = True
        while is_running:
            self.menu_view.display_tournament_menu(self.tournament)
            choice = self.menu_view.ask_user_choice()
            if choice in actions:
                actions[choice]()
            elif choice == TOURNAMENT_QUIT_CHOICE:
                is_running = False
            else:
                self.menu_view.display_message(INVALID_CHOICE)

    def check_active_tournament(self):
        if self.tournament is None:
            self.menu_view.display_message(NO_ACTIVE_TOURNAMENT_ERROR)
            return False
        return True

    def tournament_existe(self, nom, date_de_debut):
        return any(
            t.nom_tournoi.casefold() == nom.casefold()
            and str(t.date_de_debut) == str(date_de_debut)
            for t in self.tournaments
        )

    def create_tournament(self):
        details = self.tournament_view.ask_tournament_details(self.tournament_existe)
        nom, lieu, debut, fin, nombre_de_tours, description = details
        self.tournament = Tournament(
            nom, lieu, debut, fin, description, nombre_de_tours
        )
        self.tournament.save()
        self.tournaments.append(self.tournament)
        self.menu_view.display_message(TOURNAMENT_CREATED.format(name=nom))

    def load_tournament(self):
        if not self.tournaments:
            self.menu_view.display_message(NO_TOURNAMENT_SAVED)
            return
        chosen = self.tournament_view.choose_tournament(self.tournaments)
        if chosen is None:
            return
        self.tournament = chosen
        self.menu_view.display_message(
            TOURNAMENT_LOADED.format(name=chosen.nom_tournoi)
        )

    def add_player_to_tournament(self):
        if not self.check_active_tournament():
            return
        if self.tournament.tours:
            self.menu_view.display_message(REGISTRATION_CLOSED)
            return
        player = self.tournament_view.choose_player(self.players)
        if player is None:
            return
        deja_inscrit = any(
            p.identifiant == player.identifiant
            for p in self.tournament.players
        )
        if deja_inscrit:
            self.menu_view.display_message(PLAYER_ALREADY_REGISTERED)
            return
        self.tournament.add_player(player)
        self.tournament.save()
        self.menu_view.display_message(PLAYER_ADDED.format(name=player.nom))

    def generate_round(self):
        if not self.check_active_tournament():
            return
        try:
            tour = self.tournament.generate_pairs()
        except ValueError as erreur:
            self.menu_view.display_message(str(erreur))
            return
        self.tournament.save()
        self.tournament_view.display_round(tour)

    def enter_results(self):
        if not self.check_active_tournament():
            return
        tours = self.tournament.tours
        if not tours or tours[-1].tour_est_termine:
            self.menu_view.display_message(NO_ROUND_IN_PROGRESS)
            return
        tour = tours[-1]
        for match in tour.matchs:
            if match.score1 is not None:
                continue  # résultat déjà saisi
            score1, score2 = self.tournament_view.ask_match_result(match)
            match.definir_resultat(score1, score2)
            self.tournament.save()
        tour.terminer_tour()
        self.tournament.save()
        self.tournament_view.display_round_scores(tour)
        if len(tours) >= self.tournament.nombre_de_tours:
            titre = RANKING_FINAL
        else:
            titre = RANKING_PROVISIONAL
        self.tournament_view.display_ranking(
            self.tournament.get_ranking(), titre
        )
        self.menu_view.display_message(
            ROUND_FINISHED.format(round_name=tour.nom_de_tour)
        )
