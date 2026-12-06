from models.joueur import Joueur


class TournoiController:
    def __init__(self, tournoi, vue):
        self.tournoi = tournoi
        self.vue = vue

    def ajouter_joueur(self):
        nom, prenom, identifiant, date_de_naissance = self.vue.demander_infos_joueur()
        joueur = Joueur(nom, prenom, identifiant, date_de_naissance)
        self.tournoi.ajouter_joueur(joueur)
        self.sauvegarder()