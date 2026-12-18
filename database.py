import os

import pymongo


client = pymongo.MongoClient(os.getenv("MONGO_URL"))


# Ouvrir la base de donnees
def connect_db():
    return client["game"]


def close_db():
    client.close()


def recuperer_persos_db(db):
    return list(db["characters"].find())


def recuperer_monstres_db(db):
    return list(db["monsters"].find())


def enregistrer_score(db, score):
    db.scores.insert_one(score)


def get_score_db(db):
    return list(db.scores.find())
