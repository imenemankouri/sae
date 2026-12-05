# Contrat JSON de MoodAligner

Version 0.2 du 05/12/2026, rédigée par Kenza (tâche 18). À valider par toute l'équipe.

## À quoi sert ce document

La page (JavaScript) et le serveur (Python, Flask) échangent des messages au format JSON. Ce document fixe :

1. les **adresses du serveur** (routes), ce qu'on leur envoie et ce qu'elles répondent ;
2. les **fonctions JavaScript** que chaque fichier fournit aux autres.

Tant que chacune respecte ce contrat, nos morceaux de code s'emboîtent, même s'ils sont écrits séparément.

## Règles communes

- Les noms de champs reprennent **exactement** les noms des colonnes de la base (creation.sql d'Amel) : `id_emotion`, `id_activite`, `id_contenu`, `id_anonyme`, `titre`, `type`, `url`, `source`, `texte`, `utile`.
- Les identifiants sont des nombres entiers, sauf `id_anonyme` qui est un texte.
- Le champ `type` d'un contenu vaut toujours une de ces quatre valeurs, en minuscules et sans accent : `"texte"`, `"image"`, `"audio"`, `"video"`.
- En cas d'erreur, le serveur répond avec un code HTTP d'erreur (400 demande incorrecte, 404 introuvable, 500 problème serveur) et ce message :

```json
{ "erreur": "Explication lisible de l'erreur" }
```

- Pour une nouvelle route : créer un `bp = Blueprint(...)` dans son fichier de `src/`, puis ajouter le nom du fichier dans la liste `MODULES_AVEC_ROUTES` de `app.py`.

## Partie 1 : les routes du serveur

| Route | Fichier serveur | Qui | Appelée par | US |
|---|---|---|---|---|
| `GET /api/emotions` | app.py | Kenza (fait) | emotion.js | US1 |
| `GET /api/activites` | app.py | Kenza (fait) | emotion.js | US2 |
| `GET /api/test-bdd` | app.py | Kenza (fait) | nous, pour tester | |
| `POST /api/recommandation` | src/recommandation.py | Lynda | resultats.js | US3, US6, US7 |
| `POST /api/avis` | src/retour.py | Amel | retour.js | US5 |
| `GET /api/favoris` | src/favoris.py | Mélissa | preferences.js | US8 |

### GET /api/emotions

Réponse :

```json
{
  "emotions": [
    { "id_emotion": 1, "emotion": "Stresse" },
    { "id_emotion": 2, "emotion": "Triste" }
  ]
}
```

### GET /api/activites

Réponse :

```json
{
  "activites": [
    { "id_activite": 1, "activite": "Reviser" },
    { "id_activite": 2, "activite": "Pause" }
  ]
}
```

### GET /api/test-bdd

Sert uniquement à vérifier que Python lit la base. Réponse :

```json
{ "ok": true, "lignes_par_table": { "Emotion": 6, "Contenus": 22, "Avis": 0 } }
```

### POST /api/recommandation (Lynda)

Envoyée quand l'utilisatrice clique sur « Voir mes recommandations », puis à chaque « autre proposition » (US6).

Requête :

```json
{
  "id_emotion": 1,
  "id_activite": 2,
  "types": ["audio", "image", "texte", "video"],
  "deja_vus": [21, 7]
}
```

| Champ | Obligatoire | Rôle |
|---|---|---|
| `id_emotion` | oui | l'émotion choisie (US1) |
| `id_activite` | non, `null` si pas choisie | l'activité choisie (US2) |
| `types` | oui, au moins 2 valeurs | les types de contenus acceptés (US7) |
| `deja_vus` | oui, `[]` au premier clic | les contenus déjà montrés, à écarter (US6) |

Réponse :

```json
{
  "contenus": [
    {
      "id_contenu": 21,
      "titre": "Calm music",
      "type": "audio",
      "url": "static/media/calm-music.mp3",
      "texte": null,
      "source": "Pixabay, auteur : andriih, licence Pixabay",
      "score": 17
    },
    {
      "id_contenu": 7,
      "titre": "Faire une pause",
      "type": "texte",
      "url": null,
      "texte": "Faire une pause fait aussi partie du travail.",
      "source": "Equipe MoodAligner",
      "score": 12
    }
  ]
}
```

Garanties : au moins 2 types différents dans `contenus`, aucun contenu de `deja_vus`. S'il ne reste pas assez de contenus : erreur 404 avec `{ "erreur": "Plus de contenus disponibles pour cette émotion" }`.

### POST /api/avis (Amel)

Envoyée au clic sur « Utile » ou « Pas utile » (US5).

Requête :

```json
{
  "id_contenu": 21,
  "id_emotion": 1,
  "id_anonyme": "3f2b8c1e-5d4a-4e7b-9c0d-1a2b3c4d5e6f",
  "utile": true
}
```

Réponse :

```json
{ "ok": true, "id_avis": 12 }
```

Pour l'enregistrement : `ecrire("INSERT INTO Avis (utile, id_anonyme, id_emotion, id_contenu) VALUES (%s, %s, %s, %s)", (...))` depuis `src/connexion.py`. La date est remplie toute seule par la base.

### GET /api/favoris (Mélissa)

Exemple : `GET /api/favoris?id_anonyme=3f2b8c1e-5d4a-4e7b-9c0d-1a2b3c4d5e6f`

Réponse : la même forme de contenu que la recommandation, sans `score`.

```json
{ "contenus": [ { "id_contenu": 21, "titre": "Calm music", "type": "audio", "url": "static/media/calm-music.mp3", "texte": null, "source": "..." } ] }
```

## Partie 2 : les fonctions JavaScript

Chaque fichier JS fournit des fonctions aux autres. Le parcours complet :

```
emotion.js         l'utilisatrice choisit une émotion et une activité
   │  demanderRecommandations(idEmotion, idActivite)
   ▼
resultats.js       envoie POST /api/recommandation
   │  afficherContenus(contenus, idEmotion)
   ▼
lecteurs.js        crée une carte par contenu (lecteur audio, vidéo, image, texte)
   │  chaque carte porte data-id-contenu et data-id-emotion
   ▼
retour.js          écoute les clics sur Utile / Pas utile et envoie POST /api/avis
```

| Fonction | Fichier | Qui | Ce qu'elle fait |
|---|---|---|---|
| `demanderRecommandations(idEmotion, idActivite)` | resultats.js | Lynda | Appelle `/api/recommandation`, retient les `id_contenu` reçus dans `deja_vus`, puis appelle `afficherContenus` |
| `afficherContenus(contenus, idEmotion)` | lecteurs.js | Kenza | Vide `#liste-recommandations` et crée une `article.carte-recommandation` par contenu, avec le bon lecteur selon `type` |
| `envoyerAvis(idContenu, idEmotion, utile)` | retour.js | Amel | Appelle `/api/avis` |
| `obtenirIdAnonyme()` | preferences.js | Mélissa | Renvoie l'identifiant anonyme gardé en localStorage (le crée à la première visite avec `crypto.randomUUID()`) |
| `lireTypesPreferes()` | preferences.js | Mélissa | Renvoie la liste des types cochés, par défaut `["texte", "image", "audio", "video"]` |

### Comment retour.js reçoit les clics de lecteurs.js

lecteurs.js n'appelle pas directement retour.js. Chaque carte créée par lecteurs.js porte deux attributs :

```html
<article class="carte-recommandation" data-id-contenu="21" data-id-emotion="1">
  ...
  <button type="button" class="bouton-utile">Utile</button>
  <button type="button" class="bouton-pas-utile">Pas utile</button>
</article>
```

retour.js écoute les clics une seule fois sur la liste entière, ce qui marche même pour les cartes créées plus tard :

```js
document.getElementById("liste-recommandations").addEventListener("click", (evenement) => {
  const bouton = evenement.target.closest(".bouton-utile, .bouton-pas-utile");
  if (!bouton) return;
  const carte = bouton.closest(".carte-recommandation");
  const utile = bouton.classList.contains("bouton-utile");
  envoyerAvis(Number(carte.dataset.idContenu), Number(carte.dataset.idEmotion), utile);
});
```

### Ordre des scripts dans index.html

Les fichiers JS ne sont pas encore inclus dans la page. À ajouter juste avant `</body>`, dans cet ordre (chaque fichier n'utilise que des fonctions des fichiers chargés avant lui, ou appelées après un clic) :

```html
<script src="{{ url_for('static', filename='js/preferences.js') }}"></script>
<script src="{{ url_for('static', filename='js/lecteurs.js') }}"></script>
<script src="{{ url_for('static', filename='js/retour.js') }}"></script>
<script src="{{ url_for('static', filename='js/resultats.js') }}"></script>
<script src="{{ url_for('static', filename='js/emotion.js') }}"></script>
```

## Points à régler en équipe

Constatés en testant app.py avec creation.sql (Amel) et donnees.sql (Mélissa, PR #7) :

1. **Les émotions ne sont pas les mêmes partout.** Les boutons de index.html (Stress, Joie, Tristesse, Colère, Enthousiasme, Amusement), la base (Stresse, Triste, Fatigue, Demotive, Enerve, Surexcite) et la US1 ne proposent pas la même liste. Il faut en choisir une. Le plus simple : emotion.js construit les boutons à partir de `/api/emotions`, comme ça la page suit toujours la base.
2. **Les tables Activite, Rechercher et Correspondre sont vides** (poids.sql est vide). Sans elles, l'algorithme ne peut pas calculer de score sur la vraie base. Les poids de recommandation.py sont pour l'instant écrits dans le code Python, avec des tags qui n'existent pas dans la base (relaxant, positif, nature, énergique).
3. **Les fichiers JS ne sont pas inclus dans index.html** (voir l'ordre ci-dessus).
