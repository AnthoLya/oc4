from models.tournoi import Tournoi


class TournamentManager:
    def __init__(self, menu_view, tournoi_view):
        self.menu_view = menu_view
        self.tournoi_view = tournoi_view
        self.tournoi = None

    def menu_tournois(self):
        en_cours = True
        while en_cours:
            self.menu_view.afficher_menu_tournois()
            choix = self.menu_view.demander_choix()
            if choix == "1":
                self.creer_tournoi()
            elif choix == "2":
                self.charger_tournoi()
            elif choix == "3":
                en_cours = False
            else:
                self.menu_view.afficher_message("Choix invalide.")

    def creer_tournoi(self):
        (nom, lieu, debut, fin,
         nombre_de_tours, description) = (
            self.tournoi_view.demander_informations_tournoi())
        self.tournoi = Tournoi(
            nom,
            lieu,
            debut,
            fin,
            description,
            nombre_de_tours,
        )
        self.menu_view.afficher_message(f"Tournoi « {nom} » créé.")

    def charger_tournoi(self):
        self.menu_view.afficher_message("Bientôt disponible.")