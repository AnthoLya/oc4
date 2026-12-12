from models.player import Player
from utils.constantes import (
    DUPLICATE_ID_ERROR,
    INVALID_CHOICE,
    PLAYER_CREATED,
    PLAYER_QUIT_CHOICE,
)


class PlayerController:
    def __init__(self, menu_view, player_view):
        self.menu_view = menu_view
        self.player_view = player_view
        self.players = Player.load_all()

    def manage_players(self):
        actions = {
            "1": self.create_player,
        }
        is_running = True
        while is_running:
            self.menu_view.display_player_menu()
            choice = self.menu_view.ask_user_choice()
            if choice in actions:
                actions[choice]()
            elif choice == PLAYER_QUIT_CHOICE:
                is_running = False
            else:
                self.menu_view.display_message(INVALID_CHOICE)

    def identifiant_existe(self, identifiant):
        return any(p.identifiant == identifiant for p in self.players)

    def create_player(self):
        nom, prenom, identifiant, date_de_naissance = (
            self.player_view.ask_player_info()
        )
        identifiant = identifiant.strip().upper()
        while self.identifiant_existe(identifiant):
            self.menu_view.display_message(DUPLICATE_ID_ERROR)
            identifiant = self.player_view.ask_identifiant().strip().upper()
        player = Player(nom, prenom, identifiant, date_de_naissance)
        player.save()
        self.players.append(player)
        self.menu_view.display_message(
            PLAYER_CREATED.format(nom=nom, prenom=prenom)
        )
