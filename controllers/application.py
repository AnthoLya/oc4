from controllers.player_management import PlayerManagementController
from controllers.rapport_management import RapportManagementController
from controllers.tournament_manager import TournamentManager
from views.joueur_view import JoueurView
from views.menu_view import MenuView
from views.rapport_view import RapportView
from views.tournoi_view import TournoiView


class Application:
    def __init__(self):
        self.menu_view = MenuView()
        self.joueurs_controller = PlayerManagementController(
            self.menu_view, JoueurView())
        self.tournois_controller = TournamentManager(
            self.menu_view, TournoiView())
        self.rapports_controller = RapportManagementController(
            self.menu_view, RapportView(),
            self.joueurs_controller, self.tournois_controller)

    def lancer(self):
        en_cours = True
        while en_cours:
            self.menu_view.afficher_menu_principal()
            choix = self.menu_view.demander_choix()
            if choix == "1":
                self.tournois_controller.menu_tournois()
            elif choix == "2":
                self.joueurs_controller.menu_joueurs()
            elif choix == "3":
                self.rapports_controller.menu_rapports()
            elif choix == "4":
                en_cours = False
            else:
                self.menu_view.afficher_message("Choix invalide.")