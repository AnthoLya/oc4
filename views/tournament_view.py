from utils.saisie import ask_integer, ask_date, ask_texte
from utils.constantes import (
    AVAILABLE_TOURNAMENTS,
    CHOICE_PROMPT,
    CHOOSE_PLAYER_TITLE,
    DEFAULT_ROUNDS,
    INVALID_CHOICE,
    INVALID_NUMBER,
    MATCH_LINE,
    NO_PLAYER_SAVED,
    NO_TOURNAMENT_SAVED,
    PROMPT_CONTINUE,
    PROMPT_DESCRIPTION,
    PROMPT_END_DATE,
    PROMPT_LOCATION,
    PROMPT_RESULT,
    PROMPT_ROUNDS,
    PROMPT_START_DATE,
    PROMPT_TOURNAMENT_NAME,
    PROMPT_TOURNAMENT_NUMBER,
    RANKING_TITLE,
    REPORT_TOURNAMENTS_TITLE,
    RESULT_DRAW,
    RESULT_WIN,
    ROUND_RESULTS_TITLE,
    TOURNAMENT_CHOICE_LINE,
    TOURNAMENT_SUMMARY,
    BACK_OPTION,
    DUPLICATE_TOURNAMENT_ERROR
)


class TournamentView:

    def ask_tournament_details(self, tournoi_existe):
        nom_tournoi = ask_texte(PROMPT_TOURNAMENT_NAME)
        lieu = ask_texte(PROMPT_LOCATION)
        date_de_debut = ask_date(PROMPT_START_DATE)
        while tournoi_existe(nom_tournoi, date_de_debut):
            print(DUPLICATE_TOURNAMENT_ERROR)
            nom_tournoi = ask_texte(PROMPT_TOURNAMENT_NAME)
            date_de_debut = ask_date(PROMPT_START_DATE)
        date_de_fin = ask_date(PROMPT_END_DATE, minimum=date_de_debut)
        nombre_de_tours = ask_integer(
            PROMPT_ROUNDS.format(default=DEFAULT_ROUNDS), DEFAULT_ROUNDS)
        description = ask_texte(PROMPT_DESCRIPTION)
        return (nom_tournoi, lieu, date_de_debut, date_de_fin,
                nombre_de_tours, description)

    def display_tournament_list(self, tournaments):
        if not tournaments:
            print(NO_TOURNAMENT_SAVED)
            return
        print(f"\n{REPORT_TOURNAMENTS_TITLE}")
        for tournoi in tournaments:
            print(TOURNAMENT_SUMMARY.format(
                nom=tournoi.nom_tournoi,
                lieu=tournoi.lieu,
                debut=tournoi.date_de_debut,
                fin=tournoi.date_de_fin,
            ))

    def choose_tournament(self, tournaments):
        print(f"\n{AVAILABLE_TOURNAMENTS}")
        for numero, tournoi in enumerate(tournaments, start=1):
            print(TOURNAMENT_CHOICE_LINE.format(
                numero=numero,
                nom=tournoi.nom_tournoi,
                lieu=tournoi.lieu,
                debut=tournoi.date_de_debut,
                fin=tournoi.date_de_fin,
            ))
        retun_choice = len(tournaments) + 1
        print(f"{retun_choice}. {BACK_OPTION}")
        while True:
            numero = ask_integer(PROMPT_TOURNAMENT_NUMBER, defaut=0)
            if numero == retun_choice:
                return None
            if 1 <= numero <= len(tournaments):
                return tournaments[numero - 1]
            print(INVALID_NUMBER)

    def choose_player(self, players):
        if not players:
            print(NO_PLAYER_SAVED)
            input(PROMPT_CONTINUE)
            return None
        print(f"\n{CHOOSE_PLAYER_TITLE}")
        for index, player in enumerate(players, start=1):
            print(f"{index}. {player.nom} {player.prenom}")
        choice = input(CHOICE_PROMPT)
        try:
            choice_index = int(choice) - 1
            if 0 <= choice_index < len(players):
                return players[choice_index]
        except ValueError:
            pass
        print(INVALID_CHOICE)
        input(PROMPT_CONTINUE)
        return None

    def display_round(self, tour):
        print(f"\n{tour.nom_de_tour}")
        for match in tour.matchs:
            print(f"  {match.player1.nom} vs {match.player2.nom}")
        input(PROMPT_CONTINUE)

    def ask_match_result(self, match):
        print(f"\n{match.player1.nom} vs {match.player2.nom}")
        print(RESULT_WIN.format(number=1, name=match.player1.nom))
        print(RESULT_WIN.format(number=2, name=match.player2.nom))
        print(RESULT_DRAW)
        while True:
            choix = input(PROMPT_RESULT).strip()
            if choix == "1":
                return 1.0, 0.0
            if choix == "2":
                return 0.0, 1.0
            if choix == "3":
                return 0.5, 0.5
            print(INVALID_CHOICE)

    def display_round_scores(self, tour):
        """Score de chaque match, à afficher après la saisie des résultats."""
        print(f"\n{ROUND_RESULTS_TITLE.format(name=tour.nom_de_tour)}")
        for match in tour.matchs:
            print(MATCH_LINE.format(
                joueur1=match.player1.nom,
                score1=match.score1,
                joueur2=match.player2.nom,
                score2=match.score2,
            ))

    def display_ranking(self, ranking, title=RANKING_TITLE):
        print(f"\n--- {title} ---")
        for position, (player, score) in enumerate(ranking, start=1):
            print(f"{position}. {player.nom} {player.prenom} : {score} pt(s)")
