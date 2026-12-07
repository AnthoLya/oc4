from models.player import Joueur


class PlayerManagementController:
    def __init__(self, menu_view, player_view, tournament_controller):
        self.menu_view = menu_view
        self.player_view = player_view
        self.tournament_controller = tournament_controller
        self.players = []

    def menu_joueurs(self):
        en_cours = True
        while en_cours:
            self.menu_view.afficher_menu_joueurs()
            choix = self.menu_view.demander_choix()
            if choix == "1":
                self.creer_joueur()
            elif choix == "2":
                self.menu_view.afficher_message("Bientôt disponible.")
            elif choix == "3":
                en_cours = False
            else:
                self.menu_view.afficher_message("Choix invalide.")

    def creer_joueur(self):
        nom, prenom, identifiant, date_de_naissance = (
            self.player_view.demander_infos_joueur())
        joueur = Joueur(nom, prenom, identifiant, date_de_naissance)
        self.players.append(joueur)
        self.menu_view.afficher_message(f"Joueur {nom} {prenom} créé.")

    def ajouter_joueur_a_tournoi(self, joueur, tournoi):
        if not self.tournament_controller.verifier_tournoi_actif():
            return

        joueur.ajouter_joueur_a_tournoi(tournoi)

        if joueur not in self.players:
            self.players.append(joueur)

        if tournoi not in self.tournament_controller.tournois:
            self.tournament_controller.tournois.append(tournoi)

        self.tournament_controller.tournoi.ajouter_joueur(joueur)