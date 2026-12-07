from models.player import Player
from utils import stockage


class PlayerController:
    def __init__(self, menu_view, player_view):
        self.menu_view = menu_view
        self.player_view = player_view
        self.utils = stockage
        self.players = [Player.from_dict(p) for p in self.utils.load_players()]

    def manage_players(self):
        is_running = True
        while is_running:
            self.menu_view.display_player_menu()
            choice = self.menu_view.ask_user_choice()
            if choice == "1":
                self.create_player()
            elif choice == "2":
                is_running = False
            else:
                self.menu_view.display_message(
                    "Choix invalide."
                )

    def create_player(self):
        nom, prenom, identifiant, date_de_naissance = (
            self.player_view.ask_player_info())
        player = Player(nom, prenom, identifiant, date_de_naissance)
        self.players.append(player)
        self.menu_view.display_message(
            f"Joueur {nom} {prenom} créé."
        )
        self.utils.save_players([p.to_dict() for p in self.players])
