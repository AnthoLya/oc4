from utils.saisie import ask_integer, ask_date

class ReportView:
    def display_player_list(self, players):
        if not players:
            print("Aucun joueur enregistré.")
            return
        print("\n--- Joueurs (ordre alphabétique) ---")
        for player in players:
            print(f"{player.nom} {player.prenom} "
                  f"({player.identifiant})")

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

    def display_round_scores(self, tour):
        """Score de chaque match, à afficher après la saisie des résultats."""
        print(f"\nRésultats de {tour.nom_de_tour}")
        for match in tour.matchs:
            print(f"  {match.player1.nom} ({match.score1}) vs "
                f"{match.player2.nom} ({match.score2})")
    
    def display_tournament_details(self, tournament):
        print(f"\n=== {tournament.nom_tournoi} ===")
        print(f"Lieu : {tournament.lieu}")
        print(f"Du {tournament.date_de_debut} au {tournament.date_de_fin}")
        print(f"Description : {tournament.description}")
        print("\nJoueurs :")
        players = sorted(tournament.players,
                         key=lambda p: (p.nom, p.prenom))
        for player in players:
            print(f"  - {player.nom} {player.prenom}")
        for tour in tournament.tours:
            debut = tour.date_et_heure_debut.strftime("%d/%m/%Y %H:%M")
            fin = (tour.date_et_heure_fin.strftime("%d/%m/%Y %H:%M")
                if tour.date_et_heure_fin else "en cours")
            print(f"\n{tour.nom_de_tour} (début : {debut} / fin : {fin})")
            for match in tour.matchs:
                score1 = match.score1 if match.score1 is not None else "-"
                score2 = match.score2 if match.score2 is not None else "-"
                print(f"  {match.player1.nom} ({score1}) vs "
                    f"{match.player2.nom} ({score2})")
        print("\nClassement :")
        for position, (player, score) in enumerate(tournament.get_ranking(), start=1):
            print(f"  {position}. {player.nom} {player.prenom} : {score} pt(s)")