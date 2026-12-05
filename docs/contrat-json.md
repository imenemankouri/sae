# Format des données JSON

Kenza, 05/12/2026. Ce que la page et le serveur s'envoient, pour que nos parties marchent ensemble.

## Règles

- Les noms des champs sont les noms des colonnes de la base : `id_emotion`, `id_activite`, `id_contenu`, `id_anonyme`, `titre`, `type`, `url`, `source`, `texte`, `utile`.
- `type` vaut toujours `"texte"`, `"image"`, `"audio"` ou `"video"` (minuscules, sans accent).
- En cas d'erreur le serveur renvoie `{ "erreur": "message" }`.

## Routes

| Route | Qui | Envoi | Réponse |
|---|---|---|---|
| `GET /api/emotions` | Kenza (app.py) | rien | `{ "emotions": [ { "id_emotion": 1, "emotion": "Stresse" } ] }` |
| `GET /api/activites` | Kenza (app.py) | rien | `{ "activites": [ { "id_activite": 1, "activite": "Reviser" } ] }` |
| `GET /api/test-bdd` | Kenza (app.py) | rien | `{ "ok": true, "emotions": 6, "contenus": 22 }` |
| `POST /api/recommandation` | Lynda | voir plus bas | voir plus bas |
| `POST /api/avis` | Amel | `{ "id_contenu": 21, "id_emotion": 1, "id_anonyme": "abc123", "utile": true }` | `{ "ok": true }` |
| `GET /api/favoris?id_anonyme=abc123` | Mélissa | rien | `{ "contenus": [ ... ] }` (même forme que la recommandation) |

### Recommandation

Envoi :

```json
{ "id_emotion": 1, "id_activite": 2, "types": ["audio", "texte"], "deja_vus": [21] }
```

- `id_activite` peut valoir `null` si l'utilisateur n'en a pas choisi.
- `types` : les types cochés dans les préférences (US7).
- `deja_vus` : les contenus déjà affichés, pour le bouton « autre proposition » (US6).

Réponse (au moins 2 types différents) :

```json
{
  "contenus": [
    { "id_contenu": 21, "titre": "Calm music", "type": "audio", "url": "static/media/calm-music.mp3", "texte": null, "source": "Pixabay", "score": 17 },
    { "id_contenu": 7, "titre": "Faire une pause", "type": "texte", "url": null, "texte": "Faire une pause fait aussi partie du travail.", "source": "Equipe MoodAligner", "score": 12 }
  ]
}
```

## Côté JavaScript

- **resultats.js (Lynda)** appelle `/api/recommandation`, puis `afficherContenus(donnees.contenus, idEmotion)`.
- **lecteurs.js (Kenza)** : `afficherContenus(contenus, idEmotion)` crée une carte par contenu dans `#liste-recommandations`. Chaque carte a `data-id-contenu` et `data-id-emotion`.
- **retour.js (Amel)** écoute les clics sur les boutons et lit ces deux infos sur la carte :

```js
document.getElementById("liste-recommandations").addEventListener("click", function (e) {
  const bouton = e.target.closest(".bouton-utile, .bouton-pas-utile");
  if (!bouton) return;
  const carte = bouton.closest(".carte-recommandation");
  const utile = bouton.classList.contains("bouton-utile");
  // envoyer carte.dataset.idContenu, carte.dataset.idEmotion et utile à /api/avis
});
```

À ajouter dans index.html avant `</body>` :

```html
<script src="{{ url_for('static', filename='js/preferences.js') }}"></script>
<script src="{{ url_for('static', filename='js/lecteurs.js') }}"></script>
<script src="{{ url_for('static', filename='js/retour.js') }}"></script>
<script src="{{ url_for('static', filename='js/resultats.js') }}"></script>
<script src="{{ url_for('static', filename='js/emotion.js') }}"></script>
```

## À régler ensemble

1. Les émotions ne sont pas les mêmes dans index.html, dans la base et dans la US1.
2. Les tables Activite, Rechercher et Correspondre sont vides, l'algorithme ne peut pas encore utiliser la vraie base.
3. Les fichiers JS ne sont pas encore inclus dans index.html.
