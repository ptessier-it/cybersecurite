"""
Fichier     : verifier_empreinte.py
Auteur      : Patrice Tessier
Date        : 2026-12-26
Description : Vérifier l'intégrité d'un fichier en comparant son empreinte
              numérique SHA-256 ou SHA-512 avec une empreinte de référence.
"""


# Importation du module hashlib pour le calcul des empreintes numériques.
import hashlib


# Définition de la classe de vérification d'intégrité.
class VerificateurIntegrite:
    """Vérifie l'intégrité d'un fichier à l'aide de SHA-256 ou SHA-512."""

    def __init__(self, titre, entete, menu):
        """Initialise les attributs de la classe."""

        self.titre = titre
        self.entete = entete
        self.menu = menu

    def afficher_description(self):
        """Affiche le titre, l'en-tête et les options du menu."""

        print(self.titre)
        print(self.entete)
        print("-" * len(self.entete))
        print(self.menu)

    def valider_choix_algorithme(self):
        """Valide le choix de l'algorithme de hachage."""

        while True:

            try:
                choix = int(input("Votre choix : "))

                match choix:

                    case 1:
                        self.choix = 256
                        break

                    case 2:
                        self.choix = 512
                        break

                    case 0:
                        print("Au revoir!")
                        return

                    case _:
                        print("Erreur! Option invalide.")

            except ValueError:
                print("Erreur! Veuillez entrer un nombre entier.")

        return self.verifier_integrite_fichier()

    def verifier_integrite_fichier(self):
        """Calcule et compare l'empreinte du fichier avec celle de référence."""

        # Boucle pour gérer les erreurs de fichier non trouvé.
        while True:

            try:
                # Demander à l'utilisateur de saisir le chemin du fichier.
                chemin_fichier = input("Entrer le chemin du fichier : ")

                # Supprimer les espaces blancs et les guillemets aux extrémités.
                chemin_fichier = chemin_fichier.strip().strip('"')

                # Ouvrir le fichier en mode binaire et lire les octets.
                with open(chemin_fichier, "rb") as fichier:
                    file_bytes = fichier.read()

                # Calculer l'empreinte selon l'algorithme choisi.
                match self.choix:

                    case 256:
                        empreinte = hashlib.sha256(file_bytes).hexdigest()

                    case 512:
                        empreinte = hashlib.sha512(file_bytes).hexdigest()

                    case _:
                        return

                # Demander à l'utilisateur de saisir l'empreinte de référence.
                empreinte_reference = input("Entrer l'empreinte de référence : ").strip().lower()

                # Comparer les deux empreintes.
                if empreinte == empreinte_reference:
                    print("Les empreintes sont identiques. Intégrité du fichier vérifiée.")

                else:
                    print("Attention! Les empreintes sont différentes.")

                break

            # Gérer l'exception si le fichier est introuvable.
            except FileNotFoundError:
                print(f"Erreur : Le fichier '{chemin_fichier}' est introuvable.")


# <--- Programme principal --->

# Titre du programme.
titre = """
-----------------------------------------------
  Vérificateur d'empreintes SHA-256 / SHA-512
                  Version 1.0
                Patrice Tessier
-----------------------------------------------
"""

# Titre de l'en-tête.
entete_menu = "Options de vérification d'intégrité"

# Options du menu.
menu = """
[1] Vérification SHA-256
[2] Vérification SHA-512
[0] Quitter
"""

# Création d'une instance de la classe VerificateurIntegrite.
verificateur = VerificateurIntegrite(titre, entete_menu, menu)

# Afficher le titre et le menu.
verificateur.afficher_description()

# Valider le choix de l'algorithme et lancer la vérification.
verificateur.valider_choix_algorithme()