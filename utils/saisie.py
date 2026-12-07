from datetime import date
import re


def ask_integer(question, defaut):
    while True:
        saisie = input(question)
        if saisie == "":
            return defaut
        if saisie.isnumeric() and int(saisie) > 0:
            return int(saisie)
        print("Veuillez entrer un nombre entier positif.")


def ask_date(question, minimum=None):
    while True:
        saisie = input(question)
        try:
            resultat = date.fromisoformat(saisie)
        except ValueError:
            print("Date invalide. Format attendu : AAAA-MM-JJ.")
            continue
        if minimum is not None and resultat < minimum:
            print("La date ne peut pas être avant le "
                  f"{minimum.isoformat()}.")
            continue
        return resultat


def ask_identifiant(question):
    while True:
        saisie = input(question).strip()
        if re.fullmatch(r"[A-Za-z]{2}\d{5}", saisie):
            return saisie.upper()
        print("Identifiant invalide. Il doit comporter 2 lettres "
              "suivies de 5 chiffres (ex : AB12345).")


def ask_texte(question):
    while True:
        saisie = input(question).strip()
        if saisie:
            return saisie
        print("Ce champ ne peut pas être vide.")
