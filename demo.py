
from equipement import Equipement


# ---------------------------------
# LISTE DES EQUIPEMENTS A CHARGER
# ---------------------------------

LIGNES = [
    "E01;Ordinateur;2023-03-15;neuf",
    "E02;Serveur;2021-09-01;en service",
    "E03;Imprimante;2025-06-20;neuf",
    "E04;Ordinateur;2024-11-05;en service",
    "E05;Scanner;2022-02-10;cassé",
    "X;Routeur;2022-02-10;neuf",
    "E06;Switch;2024-13-01;neuf",
]


# ---------------------------------
# 1. CHARGEMENT DU PARC
# ---------------------------------

print("--- Chargement ---")

parc = []

for ligne in LIGNES:

    try:
        equipement = Equipement.depuis_ligne(ligne)
        parc.append(equipement)

    except ValueError as erreur:
        print(f"Ligne ignorée ({ligne}) : {erreur}")

print(f"\n{len(parc)} équipements chargés")


# ---------------------------------
# 2. AFFICHAGE DU PARC TRIE
# ---------------------------------

print("\n--- Parc trié par date d'achat ---")

parc_trie = sorted(parc)

for equipement in parc_trie:
    print(equipement.date_achat, equipement)


# ---------------------------------
# 3. PLUS ANCIEN ET PLUS RECENT
# ---------------------------------

plus_ancien = min(parc)
plus_recent = max(parc)

print(f"Plus ancien : {plus_ancien.identifiant}")
print(f"Plus récent : {plus_recent.identifiant}")


# ---------------------------------
# 4. OPERATIONS REFUSEES
# ---------------------------------

print("\n--- Opérations refusées ---")

try:
    parc[0].etat = "xyz"

except ValueError as erreur:
    print(f"Refusé : {erreur}")


try:
    parc[0].identifiant = "Z9"

except AttributeError as erreur:
    print(f"Refusé : {erreur}")


# ---------------------------------
# 5. TEST DE L'EGALITE
# ---------------------------------

print("\n--- Égalité ---")

pc1 = Equipement.depuis_ligne(
    "E01;Ordinateur;2023-03-15;neuf"
)

pc2 = Equipement.depuis_ligne(
    "E01;Portable;2020-01-01;en panne"
)

print(pc1 == pc2)
print(pc1 is pc2)

ensemble = {pc1, pc2}

print(pc1 in ensemble)
print(f"{len(ensemble)} équipement distinct dans l'ensemble")
