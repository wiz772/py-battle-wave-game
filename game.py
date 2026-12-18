from combat import lancer_combat_a_mort
from database import enregistrer_score, recuperer_persos_db
from leaderboard import afficher_leaderboard_joueur
from models import Joueur, TEAM_SIZE, est_equipe_complete
from ui import create_perso_message, error_message_choice, get_valid_choice


def afficher_score(joueur):
    print(f"Score de {joueur.name}: {joueur.waves}")


# Recuperer un nom unique valide
def est_nom_unique(nom, db):
    return db["scores"].find_one({"player_name": nom}) is None


# Verifier que le nom contient entre 3 et 20 caracteres
# Verifier que le nom n'est pas deja utilise
def est_nom_valide(nom, db):
    return 3 <= len(nom) <= 20 and est_nom_unique(nom, db)


# Demander un nom tant qu'il n'est pas valide
def recuperer_nom_valide(db):
    while True:
        nom = input("Entrez le nom du joueur: ").strip()
        if est_nom_valide(nom, db):
            return nom
        print("Nom invalide ou déjà utilisé, veuillez réessayer.")


def creer_joueur(db):
    return Joueur(recuperer_nom_valide(db))


# Creer une liste des personnages disponibles
#     retirer de la liste les personnages deja dans l'equipe
def creer_liste_persos_dispo(persos_db, equipe):
    persos_dispo = persos_db.copy()
    for perso in equipe:
        if perso in persos_dispo:
            persos_dispo.remove(perso)
    return persos_dispo


def get_perso_choice(persos):
    message = "Choisissez un perso parmi les suivants:"
    persos_choice = [create_perso_message(perso) for perso in persos]
    return get_valid_choice(message, persos_choice, error_message_choice)


# Creer une equipe
#     recuperer les personnages depuis la DB
#     Boucler tant que l'equipe n'est pas complete
#         creer la liste des personnages disponibles
#         recuperer un choix valide parmi les personnages disponibles
#         ajouter le personnage choisi a l'equipe
def creer_equipe(db):
    persos_db = recuperer_persos_db(db)
    equipe = []
    while not est_equipe_complete(equipe):
        persos_dispo = creer_liste_persos_dispo(persos_db, equipe)
        choix = get_perso_choice(persos_dispo)
        equipe.append(persos_dispo[choix - 1])
    return equipe


def replay():
    choice = get_valid_choice(
        "Voulez-vous rejouer ?\n1. Oui\n2. Non\nEntrez votre choix: ",
        ["1. Oui", "2. Non"],
        error_message_choice,
    )
    return choice == 1


def lancer_jeu(db):
    joueur = creer_joueur(db)

    while True:
        equipe = creer_equipe(db)
        waves = lancer_combat_a_mort(db, joueur, equipe)
        joueur.waves = waves
        afficher_score(joueur)
        afficher_leaderboard_joueur(db, joueur.to_db_score())
        if not replay():
            break

    enregistrer_score(db, joueur.to_db_score())

