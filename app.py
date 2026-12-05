# Fichier principal de MoodAligner (Kenza)
#
# Lancer l'application depuis la racine du projet :
#   python app.py
# puis ouvrir http://127.0.0.1:5000 dans le navigateur.
#
# Rôle de ce fichier :
#   1. créer l'application Flask ;
#   2. afficher la page d'accueil (templates/index.html) ;
#   3. brancher les routes écrites par chacune dans src/ ;
#   4. fournir les routes communes : liste des émotions, des activités, test de la base.

import importlib

import mysql.connector
from flask import Flask, jsonify, render_template

from src.connexion import lire

app = Flask(__name__)
app.json.ensure_ascii = False  # garder les accents lisibles dans les réponses JSON


# ---------------------------------------------------------------
# Branchement des routes de chacune
# ---------------------------------------------------------------
# Chaque fichier de src/ qui contient des routes crée un Blueprint nommé bp :
#
#   from flask import Blueprint
#   bp = Blueprint("retour", __name__)
#
#   @bp.route("/api/avis", methods=["POST"])
#   def ...
#
# Il suffit d'ajouter le nom du fichier dans la liste ci-dessous.
# Un fichier qui n'a pas encore de bp est simplement ignoré :
# l'application démarre quand même.
MODULES_AVEC_ROUTES = [
    "src.retour",          # Amel : /api/avis
    "src.recommandation",  # Lynda : /api/recommandation
    "src.favoris",         # Mélissa : /api/favoris
]

for nom_module in MODULES_AVEC_ROUTES:
    module = importlib.import_module(nom_module)
    blueprint = getattr(module, "bp", None)
    if blueprint is not None:
        app.register_blueprint(blueprint)
        print(f"Routes chargées : {nom_module}")
    else:
        print(f"Pas encore de routes dans {nom_module} (pas de variable bp)")


# ---------------------------------------------------------------
# Page d'accueil
# ---------------------------------------------------------------
@app.route("/")
def accueil():
    return render_template("index.html")


# ---------------------------------------------------------------
# Routes communes (voir docs/contrat-json.md)
# ---------------------------------------------------------------
@app.route("/api/emotions")
def liste_emotions():
    emotions = lire("SELECT id_emotion, emotion FROM Emotion ORDER BY id_emotion")
    return jsonify({"emotions": emotions})


@app.route("/api/activites")
def liste_activites():
    activites = lire("SELECT id_activite, activite FROM Activite ORDER BY id_activite")
    return jsonify({"activites": activites})


@app.route("/api/test-bdd")
def test_bdd():
    """Vérifie que Python lit bien la base : renvoie le nombre de lignes de chaque table."""
    tables = ["Emotion", "Activite", "Tag", "Contenus", "Posseder", "Rechercher", "Correspondre", "Avis"]
    resultat = {}
    for table in tables:
        resultat[table] = lire(f"SELECT COUNT(*) AS n FROM {table}")[0]["n"]
    return jsonify({"ok": True, "lignes_par_table": resultat})


# ---------------------------------------------------------------
# Erreurs : toujours répondre en JSON (format du contrat)
# ---------------------------------------------------------------
@app.errorhandler(mysql.connector.Error)
def erreur_base(erreur):
    return jsonify({"erreur": f"Problème avec la base de données : {erreur.msg}"}), 500


@app.errorhandler(404)
def page_introuvable(erreur):
    return jsonify({"erreur": "Adresse introuvable"}), 404


if __name__ == "__main__":
    app.run(debug=True)
