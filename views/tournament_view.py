from utils.saisie import ask_integer, ask_date
from utils.constantes import (
    PROMPT_CONTINUE
)


class TournamentView:

    def ask_tournament_details(self):
        nom_tournoi = input("Nom du tournoi : ")
        lieu = input("Lieu : ")
        date_de_debut = ask_date("Date de début (AAAA-MM-JJ) : ")
        date_de_fin = ask_date("Date de fin (AAAA-MM-JJ) : ",
                               minimum=date_de_debut)
        nombre_de_tours = ask_integer(
            "Nombre de tours (4 par défaut) : ", 4)
        description = input("Description : ")
        return (nom_tournoi, lieu, date_de_debut, date_de_fin,
                nombre_de_tours, description)

    def display_tournament_list(self, tournaments):
        if not tournaments:
            print("Aucun tournoi enregistré.")
            return
        print("\n--- Tournois ---")
        for tournoi in tournaments:
            print(f"{tournoi.nom_tournoi} - {tournoi.lieu} "
                  f"({tournoi.date_de_debut} au {tournoi.date_de_fin})")

    def choose_tournament(self, tournaments):
        print("\nTournois disponibles :")
        for numero, tournoi in enumerate(tournaments, start=1):
            print(f"{numero}. {tournoi.nom_tournoi} - {tournoi.lieu} "
                  f"({tournoi.date_de_debut} au {tournoi.date_de_fin})")
        while True:
            numero = ask_integer("Numéro du tournoi : ", defaut=0)
            if 1 <= numero <= len(tournaments):
                return tournaments[numero - 1]
            print("Ce numéro n'existe pas.")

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
                input(PROMPT_CONTINUE)
                return None
        except ValueError:
            print("Choix invalide.")
            input(PROMPT_CONTINUE)
            return None

    def display_round(self, tour):
        print(f"\n{tour.nom_de_tour}")
        for match in tour.matchs:
            print(f"  {match.player1.nom} vs {match.player2.nom}")
        input(PROMPT_CONTINUE)

    def ask_match_result(self, match):
        print(f"\n{match.player1.nom} vs {match.player2.nom}")
        print("1. Victoire de", match.player1.nom)
        print("2. Victoire de", match.player2.nom)
        print("3. Match nul")
        while True:
            choix = input("Résultat : ").strip()
            if choix == "1":
                return 1.0, 0.0
            if choix == "2":
                return 0.0, 1.0
            if choix == "3":
                return 0.5, 0.5
            print("Choix invalide.")

    def display_round_scores(self, tour):
        """Score de chaque match, à afficher après la saisie des résultats."""
        print(f"\nRésultats de {tour.nom_de_tour}")
        for match in tour.matchs:
            print(f"  {match.player1.nom} ({match.score1}) vs "
                  f"{match.player2.nom} ({match.score2})")

    def display_ranking(self, ranking, title="Classement"):
        print(f"\n--- {title} ---")
        for position, (player, score) in enumerate(ranking, start=1):
            print(f"{position}. {player.nom} {player.prenom} : {score} pt(s)")
