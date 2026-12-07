from utils.saisie import ask_integer, ask_date

class TournamentView:

    def ask_tournament_details(self):
        nom_tournoi = input("Nom du tournoi : ")
        lieu = input("Lieu : ")
        date_de_debut = ask_date("Date de début (AAAA-MM-JJ) : ")
        date_de_fin = ask_date("Date de fin (AAAA-MM-JJ) : ",
                                minimum=date_de_debut)
        nombre_de_tours = ask_integer(
            "Nombre de tours (4 par défaut) : ", 4)
        description = input("Description : ")
        return (nom_tournoi, lieu, date_de_debut, date_de_fin,
                nombre_de_tours, description)

    def display_tournament_list(self, tournaments):
        if not tournaments:
            print("Aucun tournoi enregistré.")
            return
        print("\n--- Tournois ---")
        for tournoi in tournaments:
            print(f"{tournoi.nom_tournoi} - {tournoi.lieu} "
                  f"({tournoi.date_de_debut} au {tournoi.date_de_fin})")

    def choose_tournament(self, tournaments):
        print("\nTournois disponibles :")
        for numero, tournoi in enumerate(tournaments, start=1):
            print(f"{numero}. {tournoi.nom_tournoi} - {tournoi.lieu} "
                  f"({tournoi.date_de_debut} au {tournoi.date_de_fin})")
        while True:
            numero = ask_integer("Numéro du tournoi : ", defaut=0)
            if 1 <= numero <= len(tournaments):
                return tournaments[numero - 1]
            print("Ce numéro n'existe pas.")