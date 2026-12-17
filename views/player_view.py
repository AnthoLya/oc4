from utils.constantes import (
    DUPLICATE_ID_ERROR,
    PROMPT_BIRTH_DATE,
    PROMPT_FIRST_NAME,
    PROMPT_LAST_NAME,
    PROMPT_NATIONAL_ID,
)
from utils.saisie import ask_date, ask_identifiant, ask_texte
from datetime import date


class PlayerView:

    def ask_player_info(self, identifiant_existe):
        nom = ask_texte(PROMPT_LAST_NAME)
        prenom = ask_texte(PROMPT_FIRST_NAME)
        identifiant = self.ask_identifiant()
        while identifiant_existe(identifiant):
            print(DUPLICATE_ID_ERROR)
            identifiant = self.ask_identifiant()
        date_de_naissance = ask_date(PROMPT_BIRTH_DATE, maximum=date.today())
        return nom, prenom, identifiant, date_de_naissance

    def ask_identifiant(self):
        return ask_identifiant(PROMPT_NATIONAL_ID)
