class MenuView:
    def display_main_menu(self):
        print("\n=== Gestionnaire de tournois d'échecs ===")
        print("1. Menu des tournois")
        print("2. Menu des joueurs")
        print("3. Menu des rapports")
        print("4. Quitter")

    def display_tournament_menu(self):
        print("\n--- Menu des tournois ---")
        print("1. Créer un tournoi")
        print("2. Charger un tournoi")
        print("3. Ajouter un joueur au tournoi")
        print("4. Generer le tour suivant")
        print("5. Saisir les résultats du tour")
        print("6. Retour")

    def display_player_menu(self):
        print("\n--- Menu des joueurs ---")
        print("1. Créer un joueur")
        print("2. Retour")

    def display_report_menu(self):
        print("\n--- Menu des rapports ---")
        print("1. Liste des joueurs")
        print("2. Liste des tournois")
        print("3. Informations sur un tournoi")
        print("4. Liste des joueurs d'un tournoi")
        print("5. Liste des tours d'un tournoi")
        print("6. Retour")

    def ask_user_choice(self):
        return input("Votre choix : ")

    def display_message(self, message):
        print(message)
