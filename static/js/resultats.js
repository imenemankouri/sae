
// Contenus déjà consultés par l'utilisateur
let contenusDejaVus = [];

// États de sélection configurés par Imène et Mélissa
window.MoodAligner = window.MoodAligner || {};

async function chargerRecommandations() {
  const liste = document.getElementById("liste-recommandations");
  const message = document.getElementById("message-recommandations");

  const idEmotion = window.MoodAligner.idEmotion;
  const idActivite = window.MoodAligner.idActivite;

  if (!idEmotion) {
    message.textContent = "Choisis d'abord une émotion.";
    return;
  }

  message.textContent = "Chargement des recommandations...";

  try {
    const response = await fetch("/api/recommandation", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        id_emotion: idEmotion,
        id_activite: idActivite || null,
        types: obtenirTypesPreferes(),
        deja_vus: contenusDejaVus
      })
    });

    const data = await response.json();

    if (!response.ok) {
      message.textContent = data.erreur || "Aucun contenu disponible.";
      return;
    }

    afficherContenus(data.contenus, idEmotion);

    data.contenus.forEach(contenu => {
      contenusDejaVus.push(contenu.id_contenu);
    });

    message.textContent = "";
  } catch (err) {
    console.error("Erreur lors du chargement :", err);
    message.textContent = "Impossible de charger les recommandations.";
  }
}



window.addEventListener("DOMContentLoaded", () => {
  const btnVoir = document.getElementById("voir-recommandations");
  const liste = document.getElementById("liste-recommandations");

  if (!liste) {
    console.error("La liste des recommandations est introuvable.");
    return;
  }

  const message = document.createElement("p");
  message.id = "message-recommandations";
  liste.insertAdjacentElement("afterend", message);

  const btnAutre = document.createElement("button");
  btnAutre.type = "button";
  btnAutre.id = "autre-proposition";
  btnAutre.textContent = "Autre proposition";
  btnAutre.hidden = true;
  message.insertAdjacentElement("afterend", btnAutre);

  if (btnVoir) {
    btnVoir.addEventListener("click", async () => {
      contenusDejaVus = [];
      await chargerRecommandations();
      if (liste.children.length > 0) {
        btnAutre.hidden = false;
      }
    });
  }

  btnAutre.addEventListener("click", async () => {
    await chargerRecommandations();
  });
});
