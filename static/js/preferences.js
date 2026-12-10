// Preferences : types de contenus choisis par l'utilisateur (Melissa) - US7

const TOUS_LES_TYPES = ["texte", "image", "audio", "video"];
const CLE_SAUVEGARDE = "moodaligner_types";

function obtenirTypesPreferes() {
  const cases = document.querySelectorAll(".case-type");
  if (cases.length === 0) {
    return TOUS_LES_TYPES.slice();
  }
  const types = [];
  for (const c of cases) {
    if (c.checked) {
      types.push(c.value);
    }
  }
  return types;
}

function sauvegarderTypes() {
  try {
    localStorage.setItem(CLE_SAUVEGARDE, JSON.stringify(obtenirTypesPreferes()));
  } catch (e) {
  }
}

function restaurerTypes() {
  let sauvegardes = TOUS_LES_TYPES;
  try {
    const texte = localStorage.getItem(CLE_SAUVEGARDE);
    if (texte) {
      const lus = JSON.parse(texte);
      if (Array.isArray(lus) && lus.length >= 2) {
        sauvegardes = lus;
      }
    }
  } catch (e) {
  }
  for (const c of document.querySelectorAll(".case-type")) {
    c.checked = sauvegardes.includes(c.value);
  }
}

function quandCaseChange(evenement) {
  const message = document.getElementById("message-types");
  if (obtenirTypesPreferes().length < 2) {
    evenement.target.checked = true;
    if (message) {
      message.textContent = "Garde au moins 2 types de contenus.";
    }
  } else if (message) {
    message.textContent = "";
  }
  sauvegarderTypes();
}

function initialiserPreferences() {
  restaurerTypes();
  for (const c of document.querySelectorAll(".case-type")) {
    c.addEventListener("change", quandCaseChange);
  }
}

initialiserPreferences();