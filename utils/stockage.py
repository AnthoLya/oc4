import json
import os

DOSSIER_DATA = "data"
FICHIER_JOUEURS = os.path.join(DOSSIER_DATA, "joueurs.json")
DOSSIER_TOURNOIS = os.path.join(DOSSIER_DATA, "tournois")


def _ecrire_json(chemin, donnees):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(donnees, fichier, indent=4, ensure_ascii=False)


def _lire_json(chemin):
    with open(chemin, "r", encoding="utf-8") as fichier:
        return json.load(fichier)


def sauvegarder_joueurs(joueurs_dicts):
    _ecrire_json(FICHIER_JOUEURS, joueurs_dicts)


def charger_joueurs():
    if not os.path.exists(FICHIER_JOUEURS):
        return []
    return _lire_json(FICHIER_JOUEURS)


def _nom_fichier(nom):
    return "".join(c if c.isalnum() else "_" for c in nom.lower())


def sauvegarder_tournoi(tournoi_dict):
    nom = _nom_fichier(tournoi_dict["nom"])
    chemin = os.path.join(DOSSIER_TOURNOIS, f"{nom}.json")
    _ecrire_json(chemin, tournoi_dict)


def list_tournaments():
    if not os.path.isdir(DOSSIER_TOURNOIS):
        return []
    return sorted(f[:-5] for f in os.listdir(DOSSIER_TOURNOIS)
                  if f.endswith(".json"))


def load_tournament(nom_fichier):
    chemin = os.path.join(DOSSIER_TOURNOIS, f"{nom_fichier}.json")
    return _lire_json(chemin)