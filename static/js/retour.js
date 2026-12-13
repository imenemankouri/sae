// Fonction qui récupère l'id du user dans le navigateur, ou bien le cree s'il n'existe pas
function idAnonyme(){
    let id = localStorage.getItem("id_anonyme");
    if (id == null){
        //on cree un identifiant 
        id = crypto.randomUUID();
        // le nouvel id va dans id_anonyme 
        localStorage.setItem("id_anonyme", id);
    }
    return id;

}
// On ecoute la liste et pas les boutons, car les cartes sont recréées à chaque nouvelle recommandation
let listeReco = document.getElementById("liste-recommandations");
listeReco.addEventListener("click", (event)=>{
    let utile = event.target.closest(".bouton-utile");
    let pasUtile = event.target.closest(".bouton-pas-utile");
    // si aucun bouton n'est cliqué on arrete
    if (utile == null && pasUtile == null){
        return;
    }
    // on récupère les id de la carte cliquée
    let lire = lectureCarte(event.target);
    let idAno = idAnonyme();
    lire.id_anonyme = idAno;
    if ( utile != null){
        // avis utile true 
        lire.utile = true;
    } else {
        // sinon false 
        lire.utile = false;
    }
    // envoi de l'avis au serveur
    envoyerAvis(lire, event.target);
});

// fonction qui lit et renvoie les ids de la carte cliquée
function lectureCarte(ele){
    let carte = ele.closest(".carte-recommandation");
    let idContenu = carte.dataset.idContenu;
    // on convertit l'id en int car dataset donne du texte et on a besoin d'entier pour retour.py
    idContenu = Number(idContenu);
    let idEmotion = carte.dataset.idEmotion;
    idEmotion = Number(idEmotion);
    const id = {"id_contenu": idContenu,"id_emotion": idEmotion};
    return id;
    
}

// Focntion qui envoie l'avis au serveur 
async function envoyerAvis(avis, clic){
    let bouton = clic.closest('.action-recommandation');
    try {
        let reponse = await fetch("/api/avis", {
        method : "POST",
        // pour que retour.py comprenne que c'st du JSON
        headers : {"Content-Type": "application/json"},
        // convertir objet en txt JSON pour l'envoyer
        body : JSON.stringify(avis),
    });
    if (reponse.ok){
        bouton.textContent = "Merci pour votre avis !"
    } else {
        let rep = await reponse.json();
        bouton.textContent = rep.erreur;
    }} catch(erreur){
        bouton.textContent = "Impossible d'envoyer l'avis."
    }
}

    
    

