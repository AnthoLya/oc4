from models.tournament import Tournament

class TournamentController:
    def __init__(self, menu_view, tournament_view):
        self.menu_view = menu_view
        self.tournament_view = tournament_view
        self.tournament = None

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
                is_running = False
            else:
                self.menu_view.display_message(
                    "Choix invalide."
                )

    def create_tournament(self):
        (nom, lieu, debut, fin,
         nombre_de_tours, description) = (
            self.tournament_view.ask_tournament_details())
        self.tournament = Tournament(
            nom,
            lieu,
            debut,
            fin,
            description,
            nombre_de_tours,
        )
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
        self.menu_view.display_message(
            "Bientôt disponible."
        )