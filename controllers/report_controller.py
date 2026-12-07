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
                self.display_tournament_info()
            elif choice == "4":
                self.display_tournament_players()
            elif choice == "5":
                self.display_tournament_rounds()
            elif choice == "6":
                is_running = False
            else:
                self.menu_view.display_message("Choix invalide.")

    def manage_reports(self):
        self.report_menu()

    @staticmethod
    def _sort_players(players):
        return sorted(
            players, key=lambda p: (p.nom.lower(), p.prenom.lower())
        )

    def _choose_tournament(self):
        tournaments = self.tournament_controller.tournaments
        if not tournaments:
            self.menu_view.display_message("Aucun tournoi enregistré.")
            return None
        return self.report_view.choose_tournament(tournaments)

    def display_player_report(self):
        players = self._sort_players(self.player_controller.players)
        self.report_view.display_player_list(players)

    def display_tournament_report(self):
        tournaments = sorted(
            self.tournament_controller.tournaments,
            key=lambda t: t.nom_tournoi.lower(),
        )
        self.report_view.display_tournament_list(tournaments)

    def display_tournament_info(self):
        tournament = self._choose_tournament()
        if tournament is not None:
            self.report_view.display_tournament_info(tournament)

    def display_tournament_players(self):
        tournament = self._choose_tournament()
        if tournament is not None:
            players = self._sort_players(tournament.players)
            self.report_view.display_player_list(players)

    def display_tournament_rounds(self):
        tournament = self._choose_tournament()
        if tournament is not None:
            self.report_view.display_rounds(tournament)
