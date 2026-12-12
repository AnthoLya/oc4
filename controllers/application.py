from controllers.player_controller import PlayerController
from controllers.report_controller import ReportController
from controllers.tournament_controller import TournamentController
from views.player_view import PlayerView
from views.menu_view import MenuView
from views.report_view import ReportView
from views.tournament_view import TournamentView
from utils.constantes import INVALID_CHOICE, MAIN_QUIT_CHOICE


class Application:
    def __init__(self):
        self.menu_view = MenuView()

        self.player_controller = PlayerController(
            self.menu_view, PlayerView()
        )

        self.tournament_controller = TournamentController(
            self.menu_view, TournamentView(),
            self.player_controller.players
        )

        self.report_controller = ReportController(
            self.menu_view, ReportView(),
            self.player_controller, self.tournament_controller
        )

    def run(self):
        actions = {
            "1": self.tournament_controller.manage_tournaments,
            "2": self.player_controller.manage_players,
            "3": self.report_controller.manage_reports,
        }
        is_running = True
        while is_running:
            self.menu_view.display_main_menu()
            choice = self.menu_view.ask_user_choice()
            if choice in actions:
                actions[choice]()
            elif choice == MAIN_QUIT_CHOICE:
                is_running = False
            else:
                self.menu_view.display_message(INVALID_CHOICE)
