# =============================================================
#  Module : rechercher.py
#  Rôle   : Rechercher un candidat par son nom
#  Auteur : Dime Bomou
#
#  Exigence du sujet couverte : fonctionnalité OBLIGATOIRE
#  "Rechercher un candidat"
# =============================================================

from ajouter import liste_candidats  # accès à la base de données partagée


def rechercher_candidat():
    recherche = input("Nom (ou prénom, ou nom complet) à rechercher : ").strip().lower()

    trouve = False

    for c in liste_candidats:                              # boucle for : parcours des candidats
        nom_complet = (c["prenom"] + " " + c["nom"]).lower()
        # condition : on accepte une correspondance sur le nom seul,
        # le prénom seul, OU le nom complet (prénom + nom)
        if (recherche == c["nom"].lower()
                or recherche == c["prenom"].lower()
                or recherche == nom_complet):
            print("\nPrénom :", c["prenom"])
            print("Nom     :", c["nom"])
            print("Âge     :", c["age"])
            print("Domaine :", c["domaine"])
            print("Statut  :", c["statut"])
            trouve = True
            # pas de "break" : on continue pour gérer le cas d'homonymes

    if trouve == False:                                     # condition
        print("Candidat introuvable.\n")
