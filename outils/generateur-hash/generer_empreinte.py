"""
Fichier     : generer_empreinte.py
Auteur      : Patrice Tessier
Date        : 2026-12-21
Description : Générer l'empreinte numérique d'un fichier à l'aide de
              l'algorithme de hachage SHA-256 ou SHA-512.
"""


# Importation du module hashlib pour le calcul des empreintes numériques.
import hashlib


# Définition de la classe de hachage de fichiers.
class HachageFichier:
    """Génère l'empreinte numérique d'un fichier à l'aide de SHA-256 ou SHA-512."""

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

        return self.generer_empreinte_fichier()

    def generer_empreinte_fichier(self):
        """Calcule et affiche l'empreinte numérique du fichier."""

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

                # Afficher l'empreinte du fichier.
                print(f"Empreinte SHA-{self.choix} : {empreinte}")
                break

            # Gérer l'exception si le fichier est introuvable.
            except FileNotFoundError:
                print(f"Erreur : Le fichier '{chemin_fichier}' est introuvable.")


# <--- Programme principal --->

# Titre du programme.
titre = """
-----------------------------------------------
   Générateur d'empreintes SHA-256 / SHA-512
                  Version 1.0
                Patrice Tessier
-----------------------------------------------
"""

# Titre de l'en-tête.
entete_menu = "Options de hachage"

# Options du menu.
menu = """
[1] Hachage SHA-256
[2] Hachage SHA-512
[0] Quitter
"""

# Création d'une instance de la classe HachageFichier.
hachage = HachageFichier(titre, entete_menu, menu)

# Afficher le titre et le menu.
hachage.afficher_description()

# Valider le choix de l'algorithme et lancer la génération de l'empreinte.
hachage.valider_choix_algorithme()
