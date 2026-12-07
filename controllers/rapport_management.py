from models.tournoi import Tournoi
from utils.stockage import charger_tournoi, lister_tournois

class RapportManagementController:
    def __init__(self, menu_vue, vue, joueurs_controller,
                 tournois_controller):
        self.menu_vue = menu_vue
        self.vue = vue
        self.joueurs_controller = joueurs_controller
        self.tournois_controller = tournois_controller

    def menu_rapports(self):
        en_cours = True
        while en_cours:
            self.menu_vue.afficher_menu_rapports()
            choix = self.menu_vue.demander_choix()
            if choix == "1":
                self.afficher_rapport_joueurs()
            elif choix == "2":
                self.afficher_rapport_tournois()
            elif choix == "3":
                self.afficher_rapport_detail_tournoi()
            elif choix == "4":
                en_cours = False
            else:
                self.menu_vue.afficher_message("Choix invalide.")

    def afficher_rapport_joueurs(self):
        joueurs = sorted(self.joueurs_controller.joueurs,
                         key=lambda j: (j.nom, j.prenom))
        self.vue.afficher_liste_joueurs(joueurs)

    def _charger_tous_les_tournois(self):
        return [Tournoi.from_dict(charger_tournoi(nom))
                for nom in lister_tournois()]

    def afficher_rapport_tournois(self):
        tournois = sorted(self._charger_tous_les_tournois(),
                          key=lambda t: t.nom.lower())
        self.vue.afficher_liste_tournois(tournois)

    def afficher_rapport_detail_tournoi(self):
        tournois = self._charger_tous_les_tournois()
        if not tournois:
            self.menu_vue.afficher_message("Aucun tournoi enregistré.")
            return
        tournoi = self.vue.choisir_tournoi(tournois)
        self.vue.afficher_detail_tournoi(tournoi)