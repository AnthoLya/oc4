from models.joueur import Joueur
from views.joueur_view import JoueurView
from views.menu_view import MenuView

class PlayerManagementController:
    def __init__(self, menu_view, joueur_view):
        self.menu_view = menu_view
        self.joueur_view = joueur_view
        self.joueurs = []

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
            self.joueur_view.demander_infos_joueur())
        joueur = Joueur(nom, prenom, identifiant, date_de_naissance)
        self.joueurs.append(joueur)
        self.menu_view.afficher_message(f"Joueur {nom} {prenom} créé.")