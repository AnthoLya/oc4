class MenuView:
    def __init__(self):
        pass
    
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
        print("3. Generer le tour suivant")
        print("4. Saisir les résultats du tour")
        print("5. Retour")

    def display_player_menu(self):
        print("\n--- Menu des joueurs ---")
        print("1. Créer un joueur")
        print("2. Ajouter joueur à un tournoi")
        print("3. Retour")

    def display_report_menu(self):
        print("\n--- Menu des rapports ---")
        print("1. Liste des joueurs")
        print("2. Liste des tournois")
        print("3. Détail d'un tournoi")
        print("4. Retour")

    def ask_user_choice(self):
        return input("Votre choix : ")

    def display_message(self, message):
        print(message)
