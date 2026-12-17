from utils.constantes import (
    AVAILABLE_TOURNAMENTS, DATETIME_FORMAT, INVALID_NUMBER,
    MATCH_LINE, NO_PLAYER_SAVED, NO_ROUND_GENERATED, NO_SCORE,
    NO_TOURNAMENT_SAVED, PLAYER_LINE, PROMPT_TOURNAMENT_NUMBER,
    REPORT_PLAYERS_TITLE, REPORT_TOURNAMENTS_TITLE, ROUND_IN_PROGRESS,
    ROUND_LINE, ROUNDS_TITLE, STATUS_FINISHED, STATUS_IN_PROGRESS,
    TOURNAMENT_CHOICE_LINE, TOURNAMENT_INFO_DATES,
    TOURNAMENT_INFO_DESCRIPTION, TOURNAMENT_INFO_PLACE,
    TOURNAMENT_INFO_TITLE, TOURNAMENT_LINE, PROMPT_CONTINUE, BACK_OPTION
)
from utils.saisie import ask_integer


class ReportView:
    def display_player_list(self, players):
        if not players:
            print(NO_PLAYER_SAVED)
            input(PROMPT_CONTINUE)
            return
        print(f"\n{REPORT_PLAYERS_TITLE}")
        for player in players:
            print(PLAYER_LINE.format(
                nom=player.nom,
                prenom=player.prenom,
                identifiant=player.identifiant,
            ))
        input(PROMPT_CONTINUE)

    def display_tournament_list(self, tournaments):
        if not tournaments:
            print(NO_TOURNAMENT_SAVED)
            input(PROMPT_CONTINUE)
            return
        print(f"\n{REPORT_TOURNAMENTS_TITLE}")
        for tournoi in tournaments:
            if tournoi.est_termine:
                statut = STATUS_FINISHED
            else:
                statut = STATUS_IN_PROGRESS
            print(TOURNAMENT_LINE.format(
                nom=tournoi.nom_tournoi,
                lieu=tournoi.lieu,
                debut=tournoi.date_de_debut,
                fin=tournoi.date_de_fin,
                statut=statut,
            ))
        input(PROMPT_CONTINUE)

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

    def display_tournament_info(self, tournament):
        print("\n" + TOURNAMENT_INFO_TITLE.format(
            nom=tournament.nom_tournoi))
        print(TOURNAMENT_INFO_PLACE.format(lieu=tournament.lieu))
        print(TOURNAMENT_INFO_DATES.format(
            debut=tournament.date_de_debut,
            fin=tournament.date_de_fin,
        ))
        print(TOURNAMENT_INFO_DESCRIPTION.format(
            description=tournament.description))
        input(PROMPT_CONTINUE)

    def display_rounds(self, tournament):
        print("\n" + ROUNDS_TITLE.format(nom=tournament.nom_tournoi))
        if not tournament.tours:
            print(NO_ROUND_GENERATED)
            input(PROMPT_CONTINUE)
            return
        for tour in tournament.tours:
            debut = tour.date_et_heure_debut.strftime(DATETIME_FORMAT)
            if tour.date_et_heure_fin:
                fin = tour.date_et_heure_fin.strftime(DATETIME_FORMAT)
            else:
                fin = ROUND_IN_PROGRESS
            print("\n" + ROUND_LINE.format(
                tour=tour.nom_de_tour, debut=debut, fin=fin))
            for match in tour.matchs:
                score1 = NO_SCORE if match.score1 is None else match.score1
                score2 = NO_SCORE if match.score2 is None else match.score2
                print(MATCH_LINE.format(
                    joueur1=match.player1.nom, score1=score1,
                    joueur2=match.player2.nom, score2=score2,
                ))
        input(PROMPT_CONTINUE)
