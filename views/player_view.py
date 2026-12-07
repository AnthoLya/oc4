from utils.saisie import demander_date

class PlayerView:
    def __init__(self):
        pass        

    def demander_infos_joueur(self):
        nom = input("Nom : ")
        prenom = input("Prénom : ")
        identifiant = input("Identifiant national d'échecs : ")
        date_de_naissance = demander_date(
            "Date de naissance (AAAA-MM-JJ) : ")
        return nom, prenom, identifiant, date_de_naissance