from datetime import date


class Joueur:
    def __init__(self, nom, prenom, identifiant_national_d_echecs,
                 date_de_naissance):
        # Attributs privés (convention : un underscore)
        self._nom = nom
        self._prenom = prenom
        self._identifiant_national_d_echecs = identifiant_national_d_echecs
        self._date_de_naissance = date_de_naissance  # objet datetime.date

    def creer_joueur(self):
        print(f"Joueur créé : {self._nom} {self._prenom} "
              f"({self._identifiant_national_d_echecs})")

    def ajouter_joueur_a_tournoi(self, tournoi):
        tournoi.ajouter_joueur(self)
        print(f"Joueur {self._nom} {self._prenom} ajouté au tournoi "
              f"{tournoi.nom}.")


    def to_dict(self):
        return {
            "nom": self._nom,
            "prenom": self._prenom,
            "identifiant_national_d_echecs": self._identifiant_national_d_echecs,
            "date_de_naissance": self._date_de_naissance.isoformat(),
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["nom"],
            data["prenom"],
            data["identifiant_national_d_echecs"],
            date.fromisoformat(data["date_de_naissance"]),
        )

    @property #equivalent a un getter (def get_nom(self): return self._nom)
    def nom(self):
        return self._nom
    
    @property
    def prenom(self):
        return self._prenom
    
    @property
    def identifiant(self):
        return self._identifiant_national_d_echecs

