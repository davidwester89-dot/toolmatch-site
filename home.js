/* Homepage: de sites rollen mee in hun laptop, laptops verderop gaan open als je ze ziet, voor/na veegt één keer open, de site gaat aan in stap 3 */
(function(){
  // het woord "Voor" verdwijnt als er te weinig van de oude site zichtbaar is
  var vn=document.querySelector("[data-vn]"),greep=vn&&vn.querySelector("input");
  function smal(){vn.classList.toggle("smal",greep.value/100*vn.offsetWidth<92)}
  if(vn){greep.addEventListener("input",smal);addEventListener("resize",smal);smal()}
  // "Bekijk hoe jouw site wordt" zet de cursor meteen in het invulveld bovenaan
  var veld=document.getElementById("hw-u");
  document.querySelectorAll('a[href="#voorbeeld"]').forEach(function(a){a.addEventListener("click",function(){setTimeout(function(){veld.focus({preventScroll:true})},500)})});
  if(matchMedia("(prefers-reduced-motion: reduce)").matches||!("IntersectionObserver" in window)){document.querySelectorAll(".st-3").forEach(function(e){e.classList.add("aan")});return}
  var zie=function(el,deel,doe){if(!el)return;var io=new IntersectionObserver(function(x){if(x[0].isIntersecting){io.disconnect();doe(el)}},{threshold:deel});io.observe(el)};

  // voorbeeldadressen typen zichzelf in het lege invulveld
  if(veld){var en=document.documentElement.lang==="en",adr=en?["yourbakery.com","yourclinic.com","yourhvac.com","yourbusiness.com"]:["jouwbakkerij.nl","jouwpraktijk.nl","jouwinstallateur.nl","jouwbedrijf.nl"],nr=0,pos=0,klok;
    var typ=function(){if(document.activeElement===veld||veld.value){veld.placeholder=adr[adr.length-1];return}pos++;veld.placeholder=adr[nr].slice(0,pos);if(pos<adr[nr].length)klok=setTimeout(typ,70);else if(nr<adr.length-1)klok=setTimeout(function(){nr++;pos=0;typ()},1900)};
    klok=setTimeout(typ,1600);veld.addEventListener("focus",function(){clearTimeout(klok);veld.placeholder=adr[adr.length-1]})}

  var rollen=document.querySelectorAll(".mac-rol"),bezig=false;
  function mee(){bezig=false;
    rollen.forEach(function(rol){var scherm=rol.closest(".mac-scherm"),r=scherm.getBoundingClientRect();
      if(r.bottom<-200||r.top>innerHeight+200)return;
      var weg=Math.max(0,Math.min(1,(innerHeight*.52-r.top)/(innerHeight*.52+r.height*.55)));
      rol.style.transform="translateY("+(-weg*(rol.offsetHeight-scherm.clientHeight+scherm.firstElementChild.offsetHeight)).toFixed(1)+"px)"})}
  if(rollen.length){addEventListener("scroll",function(){if(!bezig){bezig=true;requestAnimationFrame(mee)}},{passive:true});addEventListener("resize",mee)}
  document.querySelectorAll(".werk .toon").forEach(function(t){t.classList.add("wacht");zie(t,.3,function(){t.classList.remove("wacht")})});

  zie(document.querySelector("[data-vn] .bw-vn-in"),.55,function(v){
    var r=v.querySelector("input"),eind=+r.value,t0=null,stop=false;
    r.addEventListener("pointerdown",function(){stop=true});r.addEventListener("keydown",function(){stop=true});
    function zet(n){r.value=n;vn.style.setProperty("--pos",n+"%");smal()}
    zet(100);
    requestAnimationFrame(function stap(t){if(stop)return;if(t0===null)t0=t;var p=Math.min(1,Math.max(0,(t-t0-450)/1500)),e=p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;zet(100+(eind-100)*e);if(p<1)requestAnimationFrame(stap)});
  });
  document.querySelectorAll(".st-3").forEach(function(e){zie(e,.7,function(){e.classList.add("aan")})});
})();
