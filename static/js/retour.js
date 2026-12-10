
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
//let fonct = idAnonyme();
//console.log(fonct);
let listeReco = document.getElementById("liste-recommandations");
listeReco.addEventListener("click", (event)=>{
    let utile = event.target.closest(".bouton-utile");
    let pasUtile = event.target.closest(".bouton-pas-utile");
    if (utile == null && pasUtile == null){
        return;
    }
    if ( utile != null){
        console.log("utile");
    } else {
        console.log("pas utile");
    }
});