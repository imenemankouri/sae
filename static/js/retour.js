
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