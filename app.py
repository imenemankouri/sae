# Fichier principal de MoodAligner (Kenza)
# Lancer avec : python app.py  puis ouvrir http://127.0.0.1:5000

import mysql.connector
from flask import Flask, jsonify, render_template

from src.connexion import lire

app = Flask(__name__)

# Routes des autres fichiers : décommenter sa ligne quand son fichier a un bp
# from src.retour import bp as bp_retour
# app.register_blueprint(bp_retour)
# from src.recommandation import bp as bp_recommandation
# app.register_blueprint(bp_recommandation)
# from src.favoris import bp as bp_favoris
# app.register_blueprint(bp_favoris)


@app.route("/")
def accueil():
    return render_template("index.html")


@app.route("/api/emotions")
def liste_emotions():
    emotions = lire("SELECT id_emotion, emotion FROM Emotion ORDER BY id_emotion")
    return jsonify({"emotions": emotions})


@app.route("/api/activites")
def liste_activites():
    activites = lire("SELECT id_activite, activite FROM Activite ORDER BY id_activite")
    return jsonify({"activites": activites})


# Pour vérifier que Python lit bien la base
@app.route("/api/test-bdd")
def test_bdd():
    nb_emotions = lire("SELECT COUNT(*) AS nb FROM Emotion")[0]["nb"]
    nb_contenus = lire("SELECT COUNT(*) AS nb FROM Contenus")[0]["nb"]
    return jsonify({"ok": True, "emotions": nb_emotions, "contenus": nb_contenus})


# Si la base plante, on renvoie quand même du JSON
@app.errorhandler(mysql.connector.Error)
def erreur_base(erreur):
    return jsonify({"erreur": "Problème avec la base de données : " + str(erreur)}), 500


if __name__ == "__main__":
    app.run(debug=True)
