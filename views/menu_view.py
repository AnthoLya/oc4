from utils.saisie import demander_entier, demander_date


class MenuView:
    def afficher_menu_principal(self):
        print("\n=== Gestionnaire de tournois d'échecs ===")
        print("1. Créer un tournoi")
        print("2. Créer un joueur")
        print("3. Quitter")

    def demander_choix(self):
        return input("Votre choix : ")

    def afficher_message(self, message):
        print(message)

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

    def demander_infos_joueur(self):
        nom = input("Nom : ")
        prenom = input("Prénom : ")
        identifiant = input("Identifiant national d'échecs : ")
        date_de_naissance = demander_date(
            "Date de naissance (AAAA-MM-JJ) : ")
        return nom, prenom, identifiant, date_de_naissance