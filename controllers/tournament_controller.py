from models.tournament import Tournament
from utils.stockage import load_tournaments, save_tournament


class TournamentController:

    def __init__(self, menu_view, tournament_view, players):
        self.menu_view = menu_view
        self.tournament_view = tournament_view
        self.players = players
        self.tournaments = [
            Tournament.from_dict(d) for d in load_tournaments()
        ]
        self.tournament = None  # tournoi actif

    def manage_tournaments(self):
        is_running = True
        while is_running:
            self.menu_view.display_tournament_menu()
            choice = self.menu_view.ask_user_choice()
            if choice == "1":
                self.create_tournament()
            elif choice == "2":
                self.load_tournament()
            elif choice == "3":
                self.add_player_to_tournament()
            elif choice == "4":
                self.generate_round()
            elif choice == "5":
                self.enter_results()
            elif choice == "6":
                is_running = False
            else:
                self.menu_view.display_message("Choix invalide.")

    def create_tournament(self):
        (nom, lieu, debut, fin,
         nombre_de_tours, description) = (
            self.tournament_view.ask_tournament_details())
        self.tournament = Tournament(
            nom, lieu, debut, fin, description, nombre_de_tours
        )
        self.tournaments.append(self.tournament)
        self.save_current()
        self.menu_view.display_message(
            f"Tournoi '{nom}' créé avec succès."
        )

    def check_active_tournament(self):
        if self.tournament is None:
            self.menu_view.display_message(
                "Vous devez d'abord créer ou charger un tournoi."
            )
            return False
        return True

    def load_tournament(self):
        if not self.tournaments:
            self.menu_view.display_message("Aucun tournoi enregistré.")
            return
        chosen = self.tournament_view.choose_tournament(self.tournaments)
        if chosen is None:
            return
        self.tournament = chosen
        self.menu_view.display_message(
            f"Tournoi '{chosen.nom_tournoi}' chargé avec succès."
        )

    def add_player_to_tournament(self):
        if not self.check_active_tournament():
            return
        if self.tournament.tours:
            self.menu_view.display_message(
                "Le tournoi a déjà commencé : inscriptions fermées."
            )
            return
        player = self.tournament_view.choose_player(self.players)
        if player is None:
            return
        deja_inscrit = any(
            p.identifiant == player.identifiant
            for p in self.tournament.players
        )
        if deja_inscrit:
            self.menu_view.display_message(
                "Ce joueur participe déjà au tournoi."
            )
            return
        self.tournament.add_player(player)
        self.save_current()
        self.menu_view.display_message(
            f"Joueur {player.nom} ajouté au tournoi."
        )

    def generate_round(self):
        if not self.check_active_tournament():
            return
        try:
            tour = self.tournament.generate_pairs()
        except ValueError as erreur:
            self.menu_view.display_message(str(erreur))
            return
        self.save_current()
        self.tournament_view.display_round(tour)

    def enter_results(self):
        if not self.check_active_tournament():
            return
        if not self.tournament.tours or self.tournament.tours[-1].tour_est_termine:
            self.menu_view.display_message("Aucun tour en cours : générez d'abord un tour.")
            return
        tour = self.tournament.tours[-1]
        for match in tour.matchs:
            score1, score2 = self.tournament_view.ask_match_result(match)
            match.definir_resultat(score1, score2)
        tour.terminer_tour()
        self.save_current()
        self.tournament_view.display_round_scores(tour)
        if len(self.tournament.tours) >= self.tournament.nombre_de_tours:
            self.tournament_view.display_ranking(self.tournament.get_ranking(), "Classement final")
        else:
            self.tournament_view.display_ranking(self.tournament.get_ranking(), "Classement provisoire")
        self.menu_view.display_message(f"{tour.nom_de_tour} terminé.")

    def save_current(self):
        if self.tournament is not None:
            save_tournament(self.tournament.to_dict())
