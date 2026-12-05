# Connexion à la base de données MoodAligner (Kenza)
#
# Ce fichier est le seul endroit du projet qui se connecte à MariaDB / MySQL.
# Les autres fichiers Python n'ouvrent jamais de connexion eux-mêmes :
# ils utilisent les deux fonctions lire() et ecrire() ci-dessous.
#
# Exemples :
#   from src.connexion import lire, ecrire
#
#   emotions = lire("SELECT id_emotion, emotion FROM Emotion")
#   # -> [{"id_emotion": 1, "emotion": "Stresse"}, ...]
#
#   ecrire(
#       "INSERT INTO Avis (utile, id_anonyme, id_emotion, id_contenu) VALUES (%s, %s, %s, %s)",
#       (True, "abc-123", 1, 21),
#   )
#
# Toujours mettre les valeurs dans le deuxième argument (avec %s dans la requête),
# jamais directement dans le texte de la requête : c'est ce qui protège
# contre les injections SQL.

import os

import mysql.connector

# Paramètres de connexion.
# Les valeurs par défaut marchent avec XAMPP (utilisateur root, sans mot de passe).
# Si votre base a un autre utilisateur ou un mot de passe, ne modifiez pas ce fichier :
# définissez les variables d'environnement avant de lancer l'application, par exemple
#   export MOODALIGNER_DB_USER=moodaligner
#   export MOODALIGNER_DB_PASSWORD=monmotdepasse
CONFIG = {
    "host": os.environ.get("MOODALIGNER_DB_HOST", "localhost"),
    "port": int(os.environ.get("MOODALIGNER_DB_PORT", "3306")),
    "user": os.environ.get("MOODALIGNER_DB_USER", "root"),
    "password": os.environ.get("MOODALIGNER_DB_PASSWORD", ""),
    "database": os.environ.get("MOODALIGNER_DB_NAME", "moodaligner"),
    "charset": "utf8mb4",
}


def obtenir_connexion():
    """Ouvre et renvoie une nouvelle connexion à la base."""
    return mysql.connector.connect(**CONFIG)


def lire(requete, parametres=()):
    """Exécute une requête SELECT et renvoie la liste des lignes.

    Chaque ligne est un dictionnaire {nom_de_colonne: valeur}.
    Renvoie une liste vide s'il n'y a aucun résultat.
    """
    connexion = obtenir_connexion()
    try:
        curseur = connexion.cursor(dictionary=True)
        curseur.execute(requete, parametres)
        lignes = curseur.fetchall()
        curseur.close()
        return lignes
    finally:
        connexion.close()


def ecrire(requete, parametres=()):
    """Exécute une requête INSERT, UPDATE ou DELETE et l'enregistre (commit).

    Renvoie l'identifiant de la ligne créée pour un INSERT (sinon 0).
    """
    connexion = obtenir_connexion()
    try:
        curseur = connexion.cursor()
        curseur.execute(requete, parametres)
        connexion.commit()
        identifiant = curseur.lastrowid or 0
        curseur.close()
        return identifiant
    finally:
        connexion.close()


if __name__ == "__main__":
    # Test rapide : python -m src.connexion
    for table in ["Emotion", "Activite", "Tag", "Contenus", "Posseder", "Rechercher", "Correspondre", "Avis"]:
        nombre = lire(f"SELECT COUNT(*) AS n FROM {table}")[0]["n"]
        print(f"{table} : {nombre} ligne(s)")
