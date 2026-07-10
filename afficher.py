# =============================================================
#  Module : afficher.py
#  Rôle   : Afficher la liste de tous les candidats enregistrés
#  Auteur : Mame Diakhou
#
#  Exigence du sujet couverte : fonctionnalité OBLIGATOIRE
#  "Afficher les candidats"
# =============================================================

from ajouter import liste_candidats  # accès à la base de données partagée


def afficher_candidats():
    print("\n=== LISTE DES CANDIDATS ===")

    if not liste_candidats:                                    # condition
        print("Aucun candidat enregistré.")
        return

    for i, c in enumerate(liste_candidats, 1):                 # boucle for
        print(f"\nCandidat n°{i}")
        print(f"   Prénom  : {c['prenom']}")
        print(f"   Nom     : {c['nom']}")
        print(f"   Âge     : {c['age']} ans")
        print(f"   Domaine : {c['domaine']}")
        print(f"   Statut  : {c['statut']}")   # champ lié au bonus "statut de candidature"

    print(f"\nTotal : {len(liste_candidats)} candidat(s) enregistré(s).")