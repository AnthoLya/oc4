from utils.saisie import demander_entier, demander_date

class TournoiView:

    def demander_informations_tournoi(self):
        nom_tournoi = input("Nom du tournoi : ")
        lieu = input("Lieu : ")
        date_de_debut = demander_date("Date de début (AAAA-MM-JJ) : ")
        date_de_fin = demander_date("Date de fin (AAAA-MM-JJ) : ",
                                    minimum=date_de_debut)
        nombre_de_tours = demander_entier(
            "Nombre de tours (4 par défaut) : ", 4)
        description = input("Description : ")
        return (nom_tournoi, lieu, date_de_debut, date_de_fin,
                nombre_de_tours, description)
    