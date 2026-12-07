# Centre d'échecs : gestionnaire de tournois

Application console, autonome et hors ligne, pour gérer des joueurs et des tournois d'échecs.
Les données sont enregistrées dans des fichiers JSON et restaurées à chaque lancement.

Le programme est écrit en Python et suit le modèle de conception **MVC** (modèles, vues, contrôleurs).

## Fonctionnalités

- Création et enregistrement de joueurs (nom, prénom, date de naissance, identifiant national d'échecs).
- Création de tournois (nom, lieu, dates, nombre de tours, description).
- Inscription de joueurs à un tournoi.
- Génération automatique des paires de joueurs, tour après tour.
- Saisie des résultats de chaque match et calcul des scores.
- Classement provisoire après chaque tour, classement final à la fin du tournoi.
- Rapports : joueurs, tournois, détail d'un tournoi (joueurs, tours, matchs, classement).
- Sauvegarde automatique après chaque modification.

## Prérequis

- Python 3.10 ou supérieur
- pip

Le programme fonctionne sous Windows, macOS et Linux.

## Installation

1. Récupérer le projet :

```
git clone <url-du-depot>
cd oc4
```

2. Créer et activer un environnement virtuel :

```
python -m venv env
```

Windows (PowerShell) :

```
env\Scripts\activate
```

macOS / Linux :

```
source env/bin/activate
```

3. Installer les dépendances :

```
pip install -r requirements.txt
```

Les dépendances ne servent qu'au contrôle de la qualité du code (flake8). Le programme lui-même
n'utilise que la bibliothèque standard de Python.

## Lancement

```
python main.py
```

## Utilisation

Depuis le menu principal, on accède à trois sections : joueurs, tournois et rapports.

### Joueurs

1. Créer un joueur : nom, prénom, date de naissance et identifiant national d'échecs
   (deux lettres suivies de cinq chiffres, par exemple `AB12345`).
2. Ajouter un joueur au tournoi actif.

### Tournois

1. Créer un tournoi.
2. Charger un tournoi existant (il devient le tournoi actif).
3. Générer le tour suivant.
4. Saisir les résultats du tour en cours.
5. Retour.

Déroulement conseillé :

1. Créer (ou charger) un tournoi.
2. Ajouter un nombre **pair** de joueurs (minimum 2).
3. Générer le tour 1, jouer les matchs, puis saisir les résultats.
4. Répéter jusqu'au dernier tour. Le classement final s'affiche à la fin du dernier tour.

### Rapports

1. Liste de tous les joueurs (ordre alphabétique).
2. Liste de tous les tournois.
3. Détail d'un tournoi : nom, lieu, dates, description, joueurs (ordre alphabétique),
   tours avec dates et heures de début et de fin, matchs et scores, classement.
4. Retour.

## Règles du tournoi

- Un match oppose deux joueurs. Victoire : 1 point. Défaite : 0 point. Match nul : 0,5 point chacun.
- **Premier tour** : les joueurs sont mélangés au hasard.
- **Tours suivants** : les joueurs sont triés selon leur total de points dans le tournoi
  (égalités départagées au hasard), puis associés dans l'ordre (1er avec 2e, 3e avec 4e, etc.).
- Le programme évite de refaire jouer deux joueurs l'un contre l'autre. Avec peu de joueurs,
  un match répété peut devenir inévitable (il faut `nombre de joueurs - 1 >= nombre de tours`
  pour l'éviter totalement).
- Un nouveau tour ne peut être généré que lorsque le précédent est terminé.
- Les points sont calculés à partir des matchs du tournoi : ils ne se cumulent pas d'un tournoi à l'autre.

## Données

Les données sont stockées en JSON dans le dossier `data/` :

| Fichier | Contenu |
|---|---|
| `data/joueurs.json` | Tous les joueurs enregistrés |
| `data/tournaments/` | Un fichier JSON par tournoi (`nom_date-de-debut.json`) |

Les fichiers sont mis à jour à chaque modification. Au lancement, le programme relit ces fichiers
et restaure son état. Le dossier `data/` est créé automatiquement s'il n'existe pas.

## Structure du projet

```
oc4/
├── main.py                  # point d'entrée
├── controllers/             # logique de l'application
│   ├── application.py
│   ├── player_controller.py
│   ├── tournament_controller.py
│   └── report_controller.py
├── models/                  # données et logique métier
│   ├── player.py
│   ├── tournament.py
│   ├── tour.py
│   └── match.py
├── views/                   # affichage et saisie dans la console
│   ├── menu_view.py
│   ├── player_view.py
│   ├── tournament_view.py
│   └── report_view.py
├── utils/                   # saisie sécurisée et stockage JSON
│   ├── saisie.py
│   └── stockage.py
├── data/                    # fichiers JSON
├── flake8_rapport/          # rapport de conformité PEP 8
├── setup.cfg                # configuration flake8
└── requirements.txt
```

## Qualité du code (flake8)

Le code respecte PEP 8, avec une longueur de ligne maximale de 119 caractères
(configurée dans `setup.cfg`).

Vérifier le code :

```
flake8
```

Générer le rapport HTML :

```
flake8 --format=html --htmldir=flake8_rapport
```

Ouvrir ensuite `flake8_rapport/index.html` dans un navigateur.
