from models.joueur import Joueur
from views.joueur_view import JoueurView
from views.menu_view import MenuView

class PlayerManagementController:
    def __init__(self, menu_vue, vue):
        self.menu_vue = menu_vue
        self.vue = vue
        self.joueurs = []
        
    def menu_joueurs(self):
        en_cours = True
        while en_cours:
            self.menu_vue.afficher_menu_joueurs()
            choix = self.menu_vue.demander_choix()
            if choix == "1":
                self.creer_joueur()
            elif choix == "2":
                self.menu_vue.afficher_message("Bientôt disponible.")
            elif choix == "3":
                en_cours = False
            else:
                self.menu_vue.afficher_message("Choix invalide.")

    def creer_joueur(self):
        nom, prenom, identifiant, date_de_naissance = (
            self.vue.demander_infos_joueur())
        joueur = Joueur(nom, prenom, identifiant, date_de_naissance)
        self.joueurs.append(joueur)
        self.menu_vue.afficher_message(f"Joueur {nom} {prenom} créé.")