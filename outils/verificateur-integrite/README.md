# Vérificateur d'intégrité SHA-256 et SHA-512

## Description

Outil en ligne de commande développé en Python permettant de
vérifier l'intégrité d'un fichier en comparant son empreinte
numérique SHA-256 ou SHA-512 avec une empreinte de référence.

## Fonctionnalités

- Menu interactif.
- Vérification SHA-256 et SHA-512.
- Calcul de l'empreinte numérique d'un fichier.
- Comparaison avec une empreinte de référence.
- Normalisation de l'empreinte de référence.
- Validation des choix du menu.
- Gestion des erreurs de saisie et des fichiers introuvables.

## Technologies utilisées

- Python
- Module hashlib
- Programmation orientée objet (POO)
- Structure match/case
- Gestion des exceptions (try/except)

## Prérequis

- Python 3.10 ou supérieur.
- Aucune dépendance externe.

## Utilisation

Exécuter le script dans un terminal :

    python verifier_empreinte.py

1. Sélectionner l'algorithme de hachage.
2. Entrer le chemin du fichier à vérifier.
3. Entrer l'empreinte de référence.
4. Consulter le résultat de la vérification.

## Résultats

- Empreintes identiques : intégrité du fichier vérifiée.
- Empreintes différentes : avertissement signalant une différence.

L'empreinte de référence doit provenir d'une source fiable.

## Version

- Version : 1.0
- Date : 26 décembre 2026

## Auteur

Patrice Tessier

## Licence

MIT