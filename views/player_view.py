from utils.saisie import ask_date, ask_identifiant, ask_texte


class PlayerView:
    def __init__(self):
        pass

    def ask_player_info(self):
        nom = ask_texte("Nom : ")
        prenom = ask_texte("Prénom : ")
        identifiant = ask_identifiant("Identifiant national d'échecs (type AB12345) : ")
        date_de_naissance = ask_date(
            "Date de naissance (AAAA-MM-JJ) : ")
        return nom, prenom, identifiant, date_de_naissance

