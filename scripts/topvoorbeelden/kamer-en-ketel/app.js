(function(){
var T=JSON.parse(document.getElementById('t').textContent),P=T.punten,B=T.beeld,$=function(s,o){return(o||document).querySelector(s)},$$=function(s,o){return[].slice.call((o||document).querySelectorAll(s))};
var huis=$('.huis'),toneel=$('.toneel'),cv=$('canvas'),cx=cv.getContext('2d'),punten=$('.punten'),art=$$('.huis article'),stil=matchMedia('(prefers-reduced-motion:reduce)').matches;
var N=71,beeld=new Array(N),klaar=new Array(N),klein=Math.min(innerWidth,innerHeight)<700&&innerWidth<900,kl=huis.dataset.kleuren.split(',').map(function(h){return[1,3,5].map(function(i){return parseInt(h.substr(i,2),16)})});
var gekozen={},W=0,H=0,cur=-1,doel=0,nu=0,vraag=0;
/* beelden laden: eerst de standen, dan grof naar fijn */
function laad(i){if(beeld[i])return beeld[i].p;var im=new Image();im.decoding='async';beeld[i]=im;return im.p=new Promise(function(r){im.onload=function(){(im.decode?im.decode():Promise.resolve()).catch(function(){}).then(function(){klaar[i]=im;if(Math.abs(i-nu)<6)teken(true);r()})};im.onerror=r;im.src=B+(klein?'k':'g')+('00'+i).slice(-3)+'.webp'})}
function rij(l){return l.reduce(function(p,i){return p.then(function(){return laad(i)})},Promise.resolve())}
laad(0).then(function(){return Promise.all([10,20,30].map(laad))}).then(function(){var a=[[],[],[]],i;for(i=40;i<N;i+=10)laad(i);for(i=0;i<N;i++){if(i%10===0)continue;a[i%5===0?0:i%2?2:1].push(i)}var q=a[0].concat(a[1],a[2]),n=6;function w(){var i=q.shift();if(i!=null)laad(i).then(w)}while(n--)w()});
function maat(){var d=Math.min(devicePixelRatio||1,klein?2:1.75);W=toneel.clientWidth;H=toneel.clientHeight;cv.width=W*d;cv.height=H*d;cx.setTransform(d,0,0,d,0,0);teken(true)}
/* waar het beeld valt: breed vult het scherm, smal houdt het huis in het bovenste deel */
function vak(){var a=1.6,smal=W/H<1.05,h,w,x,y;if(!smal){w=Math.max(W,H*a);h=w/a;x=(W-w)/2;if(w>W)x=Math.max(W-w,Math.min(0,W*.66-w*.66));y=(H-h)/2}else{h=H*.66;w=h*a;if(w*.5<W){w=W*2;h=w/a}x=W*.5-w*.64;y=0}return{x:x,y:y,w:w,h:h}}
function teken(dwing){var f=Math.round(nu),i,k;if(f===cur&&!dwing)return;for(k=0;k<N;k++){if(klaar[f-k]){i=f-k;break}if(klaar[f+k]){i=f+k;break}}if(i==null)return;cur=f;var v=vak();cx.clearRect(0,0,W,H);cx.drawImage(klaar[i],v.x,v.y,v.w,v.h);if(v.h<H-1){var g=cx.createLinearGradient(0,v.h*.8,0,v.h);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'#000');cx.globalCompositeOperation='destination-out';cx.fillStyle=g;cx.fillRect(0,v.h*.8,W,v.h*.2+2);cx.globalCompositeOperation='source-over'}punt(f,v)}
var pk=Object.keys(P[0]),kn={};pk.forEach(function(k){var b=document.createElement('button');b.type='button';b.className='pt '+T.kleur[k];b.innerHTML='<i></i><span>'+T.naam[k]+'</span>';b.setAttribute('aria-label',T.naam[k]);b.onclick=function(){if(b.dataset.st==='1')wissel(k);else document.getElementById(k).scrollIntoView({behavior:stil?'auto':'smooth',block:'center'})};punten.appendChild(b);kn[k]=b});
function punt(f,v){var s=Math.round(f/10),d=Math.abs(f-s*10),alle=(f<5||f>65);pk.forEach(function(k){var b=kn[k],p=P[f][k],zie=(alle||(art[s]&&art[s].dataset.k===k&&d<4));b.dataset.st=alle?'0':'1';b.classList.toggle('zie',zie);b.tabIndex=zie?0:-1;b.style.transform='translate('+(v.x+p[0]*v.w)+'px,'+(v.y+p[1]*v.h)+'px)'})}
function kleur(f){var a=Math.min(kl.length-2,Math.floor(f/10)),t=Math.min(1,Math.max(0,f/10-a)),c=kl[a].map(function(x,i){return Math.round(x+(kl[a+1][i]-x)*t)});huis.style.setProperty('--lucht','rgb('+c+')');document.body.classList.toggle('los',huis.getBoundingClientRect().bottom<70);document.body.classList.toggle('nacht',f>54.5&&huis.getBoundingClientRect().bottom>70)}
function meet(){var m=innerHeight/2,i,c=art.map(function(a){var r=a.getBoundingClientRect();return r.top+r.height/2});if(m<=c[0])doel=0;else if(m>=c[c.length-1])doel=70;else for(i=0;i<c.length-1;i++)if(m>=c[i]&&m<c[i+1]){var t=(m-c[i])/(c[i+1]-c[i]);t=Math.min(1,Math.max(0,(t-.2)/.6));doel=i*10+t*10;break}}
function lus(){vraag=0;nu+=(doel-nu)*(stil?1:.2);if(Math.abs(doel-nu)<.04)nu=doel;teken();kleur(nu);if(nu!==doel)plan()}
function plan(){if(!vraag)vraag=requestAnimationFrame(lus)}
addEventListener('scroll',function(){meet();plan();buis();kleur(nu)},{passive:true});addEventListener('resize',function(){maat();meet();plan()});
$('.p0 .knop').onclick=function(e){e.preventDefault();$('#warmtepomp').scrollIntoView({behavior:stil?'auto':'smooth',block:'center'})};
/* kiezen */
art.forEach(function(a){var k=a.dataset.k;if(!k)return;var b=document.createElement('button');b.type='button';b.className='voeg '+a.dataset.kl;b.dataset.k=k;b.onclick=function(){wissel(k)};a.firstElementChild.appendChild(b)});
var chips=$('.chips'),mand=$('.mandje'),alles=pk.concat(['storing']);alles.forEach(function(k){var l=document.createElement('label');l.innerHTML='<input type="checkbox" value="'+k+'"><span>'+T.naam[k]+'</span>';l.className=T.kleur[k]||'rood';l.firstChild.onchange=function(){wissel(k,this.checked)};chips.appendChild(l)});
function wissel(k,aan){gekozen[k]=aan==null?!gekozen[k]:aan;toon()}
function toon(){var l=alles.filter(function(k){return gekozen[k]});$$('.voeg').forEach(function(b){var a=!!gekozen[b.dataset.k];b.setAttribute('aria-pressed',a);b.textContent=a?T.staat:T.voeg});$$('.chips input').forEach(function(i){i.checked=!!gekozen[i.value]});pk.forEach(function(k){kn[k].classList.toggle('aan',!!gekozen[k])});mand.hidden=!l.length;mand.innerHTML='<b>'+l.length+'</b> '+T.mand;var t=$('.tel');t.hidden=!l.length;t.textContent=l.length}
toon();
$('.storing button').onclick=function(){wissel('storing',true);$('#aanvraag').scrollIntoView({behavior:stil?'auto':'smooth'})};
var jr=$('#jaar'),uit=$('output');jr.oninput=function(){uit.textContent=jr.value;jr.style.setProperty('--v',(jr.value-1900)/126)};jr.oninput();
if('IntersectionObserver'in window)new IntersectionObserver(function(e){document.body.classList.toggle('bij-form',e[0].isIntersecting)},{rootMargin:'-10% 0px -20% 0px'}).observe($('#aanvraag'));
var form=$('form'),brief=$('.brief'),fout=$('.fout');
form.onsubmit=function(e){e.preventDefault();var l=alles.filter(function(k){return gekozen[k]}),n=form.naam.value.trim(),m=form.mail.value.trim();
var f=!l.length?T.f1:!n?T.f2:!/^\S+@\S+\.\S+$/.test(m)?T.f3:'';fout.hidden=!f;fout.textContent=f;if(f)return;
var r=[[T.van,n+' ('+m+')'],[T.nodig,l.map(function(k){return T.naam[k]}).join(', ')],[T.woning,form.huis.value+', '+jr.value]];if(form.extra.value.trim())r.push([T.extra,form.extra.value.trim()]);
var d=$('.mail');d.textContent='';var h=document.createElement('p');h.className='ond';h.textContent=T.ond.replace('%',l.map(function(k){return T.naam[k].toLowerCase()}).join(', '));d.appendChild(h);r.forEach(function(x){var p=document.createElement('p'),b=document.createElement('b');b.textContent=x[0];p.appendChild(b);p.appendChild(document.createTextNode(x[1]));d.appendChild(p)});
form.hidden=true;brief.hidden=false;brief.focus({preventScroll:true});$('#aanvraag').scrollIntoView({behavior:stil?'auto':'smooth'})};
$('.brief .link').onclick=function(){brief.hidden=true;form.hidden=false};
/* leiding die volloopt */
var vol=$('.vol'),bu=$('.buis');function buis(){var r=bu.getBoundingClientRect(),t=Math.min(1,Math.max(0,(innerHeight*.92-r.top)/(innerHeight*.62)));vol.style.strokeDashoffset=stil?0:1-t}
maat();meet();nu=doel;teken(true);kleur(nu);buis();
})();
