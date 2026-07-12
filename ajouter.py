# =============================================================
#  Module : ajouter.py
#  Rôle   : Base de données des candidats + ajout d'un candidat
#  Auteur : Moustapha Seye
#
#  Exigences du sujet couvertes dans ce fichier :
#   - Fonctionnalité OBLIGATOIRE : "Ajouter un candidat"
#   - Fonctionnalité OBLIGATOIRE : "Enregistrer son domaine"
#     (le domaine est choisi dans la liste imposée par le sujet)
# =============================================================

# --- CONFIGURATION INITIALE ---
# Liste stricte des domaines de formation autorisés (selon le sujet)
DOMAINES_VALIDES = [
    "Développement Web",
    "Réseau",
    "Cybersécurité",
    "DevOps",
    "Intelligence Artificielle"
]

# Statuts possibles pour une candidature (bonus)
STATUTS_VALIDES = ["En attente", "Acceptée", "Refusée"]

# Base de données temporaire en mémoire pour stocker les candidats
liste_candidats = []


# --- Enregistrer son domaine (OBLIGATOIRE) ---
def choisir_domaine():
    """Affiche la liste des domaines et demande à l'utilisateur d'en choisir un.
    Retourne le nom du domaine choisi (str).
    Boucle 'while' + condition : tant que la saisie n'est pas un choix valide,
    on redemande (validation des saisies utilisateur)."""
    print("\nDomaines de formation disponibles :")
    for i, domaine in enumerate(DOMAINES_VALIDES, 1):          # boucle for
        print(f"  {i}. {domaine}")

    while True:                                                 # boucle while
        choix = input("Choisissez un domaine (numéro) : ").strip()
        if choix.isdigit() and 1 <= int(choix) <= len(DOMAINES_VALIDES):  # condition
            return DOMAINES_VALIDES[int(choix) - 1]
        print("❌ Choix invalide. Entrez un numéro valide dans la liste.")


# --- Ajouter un candidat (OBLIGATOIRE) ---
def ajouter_candidat():
    """Enregistre un nouveau candidat dans liste_candidats."""
    print("\n=== ENREGISTREMENT D'UN NOUVEAU CANDIDAT ===")

    # 1. Saisie et validation de l'identité (nom/prénom non vides)
    prenom = input("Entrez le prénom du candidat : ").strip()
    nom = input("Entrez le nom du candidat : ").strip()

    if not prenom or not nom:                                   # condition
        print("❌ Erreur : Le prénom et le nom ne peuvent pas être vides.")
        return

    # 2. Saisie et validation de l'âge (gestion des erreurs de type)
    while True:                                                  # boucle while
        age_saisi = input("Entrez l'âge du candidat : ").strip()
        if age_saisi.isdigit() and 15 <= int(age_saisi) <= 70:    # condition
            age = int(age_saisi)
            break
        print("❌ Erreur : Veuillez entrer un âge valide (nombre entre 15 et 70).")

    # 3. Choix du domaine de formation (dans la liste autorisée)
    #    -> couvre "Enregistrer son domaine"
    domaine = choisir_domaine()

    # 4. Statut initial de la candidature
    #    -> support de la fonctionnalité BONUS "Statut de la candidature"
    statut = "En attente"

    # 5. Construction et enregistrement du candidat dans la base en mémoire
    candidat = {
        "prenom": prenom,
        "nom": nom,
        "age": age,
        "domaine": domaine,
        "statut": statut
    }
    liste_candidats.append(candidat)

    print(f"\n✅ Candidat {prenom} {nom} ajouté avec succès dans le domaine « {domaine} » !")
