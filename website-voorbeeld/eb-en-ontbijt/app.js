(function(){
var T=JSON.parse(document.getElementById('t').textContent),$=function(s,o){return(o||document).querySelector(s)},$$=function(s,o){return[].slice.call((o||document).querySelectorAll(s))},stil=matchMedia('(prefers-reduced-motion:reduce)').matches,en=document.documentElement.lang==='en',loc=en?'en-US':'nl-NL';
/* de nacht: 13 beelden, vloeiend in elkaar over */
var N=13,B=[],cv=$('canvas'),cx=cv.getContext('2d'),vakje=$('.toneel'),klok=$('.klok'),art=$$('.nacht article'),W,H,nu=0,doel=0,bezig=0,laatst='',klein=innerWidth<800,U=[[0,900],[1,1300],[2,1630],[3,1965]];
function laad(i){var m=new Image();m.decoding='async';m.onload=function(){(m.decode?m.decode():Promise.resolve()).catch(function(){}).then(function(){B[i]=m;laatst='';teken()})};m.src=T.beeld+(klein?'k':'n')+('0'+i).slice(-2)+'.webp'}
laad(0);setTimeout(function(){[4,8,12,2,6,10,1,3,5,7,9,11].forEach(laad)},300);
function maat(){var d=Math.min(devicePixelRatio||1,klein?2:1.6);W=vakje.clientWidth;H=vakje.clientHeight;cv.width=W*d;cv.height=H*d;cx.setTransform(d,0,0,d,0,0);laatst='';teken()}
function zet(m,a){var w=Math.max(W,H*1.6),h=w/1.6,x=(W-w)*(W/H<1?.62:.5);cx.globalAlpha=a;cx.drawImage(m,x,(H-h)*.6,w,h)}
function dicht(i,s){for(;i>=0&&i<N;i+=s)if(B[i])return i;return-1}
function teken(){var f=nu*4,a=dicht(Math.floor(f),-1),b=dicht(Math.floor(f)+1,1);if(a<0)a=b;if(a<0)return;if(b<0)b=a;var t=b===a?0:Math.min(1,Math.max(0,(f-a)/(b-a))),k=a+'.'+b+'.'+t.toFixed(3);if(k===laatst)return;laatst=k;zet(B[a],1);if(t>0)zet(B[b],t);cx.globalAlpha=1;
var i=nu>=2?2:nu>=1?1:0,m=U[i][1]+(U[i+1][1]-U[i][1])*(nu-i);m=Math.round(m/5)*5%1440;klok.textContent=('0'+Math.floor(m/60)).slice(-2)+':'+('0'+m%60).slice(-2);document.body.classList.toggle('licht',nu<.86||nu>2.62)}
function meet(){var m=innerHeight*.5,c=art.map(function(a){var r=a.getBoundingClientRect();return r.top+r.height/2}),i,v=[0,.18,1,2,3];if(m<=c[0])doel=0;else if(m>=c[4])doel=3;else for(i=0;i<4;i++)if(m>=c[i]&&m<c[i+1]){var t=(m-c[i])/(c[i+1]-c[i]);t=Math.min(1,Math.max(0,(t-.12)/.76));doel=v[i]+(v[i+1]-v[i])*t}document.body.classList.toggle('los',$('.nacht').getBoundingClientRect().bottom<76)}
function lus(){bezig=0;nu+=(doel-nu)*(stil?1:.14);if(Math.abs(doel-nu)<.003)nu=doel;teken();if(nu!==doel)plan()}function plan(){if(!bezig)bezig=requestAnimationFrame(lus)}
addEventListener('scroll',function(){meet();plan()},{passive:true});addEventListener('resize',function(){maat();meet();plan()});
/* boeken */
var K=T.kamers,dagms=864e5,van=new Date();van.setHours(12,0,0,0);van=new Date(+van+dagms);var S={k:'vloed',a:null,b:null,m:new Date(van.getFullYear(),van.getMonth(),1,12),x:{}};
function hash(s){var h=2166136261;for(var i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)}h^=h>>>13;h=Math.imul(h,1540483477);return((h^h>>>15)>>>0)/4294967296}
function plus(d,n){var e=new Date(d);e.setDate(e.getDate()+n);return e}function sl(d){return d.getFullYear()+'-'+d.getMonth()+'-'+d.getDate()}
function vol(d,k){var w=Math.floor(+d/dagms/3);return hash(k+w)<(d.getDay()>4?.36:.2)}
function eur(n){return(loc==='en-US'?'$':'€ ')+n.toLocaleString(loc)}
function prijs(d,k){return K[k].p+(d.getDay()===5||d.getDay()===6?20:0)}
function nachten(){var l=[],d=S.a;if(!S.a||!S.b)return l;while(+d<+S.b-1000){l.push(d);d=plus(d,1)}return l}
function eerste(k){for(var i=3;i<60;i++){var a=plus(van,i);if(a.getDay()===5||i>20)if(!vol(a,k)&&!vol(plus(a,1),k))return[a,plus(a,2)]}return[plus(van,3),plus(van,5)]}
var st=eerste('vloed');S.a=st[0];S.b=st[1];S.m=new Date(S.a.getFullYear(),S.a.getMonth(),1,12);
var kz=$('.kies');Object.keys(K).forEach(function(k){var l=document.createElement('label');l.innerHTML='<input type="radio" name="kamer" value="'+k+'"><img src="'+T.beeld+k+'-800.webp" width="800" height="500" loading="lazy" decoding="async" alt=""><span><b>'+K[k].n+'</b><small>'+T.vanaf+' '+eur(K[k].p)+'</small></span>';l.firstChild.onchange=function(){kamer(k)};kz.appendChild(l)});
$$('.kamer').forEach(function(a){var b=$('button',a),k=b.dataset.kamer;$('.prijs',a).innerHTML=T.vanaf+' <b>'+eur(K[k].p)+'</b> '+T.pernacht;b.onclick=function(){kamer(k);$('#boeken').scrollIntoView({behavior:stil?'auto':'smooth'})}});
function kamer(k){S.k=k;if(nachten().some(function(d){return vol(d,k)})){S.a=null;S.b=null;S.weg=true}toon()}
$$('.zoek button').forEach(function(b){b.onclick=function(){$('.kal').scrollIntoView({behavior:stil?'auto':'smooth',block:'center'})}});
function klik(d){S.weg=false;if(!S.a||S.b||+d<=+S.a){S.a=d;S.b=null}else{S.b=d;if(nachten().some(function(n){return vol(n,S.k)})){S.a=vol(d,S.k)?null:d;S.b=null}}toon(sl(d))}
function maand(m){var s=document.createElement('div');s.className='maand';var h=document.createElement('p');h.className='mn';h.textContent=m.toLocaleDateString(loc,{month:'long',year:'numeric'});s.appendChild(h);var g=document.createElement('div');g.className='g';for(var i=0;i<7;i++){var w=document.createElement('span');w.textContent=new Date(2024,0,1+i,12).toLocaleDateString(loc,{weekday:'short'}).slice(0,2);g.appendChild(w)}
var e=(m.getDay()+6)%7,n=new Date(m.getFullYear(),m.getMonth()+1,0).getDate();for(i=1;i<=n;i++){var d=new Date(m.getFullYear(),m.getMonth(),i,12),b=document.createElement('button');b.type='button';b.textContent=i;b.dataset.d=sl(d);if(i===1)b.style.gridColumnStart=e+1;var v=vol(d,S.k),uitkan=S.a&&!S.b&&+d>+S.a&&!vol(plus(d,-1),S.k),weg=+d<+van-1000||(v&&!uitkan);b.disabled=weg;b.setAttribute('aria-label',d.toLocaleDateString(loc,{weekday:'long',day:'numeric',month:'long'})+(v?', '+T.bezet:''));if(S.a&&sl(d)===sl(S.a))b.className='begin'+(S.b?' heeft':'');else if(S.b&&sl(d)===sl(S.b))b.className='eind';else if(S.a&&S.b&&+d>+S.a&&+d<+S.b)b.className='in';b.setAttribute('aria-pressed',!!b.className);(function(d){b.onclick=function(){klik(d)}})(d);g.appendChild(b)}s.appendChild(g);return s}
function kort(d){return d?d.toLocaleDateString(loc,{weekday:'short',day:'numeric',month:'short'}).replace(/[.,]/g,''):T.kiesdag}
function toon(focus){$$('.kies input').forEach(function(i){i.checked=i.value===S.k});var M=$('.maanden');M.textContent='';M.appendChild(maand(S.m));M.appendChild(maand(new Date(S.m.getFullYear(),S.m.getMonth()+1,1,12)));$('.kal-kop p').textContent=S.m.toLocaleDateString(loc,{month:'long',year:'numeric'});$('.vorige').disabled=S.m<=van;if(focus){var f=$('[data-d="'+focus+'"]');if(f)f.focus({preventScroll:true})}
$('.zoek [data-w=in] b').textContent=kort(S.a);$('.zoek [data-w=uit] b').textContent=kort(S.b);var n=nachten(),dl=$('.som dl'),tot=0;dl.textContent='';$('.hint').innerHTML=S.weg?T.weg.replace('%',K[S.k].n):!S.a?T.h1:!S.b?T.h2:'<b>'+K[S.k].n+'</b> '+kort(S.a)+' '+T.tot+' '+kort(S.b);
function r(a,b){var d=document.createElement('div');d.innerHTML='<dt>'+a+'</dt><dd>'+eur(b)+'</dd>';dl.appendChild(d);tot+=b}
if(n.length){var g={};n.forEach(function(d){var p=prijs(d,S.k);g[p]=(g[p]||0)+1});Object.keys(g).forEach(function(p){r(g[p]+' '+(g[p]===1?T.nacht:T.nachten)+' × '+eur(+p),g[p]*p)});if(S.x.fiets)r(T.fiets,24);if(S.x.laat)r(T.laat,25)}
$('.som').classList.toggle('klaar',!!n.length);$('.totaal b').textContent=n.length?eur(tot):'';S.tot=tot;S.n=n.length}
$('.vorige').onclick=function(){S.m=new Date(S.m.getFullYear(),S.m.getMonth()-1,1,12);toon()};$('.volgende').onclick=function(){S.m=new Date(S.m.getFullYear(),S.m.getMonth()+1,1,12);toon()};
$$('.som [type=checkbox]').forEach(function(c){c.onchange=function(){S.x[c.value]=c.checked;toon()}});
var f=$('.wie'),fout=$('.fout'),lab=$('.label');f.onsubmit=function(e){e.preventDefault();var n=f.naam.value.trim(),m=f.mail.value.trim(),x=!S.n?T.f0:!n?T.f1:!/^\S+@\S+\.\S+$/.test(m)?T.f2:'';fout.hidden=!x;fout.textContent=x;if(x)return;var h=$('.hanger');h.textContent='';[[K[S.k].n,'kn'],[n,'wie-n'],[kort(S.a)+' '+T.tot+' '+kort(S.b)+', '+S.n+' '+(S.n===1?T.nacht:T.nachten),''],[[S.x.fiets&&T.fiets,S.x.laat&&T.laat].filter(Boolean).join(', '),''],[m,''],[eur(S.tot),'bedrag']].forEach(function(r){if(!r[0])return;var p=document.createElement('p');p.textContent=r[0];p.className=r[1];h.appendChild(p)});$('.som').hidden=true;lab.hidden=false;lab.focus({preventScroll:true});lab.scrollIntoView({behavior:stil?'auto':'smooth',block:'center'})};
$('.label .link').onclick=function(){lab.hidden=true;$('.som').hidden=false;$('.kal').scrollIntoView({behavior:stil?'auto':'smooth',block:'center'})};
maat();meet();nu=doel;teken();toon();
})();
