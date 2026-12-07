from models.tournament import Tournament


class TournamentManager:
    def __init__(self, menu_view, tournament_view):
        self.menu_view = menu_view
        self.tournament_view = tournament_view
        self.tournament = None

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
            self.tournament_view.demander_informations_tournoi())
        self.tournament = Tournament(
            nom,
            lieu,
            debut,
            fin,
            description,
            nombre_de_tours,
        )
        self.menu_view.afficher_message(f"Tournoi « {nom} » créé.")
        self.menu_joueurs()

    def verifier_tournoi_actif(self):
        if self.tournament is None:
            self.menu_view.afficher_message(
                "Vous devez d'abord créer ou charger un tournoi."
            )
            return False

        return True

    def menu_joueurs(self):
        en_cours = True
        while en_cours:
            self.menu_view.afficher_menu_joueurs()
            choix = self.menu_view.demander_choix()
            if choix == "1":
                self.creer_joueur()
            elif choix == "2":
                self.ajouter_joueur_a_tournoi()
            elif choix == "3":
                en_cours = False
            else:
                self.menu_view.afficher_message(
                    "Choix invalide."
                )


    def charger_tournoi(self):
        self.menu_view.afficher_message("Bientôt disponible.")