from utils.constantes import (
    MAIN_MENU_TITLE, MAIN_MENU_OPTIONS,
    TOURNAMENT_MENU_TITLE, TOURNAMENT_MENU_OPTIONS,
    PLAYER_MENU_TITLE, PLAYER_MENU_OPTIONS,
    REPORT_MENU_TITLE, REPORT_MENU_OPTIONS,
    ACTIVE_TOURNAMENT_LABEL, NO_ACTIVE_TOURNAMENT,
    CHOICE_PROMPT, PROMPT_MESSAGE,
)
from utils.screen import clear_screen


class MenuView:
    def _display_menu(self, title, options, status=None):
        clear_screen()
        print(f"\n{title}")
        if status:
            print(status)
            print("-" * len(status))
        for number, option in enumerate(options, start=1):
            print(f"{number}. {option}")

    def display_main_menu(self):
        self._display_menu(MAIN_MENU_TITLE, MAIN_MENU_OPTIONS)

    def display_tournament_menu(self, tournament=None):
        if tournament:
            status = ACTIVE_TOURNAMENT_LABEL.format(name=tournament.nom_tournoi)
        else:
            status = NO_ACTIVE_TOURNAMENT
        self._display_menu(TOURNAMENT_MENU_TITLE, TOURNAMENT_MENU_OPTIONS, status)

    def display_player_menu(self):
        self._display_menu(PLAYER_MENU_TITLE, PLAYER_MENU_OPTIONS)

    def display_report_menu(self):
        self._display_menu(REPORT_MENU_TITLE, REPORT_MENU_OPTIONS)

    def display_message(self, message):
        print(f"\n{message}")
        input(PROMPT_MESSAGE)

    def ask_user_choice(self):
        return input(CHOICE_PROMPT)
