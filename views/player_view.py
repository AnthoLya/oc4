from utils.constantes import (
    PROMPT_BIRTH_DATE,
    PROMPT_FIRST_NAME,
    PROMPT_LAST_NAME,
    PROMPT_NATIONAL_ID,
)
from utils.saisie import ask_date, ask_identifiant, ask_texte


class PlayerView:

    def ask_player_info(self):
        nom = ask_texte(PROMPT_LAST_NAME)
        prenom = ask_texte(PROMPT_FIRST_NAME)
        identifiant = ask_identifiant(PROMPT_NATIONAL_ID)
        date_de_naissance = ask_date(PROMPT_BIRTH_DATE)
        return nom, prenom, identifiant, date_de_naissance

    def ask_identifiant(self):
        return ask_identifiant(PROMPT_NATIONAL_ID)
