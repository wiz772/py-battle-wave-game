
from combat import (
    action_attaquer,
    choisir_action,
    choisir_personnage_action,
    choose_target_in_team,
    effectuer_action,
    equipe_attaque_monstre,
    lancer_combat_a_mort,
    lancer_vague,
    monstre_attaque_equipe,
    personnage_attaque_monstre,
    selectionner_monstre_aleatoire,
    selectionner_vague_aleatoire,
)
from database import (
    client,
    close_db,
    connect_db,
    enregistrer_score,
    get_score_db,
    recuperer_monstres_db,
    recuperer_persos_db,
)
from game import (
    creer_equipe,
    creer_joueur,
    creer_liste_persos_dispo,
    get_perso_choice,
    afficher_score,
    est_nom_unique,
    est_nom_valide,
    lancer_jeu,
    recuperer_nom_valide,
    replay,
)
from leaderboard import (
    TOP_SCORES_COUNT,
    afficher_leaderboard,
    afficher_leaderboard_joueur,
    afficher_scores,
    get_sorted_scores,
    get_top_scores,
)
from models import (
    Joueur,
    TEAM_SIZE,
    copy_entity,
    copy_team,
    est_entite_en_vie,
    est_equipe_complete,
    est_equipe_en_vie,
    infliger_degats,
    recuperer_membres_en_vie,
)
from ui import (
    clear_console,
    console,
    create_menu_message,
    create_perso_message,
    create_persos_message,
    creer_infos_panel,
    creer_monstre_panel,
    creer_team_panel,
    creer_text_equipe,
    creer_text_monstre,
    creer_titre_tour,
    afficher_equipe,
    afficher_evenements,
    error_message_choice,
    get_valid_choice,
)


MENU = [
    "Lancer Jeu",
    "Afficher LeaderBoard",
    "Quitter",
]


# Recuperer un choix valide dans le menu
def get_menu_choice():
    return get_valid_choice(
        create_menu_message(),
        MENU,
        error_message_choice,
    )


def is_valid(choice, options):
    if not choice.isdigit():
        return False
    choice = int(choice)
    return 1 <= choice <= len(options)


def lancer_processus(choice, db):
    if choice == 1:
        lancer_jeu(db)
    elif choice == 2:
        afficher_leaderboard(db)
    elif choice == 3:
        close_db()
        print("Fermeture du programme")
        raise SystemExit
    else:
        print("Choix invalide")


def main():
    db = connect_db()
    while True:
        choice = get_menu_choice()
        lancer_processus(choice, db)


if __name__ == "__main__":
    main()
