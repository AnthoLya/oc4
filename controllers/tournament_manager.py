from models.tournoi import Tournoi


class TournamentManager:
    def __init__(self, menu_vue, tournoi_vue):
        self.menu_vue = menu_vue
        self.tournoi_vue = tournoi_vue
        self.tournoi = None

    def menu_tournois(self):
        en_cours = True
        while en_cours:
            self.menu_vue.afficher_menu_tournois()
            choix = self.menu_vue.demander_choix()
            if choix == "1":
                self.creer_tournoi()
            elif choix == "2":
                self.charger_tournoi()
            elif choix == "3":
                en_cours = False
            else:
                self.menu_vue.afficher_message("Choix invalide.")

    def creer_tournoi(self):
        (nom, lieu, debut, fin,
         nombre_de_tours, description) = (
            self.tournoi_vue.demander_informations_tournoi())
        self.tournoi = Tournoi(
            nom,
            lieu,
            debut,
            fin,
            description,
            nombre_de_tours,
        )
        self.menu_vue.afficher_message(f"Tournoi « {nom} » créé.")

    def charger_tournoi(self):
        self.menu_vue.afficher_message("Bientôt disponible.")