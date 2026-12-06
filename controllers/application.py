from models.tournoi import Tournoi
from views.menu_view import MenuView
from models.joueur import Joueur


class Application:
    def __init__(self):
        self.vue = MenuView()
        self.tournoi = None
        self.joueurs = []

    def lancer(self):
        en_cours = True
        while en_cours:
            self.vue.afficher_menu_principal()
            choix = self.vue.demander_choix()
            if choix == "1":
                self.creer_tournoi()
            elif choix == "2":
                self.creer_joueur()                
            elif choix == "3":
                en_cours = False
            else:
                self.vue.afficher_message("Choix invalide.")

    def creer_tournoi(self):
        (nom, lieu, debut, fin,
         nombre_de_tours, description) = (
            self.vue.demander_informations_tournoi())
        self.tournoi = Tournoi(
            nom,
            lieu,
            debut,
            fin,
            description,
            nombre_de_tours,
        )
        self.vue.afficher_message(f"Tournoi « {nom} » créé.")

    def creer_joueur(self):
        nom, prenom, identifiant, date_de_naissance = (
            self.vue.demander_infos_joueur())
        joueur = Joueur(nom, prenom, identifiant, date_de_naissance)
        self.joueurs.append(joueur)
        self.vue.afficher_message(f"Joueur {nom} {prenom} créé.")