# Messages generaux
INVALID_CHOICE = "Choix invalide."
PROMPT_MESSAGE = "Appuyez sur Entrée pour continuer..."
PROMPT_CONTINUE = "Appuyez sur Entrée pour continuer..."
PROGRAM_INTERRUPTED = "Programme interrompu."

# Messages tournois
NO_TOURNAMENT_SAVED = "Aucun tournoi enregistré."
TOURNAMENT_CREATED = "Tournoi '{name}' créé avec succès."
TOURNAMENT_LOADED = "Tournoi '{name}' chargé avec succès."
REGISTRATION_CLOSED = "Le tournoi a déjà commencé : inscriptions fermées."
PLAYER_ALREADY_REGISTERED = "Ce joueur participe déjà au tournoi."
PLAYER_ADDED = "Joueur {name} ajouté au tournoi."
NO_ROUND_IN_PROGRESS = "Aucun tour en cours : générez d'abord un tour."
ROUND_FINISHED = "{round_name} terminé."
RANKING_FINAL = "Classement final"
RANKING_PROVISIONAL = "Classement provisoire"
ACTIVE_TOURNAMENT_LABEL = "Tournoi actif : {name}"
NO_ACTIVE_TOURNAMENT = "Aucun tournoi actif"
NO_ACTIVE_TOURNAMENT_ERROR = "Veuillez d'abord créer ou charger un tournoi."
ERROR_TOURNAMENT_FINISHED = "Le tournoi est terminé."
ERROR_EVEN_PLAYERS = "Il faut un nombre pair de joueurs (minimum 2)."
ERROR_ROUND_IN_PROGRESS = (
    "Saisissez d'abord les résultats du tour en cours."
)
ROUND_NAME = "Round {number}"

# Messages joueurs
PLAYER_CREATED = "Joueur {nom} {prenom} créé."
DUPLICATE_ID_ERROR = (
    "Cet identifiant existe déjà, veuillez en saisir un autre."
)

# Titres
MAIN_MENU_TITLE = "=== Gestionnaire de tournois d'échecs ==="
TOURNAMENT_MENU_TITLE = "--- Menu des tournois ---"
PLAYER_MENU_TITLE = "--- Menu des joueurs ---"
REPORT_MENU_TITLE = "--- Menu des rapports ---"

# Options
MAIN_MENU_OPTIONS = [
    "Menu des tournois",
    "Menu des joueurs",
    "Menu des rapports",
    "Quitter",
]

MAIN_QUIT_CHOICE = str(len(MAIN_MENU_OPTIONS))

TOURNAMENT_MENU_OPTIONS = [
    "Créer un tournoi",
    "Charger un tournoi",
    "Ajouter un joueur au tournoi",
    "Générer le tour suivant",
    "Saisir les résultats du tour",
    "Retour",
]

PLAYER_MENU_OPTIONS = [
    "Créer un joueur",
    "Retour",
]

# Saisie joueur
PROMPT_LAST_NAME = "Nom : "
PROMPT_FIRST_NAME = "Prénom : "
PROMPT_NATIONAL_ID = "Identifiant national d'échecs (type AB12345) : "
PROMPT_BIRTH_DATE = "Date de naissance (AAAA-MM-JJ) : "
PROMPT_ID = "Identifiant : "

REPORT_MENU_OPTIONS = [
    "Liste des joueurs",
    "Liste des tournois",
    "Informations sur un tournoi",
    "Liste des joueurs d'un tournoi",
    "Liste des tours d'un tournoi",
    "Retour",
]

# Rapports : listes
NO_PLAYER_SAVED = "Aucun joueur enregistré."
REPORT_PLAYERS_TITLE = "--- Joueurs (ordre alphabétique) ---"
PLAYER_LINE = "{nom} {prenom} ({identifiant})"

REPORT_TOURNAMENTS_TITLE = "--- Tournois ---"
STATUS_FINISHED = "terminé"
STATUS_IN_PROGRESS = "en cours"
TOURNAMENT_LINE = (
    "{nom} - {lieu} ({debut} au {fin}) - {statut}"
)

# Rapports : choix d'un tournoi
AVAILABLE_TOURNAMENTS = "Tournois disponibles :"
TOURNAMENT_CHOICE_LINE = (
    "{numero}. {nom} - {lieu} ({debut} au {fin})"
)
PROMPT_TOURNAMENT_NUMBER = "Numéro du tournoi : "
INVALID_NUMBER = "Ce numéro n'existe pas."
BACK_OPTION = "Retour"

# Rapports : détails d'un tournoi
TOURNAMENT_INFO_TITLE = "=== {nom} ==="
TOURNAMENT_INFO_PLACE = "Lieu : {lieu}"
TOURNAMENT_INFO_DATES = "Du {debut} au {fin}"
TOURNAMENT_INFO_DESCRIPTION = "Description : {description}"

# Rapports : tours
ROUNDS_TITLE = "=== Tours de {nom} ==="
NO_ROUND_GENERATED = "Aucun tour généré."
ROUND_LINE = "{tour} (début : {debut} / fin : {fin})"
MATCH_LINE = "  {joueur1} ({score1}) vs {joueur2} ({score2})"
ROUND_IN_PROGRESS = "en cours"
NO_SCORE = "-"
DATETIME_FORMAT = "%d/%m/%Y %H:%M"

# Choix de sortie (dernière option de chaque menu)
PLAYER_QUIT_CHOICE = str(len(PLAYER_MENU_OPTIONS))
REPORT_QUIT_CHOICE = str(len(REPORT_MENU_OPTIONS))
MAIN_QUIT_CHOICE = str(len(MAIN_MENU_OPTIONS))
TOURNAMENT_QUIT_CHOICE = str(len(TOURNAMENT_MENU_OPTIONS))

# Saisie
CHOICE_PROMPT = "Votre choix : "

# Erreurs de saisie
ERROR_POSITIVE_INTEGER = "Veuillez entrer un nombre entier positif."
ERROR_INVALID_DATE = "Date invalide. Format attendu : AAAA-MM-JJ."
ERROR_DATE_TOO_EARLY = "La date ne peut pas être avant le {minimum}."
ERROR_DATE_TOO_LATE = "La date ne peut pas être apres le {maximum}."
ERROR_INVALID_ID = (
    "Identifiant invalide. Il doit comporter 2 lettres "
    "suivies de 5 chiffres (ex : AB12345)."
)
ERROR_EMPTY_FIELD = "Ce champ ne peut pas être vide."
DUPLICATE_TOURNAMENT_ERROR = (
    "Un tournoi avec ce nom et cette date de début existe déjà."
)
# Format de l'identifiant national d'échecs
ID_PATTERN = r"[A-Za-z]{2}\d{5}"

# Vue tournoi
DEFAULT_ROUNDS = 4
PROMPT_TOURNAMENT_NAME = "Nom du tournoi : "
PROMPT_LOCATION = "Lieu : "
PROMPT_START_DATE = "Date de début (AAAA-MM-JJ) : "
PROMPT_END_DATE = "Date de fin (AAAA-MM-JJ) : "
PROMPT_ROUNDS = "Nombre de tours ({default} par défaut) : "
PROMPT_DESCRIPTION = "Description : "
PROMPT_RESULT = "Résultat : "
CHOOSE_PLAYER_TITLE = "--- Choisir un joueur ---"
ROUND_RESULTS_TITLE = "Résultats de {name}"
RANKING_TITLE = "Classement"
TOURNAMENT_SUMMARY = "{nom} - {lieu} ({debut} au {fin})"
RESULT_WIN = "{number}. Victoire de {name}"
RESULT_DRAW = "3. Match nul"
