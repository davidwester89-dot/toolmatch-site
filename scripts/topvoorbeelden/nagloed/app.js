(function(){
var T=JSON.parse(document.getElementById('t').textContent),$=function(s,o){return(o||document).querySelector(s)},$$=function(s,o){return[].slice.call((o||document).querySelectorAll(s))},stil=matchMedia('(prefers-reduced-motion:reduce)').matches;
/* vonken boven de pan */
var cv=$('.vonken'),x=cv.getContext('2d'),W,H,V=[],kok=$('.kok'),zie=true;
function maat(){var d=Math.min(devicePixelRatio||1,2);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*d;cv.height=H*d;x.setTransform(d,0,0,d,0,0)}
function vonk(){var r=kok.getBoundingClientRect(),o=cv.getBoundingClientRect();return{x:r.left-o.left+r.width*(.40+Math.random()*.26),y:r.top-o.top+r.height*(.45+Math.random()*.12),vx:(Math.random()-.4)*.9,vy:-1.2-Math.random()*2.2,l:0,m:70+Math.random()*110,g:.8+Math.random()*2,f:Math.random()*6}}
function lus(){if(!zie)return;x.clearRect(0,0,W,H);if(V.length<70&&Math.random()<.65)V.push(vonk());V=V.filter(function(p){p.l++;p.x+=p.vx+Math.sin(p.l*.06+p.f)*.7;p.y+=p.vy;p.vy*=.995;var t=p.l/p.m;if(t>=1)return false;x.globalAlpha=Math.min(1,(1-t)*1.6);x.fillStyle=t<.35?'#ffb52e':t<.7?'#f0571d':'#8f1d10';x.beginPath();x.arc(p.x,p.y,p.g*(1-t*.6),0,7);x.fill();return true});requestAnimationFrame(lus)}
maat();addEventListener('resize',maat);if(!stil){new IntersectionObserver(function(e){var z=zie;zie=e[0].isIntersecting;if(zie&&!z)lus()}).observe(cv);lus();
addEventListener('scroll',function(){var y=scrollY;if(y<innerHeight*1.2)document.documentElement.style.setProperty('--y',y)},{passive:true})}
/* avond: de tijd die in beeld is gloeit */
if('IntersectionObserver'in window)$$('.avond li').forEach(function(l){new IntersectionObserver(function(e){l.classList.toggle('aan',e[0].isIntersecting)},{rootMargin:'-20% 0px -20% 0px'}).observe(l)});
/* reserveren */
var A=T.tafels,plan=$('.plan'),dagen=$('.dagen'),tijden=$('.tijden'),stand=$('.stand'),form=$('form'),fout=$('.fout'),bon=$('.bon'),S={dag:null,tijd:'19:00',n:2,tafel:null},loc=document.documentElement.lang==='en'?'en-US':'nl-NL';
function uur(t){return loc==='en-US'?(+t.slice(0,2)%12)+t.slice(2)+' pm':t}
var nu=new Date();nu.setHours(12,0,0,0);var D=[];for(var i=1;D.length<10;i++){var d=new Date(nu);d.setDate(d.getDate()+i);if(d.getDay()!==1&&d.getDay()!==2)D.push(d)}
function hash(s){var h=2166136261;for(var i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)}return(h>>>0)/4294967296}
function bezet(t){return hash(S.dag.toDateString()+S.tijd+t+'n')<.3}
function past(t){return A[t].s>=S.n&&A[t].s<=Math.max(S.n+2,4)}
D.forEach(function(d,i){var l=document.createElement('label');l.innerHTML='<input type="radio" name="dag"'+(i?'':' checked')+'><span><small>'+d.toLocaleDateString(loc,{weekday:'short'}).replace('.','')+'</small><b>'+d.getDate()+'</b><small>'+d.toLocaleDateString(loc,{month:'short'}).replace('.','')+'</small></span>';l.firstChild.onchange=function(){S.dag=d;kies(null)};dagen.appendChild(l)});S.dag=D[0];
['17:30','19:00','20:30','21:30'].forEach(function(t){var l=document.createElement('label');l.innerHTML='<input type="radio" name="tijd"'+(t===S.tijd?' checked':'')+'><span>'+uur(t)+'</span>';l.firstChild.onchange=function(){S.tijd=t;kies(null)};tijden.appendChild(l)});
var B={},L={};Object.keys(A).forEach(function(t){var a=A[t],b=document.createElement('button');b.type='button';b.className='t '+a.v;b.style.left=a.p[0]*100+'%';b.style.top=a.p[1]*100+'%';b.innerHTML='<span>'+t+'</span>';b.onclick=function(){kies(S.tafel===t?null:t,true)};plan.appendChild(b);B[t]=b});
function licht(t){if(L[t])return L[t];var i=new Image();i.className='licht';i.alt='';i.src=T.beeld+'t'+t+'.webp';plan.insertBefore(i,plan.querySelector('button'));L[t]=i;return i}
function kies(t,klik){S.tafel=t;Object.keys(L).forEach(function(k){L[k].classList.toggle('aan',k===t)});if(t){var i=licht(t);i.decode?i.decode().catch(function(){}).then(function(){i.offsetWidth;if(S.tafel===t)i.classList.add('aan')}):i.classList.add('aan')}toon();if(klik&&t&&innerWidth<900)stand.scrollIntoView({behavior:stil?'auto':'smooth',block:'start'})}
function dag(){return S.dag.toLocaleDateString(loc,{weekday:'long',day:'numeric',month:'long'})}
function toon(){$('.tel output').textContent=S.n;$$('.tel button').forEach(function(b){b.disabled=(b.dataset.d<0&&S.n<=1)||(b.dataset.d>0&&S.n>=8)});var vrij=0;Object.keys(A).forEach(function(t){var b=B[t],z=bezet(t),p=past(t),ok=!z&&p;if(ok)vrij++;b.disabled=!ok;b.classList.toggle('vrij',ok);b.classList.toggle('ja',S.tafel===t);b.setAttribute('aria-pressed',S.tafel===t);b.setAttribute('aria-label',T.tafel+' '+t+', '+A[t].s+' '+T.plekken+', '+(z?T.bezet:!p?T.maat:T.vrij)+', '+T.wat[t])});plan.classList.toggle('gekozen',!!S.tafel);form.hidden=!S.tafel;if(S.tafel){stand.innerHTML='<b>'+T.tafel+' '+S.tafel+'.</b> '+T.wat[S.tafel].charAt(0).toUpperCase()+T.wat[S.tafel].slice(1)+'.';form.querySelector('.knop').textContent=T.knop.replace('%t',S.tafel).replace('%n',S.n)}else stand.textContent=vrij?T.kies.replace('%',vrij).replace('%d',dag()):T.vol}
$$('.tel button').forEach(function(b){b.onclick=function(){S.n=Math.min(8,Math.max(1,S.n+ +b.dataset.d));kies(S.tafel&&past(S.tafel)?S.tafel:null)}});
form.onsubmit=function(e){e.preventDefault();var n=form.naam.value.trim(),m=form.mail.value.trim(),f=!n?T.f1:!/^\S+@\S+\.\S+$/.test(m)?T.f2:'';fout.hidden=!f;fout.textContent=f;if(f)return;var s=$('.strook');s.textContent='';[[uur(S.tijd),'tijd'],[n,'naam'],[dag(),''],[T.tafel+' '+S.tafel+', '+S.n+' '+(S.n===1?T.gast:T.gasten),''],[m,'']].forEach(function(r){var p=document.createElement('p');p.textContent=r[0];if(r[1])p.className=r[1];s.appendChild(p)});bon.hidden=false;$('.keuze').hidden=true;bon.focus({preventScroll:true});$('#tafel').scrollIntoView({behavior:stil?'auto':'smooth'})};
$('.bon .link').onclick=function(){bon.hidden=true;$('.keuze').hidden=false;kies(null)};
kies(null);
})();
