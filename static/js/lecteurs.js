// Lecteurs de contenus (Kenza), US4 : lire les contenus dans l'application
//
// Ce fichier affiche les contenus recommandés dans la page, chacun avec le bon lecteur :
//   texte -> un paragraphe
//   image -> une image
//   audio -> un lecteur audio (lecture, pause, volume)
//   video -> un lecteur vidéo, ou un lecteur YouTube intégré si l'url est une vidéo YouTube
// Aucun contenu n'ouvre un autre onglet ou un autre site.
//
// Fonctions fournies aux autres fichiers (voir docs/contrat-json.md) :
//   afficherContenus(contenus, idEmotion)  -> appelée par resultats.js (Lynda)
//   creerLecteur(contenu)                  -> réutilisable pour les favoris (Mélissa)
//
// Chaque carte porte data-id-contenu et data-id-emotion :
// retour.js (Amel) les lit quand on clique sur « Utile » ou « Pas utile ».

const NOMS_DES_TYPES = {
  texte: "Texte",
  image: "Image",
  audio: "Musique",
  video: "Vidéo",
};


// Affiche la liste des contenus recommandés dans #liste-recommandations.
// contenus : la liste reçue de /api/recommandation (champ "contenus")
// idEmotion : l'émotion choisie, gardée sur chaque carte pour l'envoi des avis
function afficherContenus(contenus, idEmotion) {
  const liste = document.getElementById("liste-recommandations");
  liste.innerHTML = "";

  if (!contenus || contenus.length === 0) {
    const message = document.createElement("p");
    message.className = "aucun-contenu";
    message.textContent = "Aucun contenu à proposer pour le moment.";
    liste.appendChild(message);
    return;
  }

  for (const contenu of contenus) {
    liste.appendChild(creerCarte(contenu, idEmotion));
  }
}


// Crée une carte de recommandation, avec la même structure que dans index.html (Imène).
function creerCarte(contenu, idEmotion) {
  const carte = document.createElement("article");
  carte.className = "carte-recommandation";
  carte.dataset.idContenu = contenu.id_contenu;
  carte.dataset.idEmotion = idEmotion;
  carte.dataset.type = contenu.type;

  const type = document.createElement("span");
  type.className = "type-contenu";
  type.textContent = NOMS_DES_TYPES[contenu.type] || contenu.type;

  const titre = document.createElement("h3");
  titre.textContent = contenu.titre;

  const media = document.createElement("div");
  media.className = "contenu-media";
  media.appendChild(creerLecteur(contenu));

  carte.append(type, titre, media);

  if (contenu.source) {
    const source = document.createElement("small");
    source.className = "source-contenu";
    source.textContent = "Source : " + contenu.source;
    carte.appendChild(source);
  }

  carte.appendChild(creerBoutons());
  return carte;
}


// Crée le bon lecteur selon le type du contenu.
function creerLecteur(contenu) {
  switch (contenu.type) {
    case "texte":
      return creerTexte(contenu);
    case "image":
      return creerImage(contenu);
    case "audio":
      return creerAudio(contenu);
    case "video":
      return estYoutube(contenu.url) ? creerYoutube(contenu) : creerVideo(contenu);
    default:
      const inconnu = document.createElement("p");
      inconnu.textContent = "Type de contenu non pris en charge : " + contenu.type;
      return inconnu;
  }
}


function creerTexte(contenu) {
  const paragraphe = document.createElement("p");
  paragraphe.className = "texte-contenu";
  paragraphe.textContent = contenu.texte || "";
  return paragraphe;
}


function creerImage(contenu) {
  const image = document.createElement("img");
  image.src = adresseMedia(contenu.url);
  image.alt = contenu.titre;
  image.loading = "lazy";
  return image;
}


function creerAudio(contenu) {
  const audio = document.createElement("audio");
  audio.controls = true;            // boutons lecture, pause, volume
  audio.preload = "metadata";       // charge la durée sans télécharger tout le fichier
  audio.src = adresseMedia(contenu.url);
  audio.addEventListener("play", () => mettreLesAutresEnPause(audio));
  return audio;
}


function creerVideo(contenu) {
  const video = document.createElement("video");
  video.controls = true;
  video.preload = "metadata";
  video.playsInline = true;         // sur téléphone, lit la vidéo dans la page et non en plein écran
  video.src = adresseMedia(contenu.url);
  video.addEventListener("play", () => mettreLesAutresEnPause(video));
  return video;
}


// Vidéo YouTube : intégrée dans la page avec un iframe, sans quitter l'application.
function creerYoutube(contenu) {
  const cadre = document.createElement("iframe");
  cadre.src = "https://www.youtube-nocookie.com/embed/" + identifiantYoutube(contenu.url);
  cadre.title = contenu.titre;
  cadre.allow = "accelerometer; encrypted-media; gyroscope; picture-in-picture";
  cadre.allowFullscreen = true;
  cadre.loading = "lazy";
  return cadre;
}


// Les boutons d'action, avec les classes prévues dans index.html.
// Les clics sur « Utile » et « Pas utile » sont gérés par retour.js (Amel).
function creerBoutons() {
  const actions = document.createElement("div");
  actions.className = "action-recommandation";
  actions.append(
    creerBouton("bouton-utile", "Utile"),
    creerBouton("bouton-pas-utile", "Pas utile"),
    creerBouton("bouton-favoris", "Ajouter aux favoris")
  );
  return actions;
}


function creerBouton(classe, texte) {
  const bouton = document.createElement("button");
  bouton.type = "button";
  bouton.className = classe;
  const libelle = document.createElement("span");
  libelle.textContent = texte;
  bouton.appendChild(libelle);
  return bouton;
}


// ---------------------------------------------------------------
// Petites fonctions utilitaires
// ---------------------------------------------------------------

// Les url de la base sont écrites "static/media/chat.jpg".
// On ajoute un "/" devant pour que le chemin marche depuis n'importe quelle page.
function adresseMedia(url) {
  if (!url) return "";
  if (url.startsWith("http") || url.startsWith("/")) return url;
  return "/" + url;
}


function estYoutube(url) {
  return Boolean(url) && /(youtube\.com|youtu\.be)/.test(url);
}


// Accepte les formes youtube.com/watch?v=ID, youtu.be/ID et youtube.com/embed/ID.
function identifiantYoutube(url) {
  const resultat = url.match(/(?:v=|youtu\.be\/|embed\/)([\w-]{11})/);
  return resultat ? resultat[1] : "";
}


// Quand un son ou une vidéo démarre, on met les autres en pause
// pour ne jamais avoir deux médias qui jouent en même temps.
function mettreLesAutresEnPause(mediaQuiDemarre) {
  document.querySelectorAll("audio, video").forEach((media) => {
    if (media !== mediaQuiDemarre) media.pause();
  });
}
