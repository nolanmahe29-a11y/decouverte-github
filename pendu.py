import random


MOTS = [
    "banane",
    "chocolat",
    "ordinateur",
    "papillon",
    "montagne",
    "soleil",
    "fromage",
    "bibliotheque",
    "voiture",
    "chanson",
    "avion",
    "arbre",
    "arabe",
    "bateau",
    "ballon",
    "cadeau",
    "camera",
    "capitale",
    "carnet",
    "cerise",
    "cheval",
    "ciel",
    "cinema",
    "citron",
    "classe",
    "crayon",
    "cuisine",
    "danse",
    "desert",
    "dessin",
    "etoile",
    "famille",
    "fenetre",
    "fleur",
    "foret",
    "fourmi",
    "fusee",
    "guitare",
    "histoire",
    "jardin",
    "journal",
    "lampe",
    "langage",
    "lecon",
    "livre",
    "maison",
    "manteau",
    "medecin",
    "minute",
    "musique",
    "nuage",
    "oiseau",
    "orange",
    "oreille",
    "pain",
    "panier",
    "parachute",
    "parc",
    "patate",
    "peinture",
    "pirate",
    "pomme",
    "porte",
    "prairie",
    "question",
    "radio",
    "riviere",
    "robot",
    "route",
    "salade",
    "souris",
    "sport",
    "table",
    "tomate",
    "tunnel",
    "village",
    "volcan",
    "voyage",
    "zebre",
]

DESSINS = [
    """
  +---+
  |   |
      |
      |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========""",
]


def afficher_mot(mot, lettres_trouvees):
    """Affiche les lettres trouvees et masque les autres."""
    return " ".join(lettre if lettre in lettres_trouvees else "_" for lettre in mot)


def jouer(mots_disponibles):
    """Joue une partie. Renvoie True si le joueur gagne, False sinon."""
    mot = random.choice(mots_disponibles)
    mots_disponibles.remove(mot)  # evite de retomber sur le meme mot
    lettres_trouvees = set()
    lettres_proposees = set()
    erreurs = 0
    nombre_erreurs_max = len(DESSINS) - 1

    while erreurs < nombre_erreurs_max:
        print(DESSINS[erreurs])
        print("Mot :", afficher_mot(mot, lettres_trouvees))
        print("Lettres deja proposees :", ", ".join(sorted(lettres_proposees)) or "aucune")

        proposition = input("Propose une lettre : ").strip().lower()
        if len(proposition) != 1 or proposition not in "abcdefghijklmnopqrstuvwxyz":
            print("Entre une seule lettre de A a Z.")
            continue
        if proposition in lettres_proposees:
            print("Tu as deja propose cette lettre.")
            continue

        lettres_proposees.add(proposition)
        if proposition in mot:
            lettres_trouvees.add(proposition)
            if all(lettre in lettres_trouvees for lettre in mot):
                print("Bravo, tu as trouve le mot :", mot)
                return True
        else:
            erreurs += 1
            print("Rate !")

    print(DESSINS[erreurs])
    print("Perdu ! Le mot etait :", mot)
    return False


def demander_rejouer():
    """Demande au joueur s'il veut rejouer (o/n)."""
    while True:
        reponse = input("Veux-tu rejouer ? (o/n) : ").strip().lower()
        if reponse in ("o", "oui"):
            return True
        if reponse in ("n", "non"):
            return False
        print("Reponds par o ou n.")


def main():
    print("Bienvenue au jeu du pendu !")
    victoires = 0
    defaites = 0
    mots_disponibles = list(MOTS)

    while True:
        if not mots_disponibles:
            print("Tu as joue tous les mots, on recommence la liste !")
            mots_disponibles = list(MOTS)

        if jouer(mots_disponibles):
            victoires += 1
        else:
            defaites += 1

        print(f"Score : {victoires} victoire(s), {defaites} defaite(s)")

        if not demander_rejouer():
            break

    total = victoires + defaites
    print(f"\nFin du jeu ! Tu as gagne {victoires} partie(s) sur {total}.")
    print("Merci d'avoir joue !")


if __name__ == "__main__":
    main()
