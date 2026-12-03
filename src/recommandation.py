
# ==========================================
# 1. POIDS ASSOCIÉS AUX ÉMOTIONS ET AUX ACTIVITÉS
# ==========================================

poids_par_emotion = {
    "stressé": {
        "calme": 5,
        "relaxant": 4,
        "motivant": 2
    },

    "triste": {
        "joyeux": 5,
        "positif": 4,
        "calme": 2
    }
}

poids_par_activite = {
    "se détendre": {
        "calme": 3,
        "relaxant": 5,
        "motivant": 1
    },

    "faire du sport": {
        "énergique": 5,
        "motivant": 4,
        "joyeux": 2
    }
}



# ==========================================
# 2. LISTE DES CONTENUS DISPONIBLES
# ==========================================

contenus = [
    {
        "id": 1,
        "titre": "Musique douce",
        "type": "audio",
        "tags": ["calme", "relaxant"]
    },
    {
        "id": 2,
        "titre": "Vidéo de motivation",
        "type": "video",
        "tags": ["motivant", "positif"]
    },
    {
        "id": 3,
        "titre": "Image de paysage",
        "type": "image",
        "tags": ["calme", "nature"]
    },
    {
        "id": 4,
        "titre": "Texte de relaxation",
        "type": "texte",
        "tags": ["relaxant", "calme"]
    },
    {
        "id": 5,
        "titre": "Vidéo de sport",
        "type": "video",
        "tags": ["énergique", "motivant"]
    }
]

# ==========================================
# 3. FONCTION DE CALCUL DES SCORES
# ==========================================

# ==========================================
# 3. FONCTION DE CALCUL DES SCORES
# ==========================================

def calculer_scores(emotion, activite):

    # Récupérer les poids de l'émotion
    poids_emotion = poids_par_emotion.get(emotion.lower())

    # Récupérer les poids de l'activité
    poids_activite = poids_par_activite.get(activite.lower())

    # Vérifier que les deux choix existent
    if poids_emotion is None:
        print("Erreur : cette émotion n'est pas reconnue.")
        return []

    if poids_activite is None:
        print("Erreur : cette activité n'est pas reconnue.")
        return []

    resultats = []

    # Parcourir tous les contenus
    for contenu in contenus:

        score = 0

        # Comparer les tags du contenu avec les deux dictionnaires
        for tag in contenu["tags"]:

            score += poids_emotion.get(tag, 0)
            score += poids_activite.get(tag, 0)

        # Copier le contenu et ajouter son score
        contenu_avec_score = contenu.copy()
        contenu_avec_score["score"] = score

        resultats.append(contenu_avec_score)

    # Trier les contenus du meilleur score au plus faible
    resultats.sort(key=lambda c: c["score"], reverse=True)

    return resultats
# ==========================================
# 4. SÉLECTION DES RECOMMANDATIONS
# ==========================================
def selectionner_recommandations(resultats):
    # Vérifier qu'il existe des résultats
    if not resultats:
        return []

    recommandations = []

    # Garder tous les contenus ayant un score supérieur à 0
    for contenu in resultats:
        if contenu["score"] > 0:
            recommandations.append(contenu)

    # Vérifier qu'il y a au moins deux types de médias différents
    types = {contenu["type"] for contenu in recommandations}

    if len(types) < 2:
        print("Impossible de proposer deux types de médias différents.")
        return []

    return recommandations
# ==========================================
# 5. TEST DE L'ALGORITHME
# ==========================================

if __name__ == "__main__":

    emotion_choisie = "ferhegh"
    activite_choisie = "se détendre"

    resultats = calculer_scores(emotion_choisie, activite_choisie)

    recommandations = selectionner_recommandations(resultats)

    print("Émotion choisie :", emotion_choisie)
    print("Activité choisie :", activite_choisie)

    print("\nContenus recommandés :\n")

    if recommandations:
        for contenu in recommandations:
            print(
                contenu["titre"],
                "- Type :", contenu["type"],
                "- Score :", contenu["score"]
            )
    else:
        print("Aucune recommandation disponible.")
