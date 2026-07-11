# =============================================================
#  Module : statistiques.py
#  Rôle   : Statistiques par domaine + sauvegarde des données
#  Auteur : Matar Gueye
#
#  Exigences du sujet couvertes dans ce fichier (toutes en BONUS) :
#   - "Afficher le domaine le plus demandé"
#   - "Statistiques par domaine"
#   - "Statut de la candidature (en attente, acceptée, refusée)"
#   - "Sauvegarde dans un fichier texte" (NB du sujet)
# =============================================================

from ajouter import liste_candidats, DOMAINES_VALIDES  # accès à la base partagée


# --- BONUS : "Afficher le domaine le plus demandé" ---
def domaine_plus_demande():
    """Affiche le domaine de formation ayant reçu le plus de candidatures."""
    print("\n--- Domaine le plus demandé ---")

    if len(liste_candidats) == 0:                     # condition
        print("Aucun candidat enregistré.")
        return

    compteur = {}
    for domaine in DOMAINES_VALIDES:                  # boucle for
        compteur[domaine] = 0

    for c in liste_candidats:                          # boucle for
        compteur[c["domaine"]] = compteur[c["domaine"]] + 1

    domaine_top = max(compteur, key=compteur.get)

    if compteur[domaine_top] == 0:                     # condition
        print("Aucune candidature enregistrée pour le moment.")
        return

    print(f"Le domaine le plus demandé est : {domaine_top} ({compteur[domaine_top]} candidature(s))")


# --- BONUS : "Statistiques par domaine" + "Statut de la candidature" ---
def statistiques_domaine():
    """Affiche, pour chaque domaine, le nombre total de candidats
    ainsi que la répartition par statut de candidature."""
    print("\n--- Statistiques par domaine ---")

    if len(liste_candidats) == 0:                       # condition
        print("Aucun candidat.")
        return

    for domaine in DOMAINES_VALIDES:                    # boucle for (parcours des domaines)
        total = 0
        acceptes = 0
        en_attente = 0
        refuses = 0

        for c in liste_candidats:                        # boucle for (parcours des candidats)
            if c["domaine"] == domaine:                   # condition
                total = total + 1
                if c["statut"] == "Acceptée":              # condition
                    acceptes = acceptes + 1
                elif c["statut"] == "En attente":           # condition
                    en_attente = en_attente + 1
                else:
                    refuses = refuses + 1

        if total > 0:                                     # condition : n'affiche que les domaines utilisés
            print(f"\nDomaine : {domaine}")
            print("  Total       : " + str(total))
            print("  Acceptés    : " + str(acceptes))
            print("  En attente  : " + str(en_attente))
            print("  Refusés     : " + str(refuses))


# --- BONUS : "Sauvegarde dans un fichier texte" ---
def sauvegarder():
    """Sauvegarde la liste des candidats dans un fichier texte (bonus)."""
    if len(liste_candidats) == 0:                          # condition
        print("\nAucun candidat à sauvegarder.")
        return

    nom_fichier = "candidats_sunu_emploi.txt"
    with open(nom_fichier, "w", encoding="utf-8") as fichier:
        fichier.write("=== LISTE DES CANDIDATS - SUNU EMPLOI ===\n\n")
        for i, c in enumerate(liste_candidats, 1):
            fichier.write(f"Candidat n°{i}\n")
            fichier.write(f"  Prénom  : {c['prenom']}\n")
            fichier.write(f"  Nom     : {c['nom']}\n")
            fichier.write(f"  Âge     : {c['age']} ans\n")
            fichier.write(f"  Domaine : {c['domaine']}\n")
            fichier.write(f"  Statut  : {c['statut']}\n\n")

    print(f"\n✅ Données sauvegardées avec succès dans le fichier « {nom_fichier} » !")
