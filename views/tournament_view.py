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
    