# enregistrement utile / pas utile

#importer outils flask 
from flask import Blueprint, request, jsonify
bp = Blueprint("retour", __name__)

@bp.route("/api/avis", methods=["POST"])
def lecture_json():
    lecture_avis = request.get_json()
    return jsonify(lecture_avis)
