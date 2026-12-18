from time import sleep

from database import get_score_db


TOP_SCORES_COUNT = 3


# Recuperer les scores
# Trier les scores
# Recuperer les 3 plus grands scores
def get_sorted_scores(list_scores):
    return sorted(list_scores, key=lambda x: x["waves"], reverse=True)


def afficher_scores(scores):
    for score in scores:
        print(f"{score['player_name']} : {score['waves']}")
    sleep(0.5)


def get_top_scores(list_scores):
    return get_sorted_scores(list_scores)[:TOP_SCORES_COUNT]


def afficher_leaderboard(db):
    afficher_scores(get_top_scores(get_score_db(db)))


def afficher_leaderboard_joueur(db, player):
    scores_db = get_score_db(db)
    scores_db.append(player)
    afficher_scores(get_top_scores(scores_db))
