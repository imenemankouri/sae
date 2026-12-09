poids_par_emotion = {
    "stressé":    {"calme": 5, "relaxant": 4, "motivant": 2},
    "triste":     {"joyeux": 5, "positif": 4, "calme": 2},
    "fatigué":    {"énergique": 4, "positif": 3, "relaxant": 3},
    "démotivé":   {"motivant": 5, "positif": 4, "énergique": 3},
    "en colère":  {"calme": 5, "relaxant": 4, "rassurant": 3},
    "surexcité":  {"calme": 5, "relaxant": 4, "rassurant": 2}
}

poids_par_activite = {
    "réviser":          {"concentration": 5, "calme": 4, "motivant": 3},
    "coder":            {"concentration": 5, "calme": 3, "énergique": 2},
    "passer un examen": {"calme": 5, "rassurant": 4, "motivant": 2},
    "faire une pause":  {"calme": 3, "relaxant": 5, "motivant": 1}
}

contenus = [
    {"id": 1, "titre": "Musique douce", "type": "audio",
     "tags": ["calme", "relaxant"], "avis": []},
    {"id": 2, "titre": "Vidéo de motivation", "type": "video",
     "tags": ["motivant", "positif"], "avis": []},
    {"id": 3, "titre": "Image de paysage", "type": "image",
     "tags": ["calme", "nature"], "avis": []},
    {"id": 4, "titre": "Texte de relaxation", "type": "texte",
     "tags": ["relaxant", "calme"], "avis": []},
    {"id": 5, "titre": "Vidéo de sport", "type": "video",
     "tags": ["énergique", "motivant"], "avis": []},
    {"id": 6, "titre": "Podcast apaisant", "type": "audio",
     "tags": ["relaxant"], "avis": []},
    {"id": 7, "titre": "Conseils de respiration", "type": "texte",
     "tags": ["calme"], "avis": []},
    {"id": 8, "titre": "Podcast de motivation", "type": "audio",
     "tags": ["motivant"], "avis": []},
    {"id": 9, "titre": "Texte positif", "type": "texte",
     "tags": ["motivant"], "avis": []},
    {"id": 10, "titre": "Playlist de concentration", "type": "audio",
     "tags": ["concentration", "calme"], "avis": []},
    {"id": 11, "titre": "Vidéo drôle d'animaux", "type": "video",
     "tags": ["joyeux", "positif"], "avis": []},
    {"id": 12, "titre": "Citation d'encouragement", "type": "texte",
     "tags": ["motivant", "rassurant"], "avis": []},
    {"id": 13, "titre": "Séance d'étirements", "type": "video",
     "tags": ["relaxant", "énergique"], "avis": []},
    {"id": 14, "titre": "Photo de lever de soleil", "type": "image",
     "tags": ["positif", "calme"], "avis": []},
    {"id": 15, "titre": "Musique énergique", "type": "audio",
     "tags": ["énergique", "joyeux"], "avis": []},
    {"id": 16, "titre": "Conseils pour l'examen", "type": "texte",
     "tags": ["rassurant", "calme"], "avis": []},
    {"id": 17, "titre": "Méditation guidée", "type": "audio",
     "tags": ["relaxant", "rassurant"], "avis": []}
]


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

if __name__ == "__main__":
    emotion_choisie = "stressé"
    activite_choisie = "faire une pause"
    types_autorises = ["audio", "texte"]

    contenus_deja_vus = []

    for contenu in contenus:
        if contenu["id"] == 1:
            contenu["avis"] = [("stressé", "utile")]
        elif contenu["id"] == 4:
            contenu["avis"] = [("stressé", "pas_utile")]
        elif contenu["id"] == 6:
            contenu["avis"] = [("triste", "utile")]

    print("CHOIX DE L'ETUDIANT")
    print("Emotion :", emotion_choisie)
    print("Activite :", activite_choisie)
    print("Medias autorises :", types_autorises)

    resultats = calculer_scores(
        emotion_choisie,
        activite_choisie,
        types_autorises
    )

    musique = next(c for c in resultats if c["id"] == 1)
    texte = next(c for c in resultats if c["id"] == 4)
    podcast = next(c for c in resultats if c["id"] == 6)

    assert musique["score"] == 19
    assert texte["score"] == 15
    assert podcast["score"] == 9

    contenus_positifs = [c for c in resultats if c["score"] > 0]
    types_disponibles = {c["type"] for c in contenus_positifs}

    numero = 0

    while True:
        recommandations = selectionner_recommandations(
            resultats,
            contenus_deja_vus
        )

        if recommandations == []:
            break

        numero += 1
        print("\nGENERATION", numero)

        for contenu in recommandations:
            print(
                contenu["titre"],
                "| Type :", contenu["type"],
                "| Score :", contenu["score"]
            )

        assert len(recommandations) <= 4

        assert all(c["type"] in types_autorises for c in recommandations)
        assert all(c["score"] > 0 for c in recommandations)

        assert all(c["id"] not in contenus_deja_vus for c in recommandations)

        scores = [c["score"] for c in recommandations]
        assert scores == sorted(scores, reverse=True)

        if numero == 1:
            types_obtenus = {c["type"] for c in recommandations}
            assert len(types_obtenus) >= 2 or len(types_disponibles) < 2

        contenus_deja_vus.extend(c["id"] for c in recommandations)

    assert sorted(contenus_deja_vus) == sorted(c["id"] for c in contenus_positifs)

    print("\nAucun nouveau contenu disponible.")

    assert calculer_scores("stressé", None, ["audio", "texte"]) != []
    assert calculer_scores("stressé", "faire une pause", ["audio"]) == []
    assert calculer_scores("inconnue", "coder", ["audio", "texte"]) == []

    print("\nTous les tests sont terminés !")
