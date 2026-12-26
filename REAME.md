# TP Séance 3 — Sécurisation de la classe Equipement

## 1. Présentation du projet

Ce projet consiste à améliorer la classe `Equipement` développée pendant la séance 2.

L'objectif est de sécuriser les données, de contrôler les modifications et de permettre la comparaison et le tri des équipements.

## 2. Objectifs

- Contrôler les états des équipements.
- Protéger l'identifiant contre les modifications.
- Vérifier la validité des identifiants.
- Comparer deux équipements.
- Trier les équipements selon leur date d'achat.
- Créer des équipements à partir de lignes de texte.

## 3. Structure du projet

```text
poo-python-s3/
│
├── equipement.py
├── demo.py
├── NOTES.md
└── README.md
```

## 4. Fonctionnalités réalisées

- `ETATS_AUTORISES` définit les états acceptés.
- `identifiant_valide()` vérifie les identifiants.
- `etat` contrôle les changements d'état.
- `__eq__()` compare les équipements.
- `__hash__()` permet l'utilisation des ensembles.
- `__lt__()` permet le tri.
- `depuis_ligne()` construit un équipement depuis un texte.

## 5. Cas d’usage

La classe accepte les équipements possédant un identifiant valide, une date d'achat et un état autorisé.
Elle accepte les états neuf, en service et en panne.
Elle refuse les identifiants incorrects et les états non autorisés.
Elle empêche également la modification de l'identifiant après la création.
Deux équipements ayant le même identifiant sont considérés comme égaux.
Ces contrôles permettent de garantir la cohérence des données et de faciliter le tri du parc.

## 6. Exécution

Pour lancer le programme, utilisez :

```bash
python demo.py
```

## 7. Technologies utilisées

- Python 3
- Programmation orientée objet
- Git
- GitHub

## 8. Auteur

Projet réalisé dans le cadre du TP de programmation orientée objet — Séance 3.