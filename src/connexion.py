# Connexion à la base MoodAligner (Kenza)
# Les autres fichiers utilisent lire() et ecrire(), ils n'ouvrent jamais de connexion eux-mêmes.

import os
import mysql.connector

# Par défaut : root sans mot de passe, comme sur XAMPP.
# Sur mon PC (Fedora) j'ai un autre utilisateur, je le donne avec des variables d'environnement.
UTILISATEUR = os.environ.get("MOODALIGNER_DB_USER", "root")
MOT_DE_PASSE = os.environ.get("MOODALIGNER_DB_PASSWORD", "")
# Si la base n'est pas sur la même machine (ex : Python dans WSL et XAMPP sous Windows), on donne son adresse IP
HOTE = os.environ.get("MOODALIGNER_DB_HOST", "localhost")


def obtenir_connexion():
    return mysql.connector.connect(
        host=HOTE,
        user=UTILISATEUR,
        password=MOT_DE_PASSE,
        database="moodaligner",
    )


# Pour les SELECT : renvoie une liste de dictionnaires, une ligne = un dictionnaire
def lire(requete, parametres=()):
    connexion = obtenir_connexion()
    curseur = connexion.cursor(dictionary=True)
    curseur.execute(requete, parametres)
    lignes = curseur.fetchall()
    connexion.close()
    return lignes


# Pour les INSERT, UPDATE, DELETE : enregistre et renvoie l'id de la ligne créée
def ecrire(requete, parametres=()):
    connexion = obtenir_connexion()
    curseur = connexion.cursor()
    curseur.execute(requete, parametres)
    connexion.commit()
    nouvel_id = curseur.lastrowid
    connexion.close()
    return nouvel_id


# Test : python -m src.connexion
if __name__ == "__main__":
    print(lire("SELECT * FROM Emotion"))
