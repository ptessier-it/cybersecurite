
""""
Fichier     : generer_empreinte.py
Auteur      : Patrice Tessier
Date        : 2026-12-21
Description : Générer l'empreinte numérique d'un fichier à l'aide des de l'algorithme
              de hachage SHA 256 ou 512.
"""


# Importation de la bibliothèque hashlib pour le calcul du hash  SHA256 ou SHA512
import hashlib

# Définition de la classe de hachage de fichiers.
class HachageFichier:
    """ Gérer l'empreinte d'un fichier """
    
    def __init__(self, titre, entete_menu, menu):
        self.titre = titre
        self.entete_menu = entete_menu
        self.menu = menu
        

    def afficher_description(self):
        print(self.titre)
        print(self.entete_menu)
        print("-"*len(self.entete_menu))
        print(self.menu)



    def valider_choix_algorithme(self):


        # Valider le choix de l'algorithme — accepter uniquement 256 ou 512    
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
                        print("Erreur! Option invlalide.")

            except ValueError:
                print("Erreur! Veuillez entrer un nombre entier.")

        return self.valider_nom_fichier()

    def valider_nom_fichier(self):

        
        # Boucle pour gérer les erreurs de fichier non trouvé
        while True:
                
            # Essayer de lire le fichier et de calculer le hash selon le choix de l'utilisateur (SHA256 ou SHA512)
            try:

                # Demander à l'utilisateur de saisir le nom du fichier
                chemin_fichier = input("Entrer le chemin complet du fichier : ")

                # Enlever les espace blanc aux extrémités et les guillement dans le chemi. du fichier.
                chemin_fichier = chemin_fichier.strip().strip('"')
                    
                # Lire le fichier en bytes et calculer le hash choisi (SHA256 ou SHA512)
                with open(chemin_fichier, "rb") as fichier:    # Ouvrir le fichier en mode binaire pour lire les bytes
                    file_bytes = fichier.read()


                # Claculee l'empreinte sleoin l'algorithme choisi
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

            # Gérer l'exception si le fichier n'est pas trouvé
            except FileNotFoundError:
                print(f"Erreur : Le fichier '{chemin_fichier}' est introuvable.")
                

 
#¸<--- Programe principal --->

titre = """
------------------------------------------
    Générateur de hash SHA256 / SHA512
              Version 1.0
            Patrice Tessier
------------------------------------------
"""



# Titre de l'entete
entete_menu = "Options de hachage"


menu = ("""
[1] Hachage 256
[2] Hachage 512
[0] Quitter
""")

hachage = HachageFichier(titre, entete_menu, menu)

hachage.afficher_description()
hachage.valider_choix_algorithme()
