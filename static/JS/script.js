window.addEventListener("scroll",function(){

const navbar=document.querySelector(".navbar");

if(window.scrollY>50){

navbar.style.background="rgba(0,0,0,.85)";

}else{

navbar.style.background="rgba(0,0,0,.5)";
}
});

const sections=document.querySelectorAll(
".hero-content,.content-box"
);

sections.forEach(function(section){

section.style.opacity="0";

section.style.transform="translateY(50px)";

section.style.transition=".8s";

window.addEventListener("scroll",function(){

if(section.getBoundingClientRect().top<window.innerHeight-100){

section.style.opacity="1";

section.style.transform="translateY(0)";
}
});
});