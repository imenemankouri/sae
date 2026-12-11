# enregistrement utile / pas utile

#importer outils flask 
from flask import Blueprint, request, jsonify
from src.connexion import ecrire
import mysql.connector

bp = Blueprint("retour", __name__)


@bp.route("/api/avis", methods=["POST"])
def lecture_json():
    # lit les données provenant de l'avis envoyé par la page (commande curl )
    lecture_avis = request.get_json(silent=True)
    noms_colonnes = ["id_contenu", "id_emotion", "utile", "id_anonyme"]
    # Verifier que lecture_avis est un dictionnaire
    if not isinstance(lecture_avis, dict):
        return jsonify({"erreur" :"le contenu de la requete doit être un dictionnaire"}), 400
    #verification que l'avis contient tous les champs 
    for nom in noms_colonnes:
        if nom not in lecture_avis:
            return jsonify({"erreur": nom + " : champ manquant"}), 400
    # verification que 'utile' est bien un boolean
    if not isinstance(lecture_avis['utile'], bool):
        return jsonify({"erreur": " utile doit être un boolean"}), 400
    
    # verification identifiant valide
    identifiants = ['id_contenu', 'id_emotion']
    for nb_id in identifiants:
        if not isinstance(lecture_avis[nb_id], int) or isinstance(lecture_avis[nb_id],bool ):
            return jsonify({"erreur" : "l'identifiant n'est pas un entier"}), 400
    if not isinstance(lecture_avis['id_anonyme'], str) or len(lecture_avis['id_anonyme']) == 0 :
        return jsonify({"erreur": "l'identifiant n'est pas valide"}), 400
    if len(lecture_avis['id_anonyme']) > 50 :
        return jsonify({"erreur": "L'identifiant est trop grand (>50 carac)"}), 400
    
    # verification que l'identifiant contenu ou emotion existe dans la base 
    try :
        # enregitre l'avis 
        enregistre_avis(lecture_avis)
        return jsonify({ "ok": True }), 201
    except mysql.connector.IntegrityError:
        # renvoie erreur si id n'existe pas
        return jsonify({"erreur" : "l'identifiant contenu/emotion ne peut pas être ajouté à la base"}),400

# fonction qui enregistre l'avis de l'utilisateur dans la table Avis 
def enregistre_avis(avis):
    requete = "INSERT INTO Avis(utile, id_anonyme, id_contenu, id_emotion) VALUES ( %s, %s, %s,%s)"
    param = (avis['utile'], avis['id_anonyme'], avis['id_contenu'], avis['id_emotion'])
    ecrire(requete, param)

