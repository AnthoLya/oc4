from datetime import date
import re

from utils.constantes import (
    ERROR_DATE_TOO_EARLY,
    ERROR_EMPTY_FIELD,
    ERROR_INVALID_DATE,
    ERROR_INVALID_ID,
    ERROR_POSITIVE_INTEGER,
    ID_PATTERN,
)


def ask_integer(question, defaut):
    while True:
        saisie = input(question)
        if saisie == "":
            return defaut
        if saisie.isdecimal() and int(saisie) > 0:
            return int(saisie)
        print(ERROR_POSITIVE_INTEGER)


def ask_date(question, minimum=None):
    while True:
        saisie = input(question)
        try:
            resultat = date.fromisoformat(saisie)
        except ValueError:
            print(ERROR_INVALID_DATE)
            continue
        if minimum is not None and resultat < minimum:
            print(ERROR_DATE_TOO_EARLY.format(
                minimum=minimum.isoformat()
            ))
            continue
        return resultat


def ask_identifiant(question):
    while True:
        saisie = input(question).strip()
        if re.fullmatch(ID_PATTERN, saisie):
            return saisie.upper()
        print(ERROR_INVALID_ID)


def ask_texte(question):
    while True:
        saisie = input(question).strip()
        if saisie:
            return saisie
        print(ERROR_EMPTY_FIELD)
