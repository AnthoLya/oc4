from utils.saisie import ask_date

class PlayerView:
    def __init__(self):
        pass        

    def ask_player_info(self):
        nom = input("Nom : ")
        prenom = input("Prénom : ")
        identifiant = input("Identifiant national d'échecs : ")
        date_de_naissance = ask_date(
            "Date de naissance (AAAA-MM-JJ) : ")
        return nom, prenom, identifiant, date_de_naissance  

    def choose_player(self, players):
        if not players:
            print("Aucun joueur disponible.")
            return None
        print("\n--- Choisir un joueur ---")
        for index, player in enumerate(players, start=1):
            print(f"{index}. {player.nom} {player.prenom}")
        choice = input("Votre choix (numéro) : ")
        try:
            choice_index = int(choice) - 1
            if 0 <= choice_index < len(players):
                return players[choice_index]
            else:
                print("Choix invalide.")
                return None
        except ValueError:
            print("Choix invalide.")
            return None