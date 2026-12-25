/* Bewijsblok home: voor/na-schuif + ervaringen (alleen echte, uit /ervaringen.json) */
(function(){
  document.querySelectorAll('[data-vn]').forEach(function(f){
    var r=f.querySelector('input[type=range]');if(!r)return;
    var set=function(){f.style.setProperty('--pos',r.value+'%')};
    r.addEventListener('input',set);set();
  });
  var box=document.getElementById('ervaringen');if(!box||!window.fetch)return;
  fetch(box.getAttribute('data-reviews'),{cache:'no-cache'}).then(function(x){return x.ok?x.json():null}).then(function(d){
    if(!d)return;
    var rv=(d.ervaringen||[]).filter(function(e){return e&&e.tekst&&e.naam&&e.bedrijf}),c=d.case,h='';
    var esc=function(t){var s=document.createElement('span');s.textContent=String(t||'');return s.innerHTML};
    if(c&&c.titel&&c.bedrijf){
      h+='<article class="bw-case"><p class="kicker">Eerste case</p><h3>'+esc(c.titel)+'</h3><p>'+esc(c.tekst)+'</p>'+
        (c.resultaat?'<p class="bw-res">'+esc(c.resultaat)+'</p>':'')+'<p class="bw-wie">'+esc(c.bedrijf)+(c.branche?' · '+esc(c.branche):'')+'</p>'+
        (c.link?'<a href="'+esc(c.link)+'">Lees de hele case →</a>':'')+'</article>';
    }
    if(rv.length){
      h+='<h3 class="bw-erv-kop">Wat klanten zeggen</h3><div class="bw-erv-rij">'+rv.map(function(e){
        return '<blockquote class="bw-quote"><p>'+esc(e.tekst)+'</p><footer>'+esc(e.naam)+', '+esc(e.bedrijf)+(e.datum?' · '+esc(e.datum):'')+'</footer></blockquote>';
      }).join('')+'</div>';
    }
    if(h){box.innerHTML=h;box.hidden=false;}
  }).catch(function(){});
})();
