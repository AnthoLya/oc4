from models.tournament import Tournament
from utils.stockage import load_tournament, list_tournaments

class ReportController:
    def __init__(self, menu_view, report_view, player_controller,
                 tournament_controller):
        self.menu_view = menu_view
        self.report_view = report_view
        self.player_controller = player_controller
        self.tournament_controller = tournament_controller

    def report_menu(self):
        is_running = True
        while is_running:
            self.menu_view.display_report_menu()
            choice = self.menu_view.ask_user_choice()
            if choice == "1":
                self.display_player_report()
            elif choice == "2":
                self.display_tournament_report()
            elif choice == "3":
                self.display_tournament_details()
            elif choice == "4":
                is_running = False
            else:
                self.menu_view.display_message(
                    "Choix invalide."
                )

    def manage_reports(self):
        self.report_menu()

    def display_player_report(self):
        players = sorted(self.player_controller.players,
                         key=lambda p: (p.nom, p.prenom))
        self.report_view.display_player_list(players)

    def _load_all_tournaments(self):
        return [Tournament.from_dict(load_tournament(name))
                for name in list_tournaments()]

    def display_tournament_report(self):
        tournaments = sorted(self._load_all_tournaments(),
                          key=lambda t: t.nom.lower())
        self.report_view.display_tournament_list(tournaments)

    def display_tournament_details(self):
        tournaments = self._load_all_tournaments()
        if not tournaments:
            self.menu_view.display_message(
                "Aucun tournoi enregistré."
            )
            return
        tournament = self.report_view.choose_tournament(tournaments)
        self.report_view.display_tournament_details(tournament)