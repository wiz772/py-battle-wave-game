import copy


TEAM_SIZE = 3

# class Inventaire:
#   def __init__(self):
#       self.items = []

#   def add_items(self, item_name, quantity):
#       ajouter l'item à l'iventaire
            # Pour chaque items dans self.items:
                # si item name == item_name:
                    # item quantity += quantity
                    # return
            # append l'item à self.items

#   def remove_items(self, item_name, quantity): 
#      enlever l'item
class Inventaire:
    def __init__(self):
        self.items = []

    def add_item(self, item_name, quantity):
        for item in self.items:
            if item["name"] == item_name:
                item["quantity"] += quantity
                return
        self.items.append({"name": item_name, "quantity": quantity})

# self.inventaire = Inventaire()
class Joueur:
    def __init__(self, name):
        self.name = name
        self.waves = 0
        self.actual_wave = 0
        self.inventaire = []  

    def to_db_score(self):
        return {"player_name": self.name, "waves": self.waves}


def est_entite_en_vie(entite):
    return entite["pv"] > 0


def est_equipe_en_vie(equipe):
    return any(est_entite_en_vie(membre) for membre in equipe)


def est_equipe_complete(equipe):
    return len(equipe) >= TEAM_SIZE


def recuperer_membres_en_vie(equipe):
    return [membre for membre in equipe if est_entite_en_vie(membre)]


def infliger_degats(atk, defn):
    degats = max(atk["atk"] - defn["def"], 1)
    defn["pv"] = max(defn["pv"] - degats, 0)
    return f"{atk['name']} inflige {degats} degats a {defn['name']}"


def copy_entity(entite):
    return copy.deepcopy(entite)


def copy_team(equipe):
    return [copy_entity(membre) for membre in equipe]
