# =============================================================
#  SUNU EMPLOI — rechercher.py  (Dime BOMOU)python3 main.py
#  Fonctionnalité : Rechercher un candidat par nom
# =============================================================

from donnees import candidats


def rechercher_candidat():
    print("\n" + "=" * 45)
    print("        RECHERCHER UN CANDIDAT")
    print("=" * 45)

    mot = input("Entrez le nom à rechercher : ").strip().lower()

    resultats = [c for c in candidats if mot in c["nom"].lower()]

    if len(resultats) == 0:
        print(f"  Aucun candidat trouvé pour '{mot}'.")
    else:
        print(f"\n  {len(resultats)} résultat(s) trouvé(s) :\n")
        for c in resultats:
            print(f"  Nom     : {c['nom']}")
            print(f"  Domaine : {c['domaine']}")
            print(f"  Statut  : {c['statut']}")
            print(f"  Date    : {c['date']}")
            print("  " + "-" * 30)

    print("=" * 45)