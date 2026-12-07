import json
import os

FICHIER_JOUEURS = "data/joueurs.json"
FICHIER_TOURNOIS = "data/tournois.json"


def _lire(chemin):
    if not os.path.exists(chemin):
        return []
    with open(chemin, "r", encoding="utf-8") as f:
        return json.load(f)


def _ecrire(chemin, donnees):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=4)


def load_players():
    return _lire(FICHIER_JOUEURS)


def save_players(donnees):
    _ecrire(FICHIER_JOUEURS, donnees)


def load_tournaments():
    return _lire(FICHIER_TOURNOIS)


def save_tournaments(donnees):
    _ecrire(FICHIER_TOURNOIS, donnees)