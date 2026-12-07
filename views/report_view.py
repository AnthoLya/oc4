from utils.saisie import demander_entier

class RapportView:
    def afficher_liste_joueurs(self, joueurs):
        if not joueurs:
            print("Aucun joueur enregistré.")
            return
        print("\n--- Joueurs (ordre alphabétique) ---")
        for joueur in joueurs:
            print(f"{joueur.nom} {joueur.prenom} "
                  f"({joueur.identifiant})")

    def afficher_liste_tournois(self, tournois):
        if not tournois:
            print("Aucun tournoi enregistré.")
            return
        print("\n--- Tournois ---")
        for tournoi in tournois:
            print(f"{tournoi.nom} - {tournoi.lieu} "
                  f"({tournoi.date_de_debut} au {tournoi.date_de_fin})")

    def choisir_tournoi(self, tournois):
        print("\nTournois disponibles :")
        for numero, tournoi in enumerate(tournois, start=1):
            print(f"{numero}. {tournoi.nom}")
        while True:
            numero = demander_entier("Numéro du tournoi : ")
            if numero <= len(tournois):
                return tournois[numero - 1]
            print("Ce numéro n'existe pas.")

    def afficher_detail_tournoi(self, tournoi):
        print(f"\n=== {tournoi.nom} ===")
        print(f"Lieu : {tournoi.lieu}")
        print(f"Du {tournoi.date_de_debut} au {tournoi.date_de_fin}")
        print(f"Description : {tournoi.description}")
        print("\nJoueurs :")
        joueurs = sorted(tournoi.joueurs,
                         key=lambda j: (j.nom, j.prenom))
        for joueur in joueurs:
            print(f"  - {joueur.nom} {joueur.prenom}")
        for tour in tournoi.tours:
            print(f"\n{tour.nom_de_tour}")
            for match in tour.matchs:
                print(f"  {match.joueur1.nom} ({match.score1}) vs "
                      f"{match.joueur2.nom} ({match.score2})")