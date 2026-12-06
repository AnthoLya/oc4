from datetime import date


def demander_entier(question, defaut):
    while True:
        saisie = input(question)
        if saisie == "":
            return defaut
        if saisie.isnumeric() and int(saisie) > 0:
            return int(saisie)
        print("Veuillez entrer un nombre entier positif.")

def demander_date(question, minimum=None):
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