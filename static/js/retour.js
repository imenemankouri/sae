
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

let listeReco = document.getElementById("liste-recommandations");
listeReco.addEventListener("click", (event)=>{
    let utile = event.target.closest(".bouton-utile");
    let pasUtile = event.target.closest(".bouton-pas-utile");
    if (utile == null && pasUtile == null){
        return;
    }
    // appel de lectureCarte 
    let lire = lectureCarte(event.target);
    console.log(lire);
    if ( utile != null){
        console.log("utile");
    } else {
        console.log("pas utile");
    }
});

function lectureCarte(ele){
    let carte = ele.closest(".carte-recommandation");
    let idContenu = carte.dataset.idContenu;
    idContenu = Number(idContenu);
    let idEmotion = carte.dataset.idEmotion;
    idEmotion = Number(idEmotion);
    const id = {"id_contenu": idContenu,"id_emotion": idEmotion};
    return id;
    
}



