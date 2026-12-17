// 1. Récupération des éléments HTML
const cartesEmotions=document.querySelectorAll(".carte-emotion");
// 2. Gestion des clics sur les émotions
let idEmotion = null;
window.MoodAligner= new Object();
cartesEmotions.forEach(parcourir);
function parcourir(carte){
    carte.addEventListener("click",function(){
        carte.classList.add("selected");
        cartesEmotions.forEach(function(autrecarte){
            if(autrecarte!==carte){
                autrecarte.classList.remove("selected");
            }
        })
        idEmotion = carte.getAttribute("data-id-emotion");
        window.MoodAligner.idEmotion=idEmotion;
    });
}
// 3. Gestion du bouton Continuer
const boutonContinuer=document.querySelector("#continuer");
boutonContinuer.addEventListener("click",function(){
    if(idEmotion!==null){
        document.getElementById("activites").scrollIntoView();
    }
    else{
        alert("Choisissez une émotion");
    }
});