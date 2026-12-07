import json
import os
import re

PLAYER_FILE = "data/joueurs.json"
TOURNAMENT_FOLDER = "data/tournaments"


def _read(chemin):
    if not os.path.exists(chemin):
        return []
    with open(chemin, "r", encoding="utf-8") as f:
        return json.load(f)


def _write(chemin, donnees):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=4)


def _tournament_path(data):
    """Nom de fichier : nom du tournoi + date de début, sans caractères interdits."""
    nom = re.sub(r"[^\w-]+", "_", data["nom_tournoi"].strip().lower())
    return os.path.join(TOURNAMENT_FOLDER, f"{nom}_{data['date_de_debut']}.json")


def load_players():
    return _read(PLAYER_FILE)


def save_players(donnees):
    _write(PLAYER_FILE, donnees)


def save_tournament(data):
    """Écrit un seul tournoi dans son propre fichier."""
    _write(_tournament_path(data), data)


def save_tournaments(liste_de_dicts):
    for data in liste_de_dicts:
        save_tournament(data)


def load_tournaments():
    """Lit tous les fichiers du dossier et renvoie une liste de dicts."""
    if not os.path.isdir(TOURNAMENT_FOLDER):
        return []
    tournaments = []
    for file in sorted(os.listdir(TOURNAMENT_FOLDER)):
        if file.endswith(".json"):
            path = os.path.join(TOURNAMENT_FOLDER, file)
            with open(path, "r", encoding="utf-8") as f:
                tournaments.append(json.load(f))
    return tournaments
