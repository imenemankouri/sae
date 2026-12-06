# enregistrement utile / pas utile

#importer outils flask 
from flask import Blueprint, request, jsonify
from src.connexion import ecrire

bp = Blueprint("retour", __name__)


@bp.route("/api/avis", methods=["POST"])
def lecture_json():
    lecture_avis = request.get_json()
    noms_colonnes = ["id_contenu", "id_emotion", "utile", "id_anonyme"]
    for nom in noms_colonnes:
        if nom not in lecture_avis:
            return jsonify({"erreur": nom + " : champ manquant"}), 400
    if not isinstance(lecture_avis['utile'], bool):
        return jsonify({"erreur": " utile doit être un boolean"}), 400

    identifiants = ['id_contenu', 'id_emotion']
    for nb_id in identifiants:
        if not isinstance(lecture_avis[nb_id], int) or isinstance(lecture_avis[nb_id],bool ):
            return jsonify({"erreur" : "l'identifiant n'est pas un entier"}), 400

    if not isinstance(lecture_avis['id_anonyme'], str) or len(lecture_avis['id_anonyme']) == 0 :
        return jsonify({"erreur": "l'identifiant n'est pas valide"}), 400
    enregistre_avis(lecture_avis)
    return jsonify({ "ok": True }), 201


def enregistre_avis(avis):
    requete = "INSERT INTO Avis(utile, id_anonyme, id_contenu, id_emotion) VALUES ( %s, %s, %s,%s)"
    param = (avis['utile'], avis['id_anonyme'], avis['id_contenu'], avis['id_emotion'])
    ecrire(requete, param)