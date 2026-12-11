from src.connexion import lire
from flask import Blueprint, request, jsonify

bp = Blueprint("recommandation", __name__)

# Récupération des poids depuis la base de données

poids_par_emotion = {}
poids_par_activite = {}

# Correspondance entre les noms de la BDD et ceux de l'algorithme
noms_emotions = {
    "Stresse": "stressé",
    "Triste": "triste",
    "Fatigue": "fatigué",
    "Demotive": "démotivé",
    "En colere": "en colère",
    "Surexcite": "surexcité"
}

noms_activites = {
    "Reviser": "réviser",
    "Coder": "coder",
    "Preparer un examen": "passer un examen",
    "Pause": "faire une pause"
}

# Poids des émotions
emotions = lire("SELECT id_emotion, emotion FROM Emotion")

for emotion in emotions:
    poids = lire("""
        SELECT Tag.tag, Rechercher.poids
        FROM Rechercher
        JOIN Tag ON Rechercher.id_tag = Tag.id_tag
        WHERE Rechercher.id_emotion = %s
    """, (emotion["id_emotion"],))

    nom = noms_emotions.get(emotion["emotion"], emotion["emotion"].lower())

    poids_par_emotion[nom] = {
        ligne["tag"]: ligne["poids"] for ligne in poids
    }

# Poids des activités
activites = lire("SELECT id_activite, activite FROM Activite")

for activite in activites:
    poids = lire("""
        SELECT Tag.tag, Correspondre.poids
        FROM Correspondre
        JOIN Tag ON Correspondre.id_tag = Tag.id_tag
        WHERE Correspondre.id_activite = %s
    """, (activite["id_activite"],))

    nom = noms_activites.get(activite["activite"],
                             activite["activite"].lower())

    poids_par_activite[nom] = {
        ligne["tag"]: ligne["poids"] for ligne in poids
    }


# Récupération des vrais contenus
contenus = lire("""
    SELECT c.id_contenu AS id, c.titre, c.type,
           c.url, c.texte, c.source, t.tag
    FROM Contenus c
    LEFT JOIN Posseder p ON c.id_contenu = p.id_contenu
    LEFT JOIN Tag t ON p.id_tag = t.id_tag
""")

# Regroupement des tags par contenu
contenus_bdd = {}

for ligne in contenus:
    identifiant = ligne["id"]

    if identifiant not in contenus_bdd:
        contenus_bdd[identifiant] = {
            "id": identifiant,
            "titre": ligne["titre"],
            "type": ligne["type"],
            "url": ligne["url"],
            "texte": ligne["texte"],
            "source": ligne["source"],
            "tags": [],
            "avis": []
        }

    if ligne["tag"] is not None:
        contenus_bdd[identifiant]["tags"].append(ligne["tag"])

contenus = list(contenus_bdd.values())


# Récupération des vrais avis
avis_bdd = lire("""
    SELECT Avis.id_contenu, Emotion.emotion, Avis.utile
    FROM Avis
    JOIN Emotion ON Avis.id_emotion = Emotion.id_emotion
""")

for avis in avis_bdd:
    identifiant = avis["id_contenu"]

    if identifiant in contenus_bdd:
        emotion = noms_emotions.get(
            avis["emotion"],
            avis["emotion"].lower()
        )

        valeur = "utile" if avis["utile"] == 1 else "pas_utile"

        contenus_bdd[identifiant]["avis"].append((emotion, valeur))

def calculer_scores(emotion, activite, types_autorises):
    if len(set(types_autorises)) < 2:
        print("Il faut autoriser au moins deux types de contenus.")
        return []

    poids_emotion = poids_par_emotion.get(emotion.lower())

    if poids_emotion is None:
        print("Cette émotion n'est pas reconnue.")
        return []

    if activite is None or activite == "":
        poids_activite = {}
    else:
        poids_activite = poids_par_activite.get(activite.lower())
        if poids_activite is None:
            print("Cette activité n'est pas reconnue.")
            return []

    resultats = []

    for contenu in contenus:
        if contenu["type"] not in types_autorises:
            continue

        score = 0

        for tag in contenu["tags"]:
            score += poids_emotion.get(tag, 0)
            score += poids_activite.get(tag, 0)

        avis_emotion = [valeur for (emo, valeur) in contenu["avis"]
                        if emo == emotion.lower()]
        score += (avis_emotion.count("utile")
                  - avis_emotion.count("pas_utile")) * 2

        contenu_avec_score = contenu.copy()
        contenu_avec_score["score"] = score

        resultats.append(contenu_avec_score)

    resultats.sort(key=lambda x: x["score"], reverse=True)

    return resultats


def selectionner_recommandations(resultats, contenus_deja_vus):

    resultats_disponibles = []

    for contenu in resultats:
        if contenu["id"] not in contenus_deja_vus and contenu["score"] > 0:
            resultats_disponibles.append(contenu)

    # On prend les 4 meilleurs scores
    recommandations = resultats_disponibles[:4]

    types = {c["type"] for c in recommandations}

    # On cherche un autre type si nécessaire
    if len(recommandations) >= 2 and len(types) < 2:
        for contenu in resultats_disponibles:
            if contenu["type"] not in types:
                recommandations[-1] = contenu
                break

    recommandations.sort(key=lambda x: x["score"], reverse=True)

    return recommandations
@bp.route("/api/recommandation", methods=["POST"])
def obtenir_recommandations():
    donnees = request.get_json()

    id_emotion = donnees.get("id_emotion")
    id_activite = donnees.get("id_activite")
    types = donnees.get("types", [])
    deja_vus = donnees.get("deja_vus", [])

    if not id_emotion:
        return jsonify({"erreur": "Aucune émotion sélectionnée"}), 400

    if not isinstance(types, list) or len(set(types)) < 2:
        return jsonify({"erreur": "Choisis au moins deux types de contenus"}), 400

    emotion_bdd = lire(
        "SELECT emotion FROM Emotion WHERE id_emotion = %s",
        (id_emotion,)
    )

    if not emotion_bdd:
        return jsonify({"erreur": "Émotion inconnue"}), 400

    emotion = noms_emotions.get(
        emotion_bdd[0]["emotion"],
        emotion_bdd[0]["emotion"].lower()
    )

    activite = ""

    if id_activite:
        activite_bdd = lire(
            "SELECT activite FROM Activite WHERE id_activite = %s",
            (id_activite,)
        )

        if not activite_bdd:
            return jsonify({"erreur": "Activité inconnue"}), 400

        activite = noms_activites.get(
            activite_bdd[0]["activite"],
            activite_bdd[0]["activite"].lower()
        )

    resultats = calculer_scores(emotion, activite, types)

    recommandations = selectionner_recommandations(
        resultats, deja_vus
    )

    if not recommandations:
        return jsonify({
            "erreur": "Plus de contenus disponibles pour cette émotion"
        }), 404

    return jsonify({
        "contenus": [
            {
                "id_contenu": contenu["id"],
                "titre": contenu["titre"],
                "type": contenu["type"],
                "url": contenu["url"],
                "texte": contenu["texte"],
                "source": contenu["source"],
                "score": contenu["score"]
            }
            for contenu in recommandations
        ]
    })
