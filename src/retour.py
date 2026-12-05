# enregistrement utile / pas utile

#importer outils flask 
from flask import Blueprint, request, jsonify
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
    return jsonify(lecture_avis)


