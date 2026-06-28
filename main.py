# =============================================================
#  Rôle    : Point d'entrée — menu principal
# =============================================================

from ajouter      import ajouter_candidat
from afficher     import afficher_candidats
from rechercher   import rechercher_candidat
from statistiques import domaine_plus_demande, statistiques_domaine, sauvegarder


def afficher_menu():
    """Affiche le menu principal"""
    print("\n" + "=" * 45)
    print("      SUNU EMPLOI — MENU PRINCIPAL")
    print("  Centre de Formation Professionnelle")
    print("=" * 45)
    print("  1. Ajouter un candidat")
    print("  2. Afficher tous les candidats")
    print("  3. Rechercher un candidat")
    print("  4. Domaine le plus demandé")
    print("  5. Statistiques par domaine")
    print("  6. Sauvegarder les données")
    print("  0. Quitter")
    print("=" * 45)


def main():
    """Boucle principale du programme"""
    print("\n" + "=" * 45)
    print("    Bienvenue dans SUNU EMPLOI")
    print("  Suivi des candidatures — ISI 2026")
    print("=" * 45)

    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()

        if   choix == "1": ajouter_candidat()
        elif choix == "2": afficher_candidats()
        elif choix == "3": rechercher_candidat()
        elif choix == "4": domaine_plus_demande()
        elif choix == "5": statistiques_domaine()
        elif choix == "6": sauvegarder()
        elif choix == "0":
            print("\n  Merci d'avoir utilisé SUNU EMPLOI !")
            print("  Au revoir !\n")
            break
        else:
            print("\n  Choix invalide. Entrez un numéro entre 0 et 6.")


# Point d'entrée du programme
if __name__ == "__main__":
    main()