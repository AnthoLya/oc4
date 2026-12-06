class TournoiView:
    def demander_infos_joueur(self):
        nom = input("Nom : ")
        prenom = input("Prénom : ")
        identifiant = input("Identifiant national d'échecs : ")
        return nom, prenom, identifiant

    def afficher_scores(self, scores):
        for identifiant, score in scores.items():
            print(f"{identifiant} : {score}")