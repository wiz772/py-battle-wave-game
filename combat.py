import random

from models import (
    copy_entity,
    copy_team,
    est_entite_en_vie,
    est_equipe_en_vie,
    infliger_degats,
    recuperer_membres_en_vie,
)
from ui import (
    afficher_evenements,
    create_perso_message,
    error_message_choice,
    get_valid_choice,
)


# selectionner_monstre_aleatoire(monstres):
#     importer random
#     renvoyer un monstre choisi aleatoirement
def selectionner_monstre_aleatoire(monstres):
    return random.choice(monstres)


# selectionner_vague_aleatoire(monstres):
#     importer random
#     renvoyer un sample aleatoire parmi les monstres
def selectionner_vague_aleatoire(monstres):
    return copy_team(random.sample(monstres, min(3, len(monstres))))


def choose_target_in_team(equipe):
    return random.choice(equipe)


# equipe_attaque_monstre(membres_en_vie, monstre):
#     Pour chaque membre de l'equipe en vie
#         attaquer le monstre
def equipe_attaque_monstre(membres_en_vie, monstre):
    evenements = []
    for membre in membres_en_vie:
        if est_entite_en_vie(monstre):
            evenements.append({
                "message": infliger_degats(membre, monstre),
                "team": copy_team(membres_en_vie),
                "monster": copy_entity(monstre),
            })
    return evenements


# monstre_attaque_equipe(monstre, equipe):
#     selectionner une cible parmi les membres en vie
#     attaquer la cible
def monstre_attaque_equipe(monstre, equipe):
    evenements = []
    if not est_entite_en_vie(monstre):
        return evenements

    membres_en_vie = recuperer_membres_en_vie(equipe)
    target = choose_target_in_team(membres_en_vie)
    evenements.append({
        "message": infliger_degats(monstre, target),
        "monster": copy_entity(monstre),
        "team": copy_team(equipe),
    })
    return evenements


# personnage_attaque_monstre(personnage, monstre):
#     Si le personnage n'est pas en vie ou le monstre n'est pas en vie:
#         return []
#
#     evenements = []
#     evenements.append({
#         "message": infliger_degat(personnage, monstre)
#         "monster": copy_entity(monstre)
#         "team": [copy_entity(personnage)]
#     })
#     return evenements
def personnage_attaque_monstre(personnage, monstre):
    if not est_entite_en_vie(personnage) or not est_entite_en_vie(monstre):
        return []

    return [{
        "message": infliger_degats(personnage, monstre),
        "monster": copy_entity(monstre),
        "team": [copy_entity(personnage)],
    }]


def action_attaquer(personnage_choisi, monstres):
    monstre = selectionner_monstre_aleatoire(monstres)
    return personnage_attaque_monstre(personnage_choisi, monstre)


# effectuer_action(choix, personnage_choisi, monstres):
#     evenements = []
#     Si choix est 1
#         monstre = choisir_monstre(monstres)
#         evenements += attaquer(personnage_choisi, monstre)
#     return evenements
def effectuer_action(choix, personnage_choisi, monstres):
    if choix == 1:
        return action_attaquer(personnage_choisi, monstres)
    return []

# consumer_objet():
#    stats à effecter = item["stats"]
#    joueur.stats += item["stats_add"]

# choisir_objet(inventaire):
#   afficher les objets dans l'inventaire
#   choix = recuperer un choix valide parmi les objets
#   return inventaire[choix - 1]

# afficher_inventaire():
#   ui. créer panel
#   pour chaque item dans Inventaire de Joueur
#     ajouter item et quantité au panel

# ouvrir_inventaire():
#    afficher l'inventaire du joueur
#    afficher les options: Consommer un objet, Retour

# choisir_action(personnage_choisi, monstres):
#     actions = ["Attaquer", "Inventaire", "Sauvegarder la partie & Retour au menu"]
#     Afficher les actions
#     Recuperer un choix valide parmi les actions disponibles
#     Si choix est 1
#         choisir personnage
#         return effectuer l'action(perso choisi)
#     Si choix est 2
#         return ouvrir_inventaire    
#     Si choix est 3
#         return sauvegarder_partie_et_retour_menu
#     Return []
def choisir_action(equipe, monstres):
    actions = ["Attaquer", "Inventaire", "Sauvegarder la partie & Retour au menu"]

    for i, action in enumerate(actions):
        print(f"{i + 1}. {action}")

    choix = get_valid_choice("Choisissez une action :", actions, error_message_choice)
    # 1 = attaquer, 2 = inventaire, 3 = sauvegarder la partie & retour au menu
    if choix == 1:
        personnage = choisir_personnage_action(recuperer_membres_en_vie(equipe))
        return action_attaquer(personnage, monstres)
    # elif choix == 2:
        # ouvrir_inventaire()

    return []


# choisir_personnage_action(personnages):
#     Afficher les personnages
#     choix = Recuperer un choix valide parmi les personnages
#     Return choix
def choisir_personnage_action(personnages):
    for i, personnage in enumerate(personnages):
        print(f"{i + 1}. {create_perso_message(personnage)}")
    choix = get_valid_choice(
        "Choisissez un personnage pour effectuer une action: ",
        [create_perso_message(p) for p in personnages],
        error_message_choice,
    )
    return personnages[choix - 1]


# lancer_vague(joueur, equipe, vague):
#     Tant que la vague et l'equipe sont en vie
#         Recuperer les membres de l'equipe en vie
#         Choisir un personnage pour effectuer une action
#         Effectuer l'action
#         Choisir un monstre aleatoire
#         Faire attaquer le monstre l'equipe
#         Afficher les evenements
#     Retourner si l'equipe est en vie
def lancer_vague(joueur, equipe, vague):
    evenements = []

    while est_equipe_en_vie(vague) and est_equipe_en_vie(equipe):
        evenements += choisir_action(equipe, vague)

        if est_equipe_en_vie(vague):
            monstres_en_vie = recuperer_membres_en_vie(vague)
            monstre = selectionner_monstre_aleatoire(monstres_en_vie)
            evenements += monstre_attaque_equipe(monstre, equipe)

        afficher_evenements(joueur, evenements)
        evenements.clear()

    return est_equipe_en_vie(equipe)


# Refactoring:
# au lieu de monstre = selectionner_monstre
# mettre vague = selectionner_vague_aleatoire(monstres)
# victoire = lancer_vague(joueur, equipe, vague)
def lancer_combat_a_mort(db, joueur, equipe):
    from database import recuperer_monstres_db

    monstres = recuperer_monstres_db(db)
    joueur.actual_wave = 1
    while est_equipe_en_vie(equipe):
        vague = selectionner_vague_aleatoire(monstres)
        victoire = lancer_vague(joueur, equipe, vague)
        if victoire:
            joueur.actual_wave += 1
    return joueur.actual_wave
