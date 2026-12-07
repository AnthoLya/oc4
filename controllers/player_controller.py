from models.player import Player
from utils import stockage

class PlayerController:
    def __init__(self, menu_view, player_view, tournament_controller):
        self.menu_view = menu_view
        self.player_view = player_view
        self.tournament_controller = tournament_controller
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
                self.add_player_to_tournament()
            elif choice == "3":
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


    def add_player_to_tournament(self):
        if not self.tournament_controller.check_active_tournament():
            return
        tournament = self.tournament_controller.tournament
        player = self.player_view.choose_player(self.players)
        if player is None:
            return
        if all(p.identifiant != player.identifiant for p in tournament.players):
            tournament.add_player(player)
            self.menu_view.display_message(
                f"Joueur {player.nom} ajouté au tournoi."
            )
        else:
            self.menu_view.display_message(
                "Ce joueur participe déjà au tournoi."
            )
        self.tournament_controller.save_current()
     