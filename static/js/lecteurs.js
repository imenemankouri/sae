// Affichage des contenus recommandés (Kenza) - US4
// afficherContenus() est appelée par resultats.js avec la liste reçue du serveur

function afficherContenus(contenus, idEmotion) {
  const liste = document.getElementById("liste-recommandations");
  liste.innerHTML = "";

  if (contenus.length === 0) {
    liste.textContent = "Aucun contenu à proposer pour le moment.";
    return;
  }

  for (const contenu of contenus) {
    liste.appendChild(creerCarte(contenu, idEmotion));
  }
}

function creerCarte(contenu, idEmotion) {
  const carte = document.createElement("article");
  carte.className = "carte-recommandation";
  // retour.js (Amel) lit ces deux infos quand on clique sur Utile / Pas utile
  carte.dataset.idContenu = contenu.id_contenu;
  carte.dataset.idEmotion = idEmotion;

  const type = document.createElement("span");
  type.className = "type-contenu";
  type.textContent = contenu.type;

  const titre = document.createElement("h3");
  titre.textContent = contenu.titre;

  const media = document.createElement("div");
  media.className = "contenu-media";
  media.appendChild(creerLecteur(contenu));

  const source = document.createElement("small");
  source.className = "source-contenu";
  if (contenu.source) {
    source.textContent = "Source : " + contenu.source;
  }

  const boutons = document.createElement("div");
  boutons.className = "action-recommandation";
  boutons.innerHTML =
    '<button type="button" class="bouton-utile">Utile</button>' +
    '<button type="button" class="bouton-pas-utile">Pas utile</button>' +
    '<button type="button" class="bouton-favoris">Ajouter aux favoris</button>';

  carte.append(type, titre, media, source, boutons);
  return carte;
}

// Choisit la bonne balise selon le type du contenu
function creerLecteur(contenu) {
  let element;

  if (contenu.type === "texte") {
    element = document.createElement("p");
    element.textContent = contenu.texte;
  } else if (contenu.type === "image") {
    element = document.createElement("img");
    element.src = "/" + contenu.url; // dans la base : "static/media/..."
    element.alt = contenu.titre;
  } else if (contenu.type === "audio") {
    element = document.createElement("audio");
    element.src = "/" + contenu.url;
    element.controls = true;
  } else if (contenu.url.includes("youtube")) {
    // vidéo YouTube : intégrée dans la page pour ne pas quitter l'appli
    element = document.createElement("iframe");
    element.src = contenu.url.replace("watch?v=", "embed/");
    element.allowFullscreen = true;
  } else {
    element = document.createElement("video");
    element.src = "/" + contenu.url;
    element.controls = true;
  }

  return element;
}
