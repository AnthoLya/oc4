class MenuView:
    def __init__(self):
        pass
    
    def afficher_menu_principal(self):
        print("\n=== Gestionnaire de tournois d'échecs ===")
        print("1. Menu des tournois")
        print("2. Menu des joueurs")
        print("3. Menu des rapports")
        print("4. Quitter")

    def afficher_menu_tournois(self):
        print("\n--- Menu des tournois ---")
        print("1. Créer un tournoi")
        print("2. Charger un tournoi")
        print("3. Retour")

    def afficher_menu_joueurs(self):
        print("\n--- Menu des joueurs ---")
        print("1. Créer un joueur")
        print("2. Ajouter joueur à un tournoi")
        print("3. Retour")

    def afficher_menu_rapports(self):
        print("\n--- Menu des rapports ---")
        print("1. Liste des joueurs")
        print("2. Liste des tournois")
        print("3. Détail d'un tournoi")
        print("4. Retour")

    def demander_choix(self):
        return input("Votre choix : ")

    def afficher_message(self, message):
        print(message)
