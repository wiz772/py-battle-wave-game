import os
from time import sleep

from InquirerPy.prompts.list import ListPrompt
from rich.align import Align
from rich.columns import Columns
from rich.console import Console
from rich.panel import Panel


console = Console()


def clear_console():
    os.system("cls" if os.name == "nt" else "clear")


# Afficher une erreur lorsque le choix est invalide
def error_message_choice():
    print("Choix invalide, veuillez choisir une option valide")


def get_valid_choice(message, options, error_message):
    clear_console()
    choice = ListPrompt(
        message=message,
        choices=options,
    ).execute()
    return options.index(choice) + 1


def create_menu_message():
    return "Entrez votre choix: "


def create_perso_message(perso):
    return f"{perso['name']} - ATK : {perso['atk']} - HP : {perso['pv']} - DEF : {perso['def']}"


def create_persos_message(persos):
    return "Choisissez un perso parmi les suivants:"


def afficher_equipe(equipe):
    for i in range(3):
        if i < len(equipe):
            print(f"{i + 1}. {create_perso_message(equipe[i])}")
        else:
            print(f"{i + 1}. [Vide]")


def creer_titre_tour(player):
    title = f"Tour de {player.name} - Vague {player.actual_wave}"
    return Panel(
        Align.center(title, style="bold blue"),
        border_style="blue",
    )


def creer_text_equipe(equipe):
    return "\n".join(
        f"{membre['name']} - HP: {membre['pv']}" for membre in equipe
    )


def creer_team_panel(equipe):
    return Panel(
        creer_text_equipe(equipe),
        title="🟢 Equipe",
        border_style="green",
        expand=True,
    )


# creer_inventaire_panel(inventaire):
#    renvoyer nouveau panel
#        pour chaque item dans inventaire
#            ajouter item et quantité au panel
def creer_inventaire_panel(inventaire):
    return Panel(
        "\n".join(f"{item['name']} - Quantité: {item['quantity']}" for item in inventaire),
        title="Inventaire",
        border_style="yellow",
        expand=True,
    )

def creer_text_monstre(monstre):
    return f"{monstre['name']} - HP: {monstre['pv']}"


def creer_monstre_panel(monstre):
    return Panel(
        creer_text_monstre(monstre),
        title="🔴 Monstre",
        border_style="red",
        expand=True,
    )


def creer_infos_panel(evenement):
    return Panel(
        evenement["message"],
        title="Infos",
        border_style="yellow",
        expand=True,
    )


def afficher_evenements(player, evenements):
    titre_tour = creer_titre_tour(player)
    for evenement in evenements:
        clear_console()
        team = creer_team_panel(evenement["team"])
        monster = creer_monstre_panel(evenement["monster"])
        infos = creer_infos_panel(evenement)
        console.print(titre_tour)
        console.print(Columns([team, infos, monster]))
        sleep(2)
