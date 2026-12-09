/* Outils partagés des pages PY TRACKER : vérifications, graphiques, sauvegarde */
var $=function(id){return document.getElementById(id)};
function num(s){return parseFloat(String(s).replace(',','.').replace(/\s/g,''))}
function fr(x,d){return Number(x).toFixed(d===undefined?2:d).replace('.',',')}

/* Vérification : .calc (inputs data-ans/data-tol, selects data-ans) + bouton .chk data-aide */
function verifie(zone){var ok=true;
 zone.querySelectorAll('input[data-ans]').forEach(function(i){var a=i.dataset.ans,g;
  if(a.charAt(0)==='='){a=window[a.slice(1)]?window[a.slice(1)]():NaN}
  var v=num(i.value),t=i.dataset.tol?num(i.dataset.tol):Math.abs(num(a))*0.03+1e-9;
  g=!isNaN(v)&&Math.abs(v-num(a))<=t;i.classList.toggle('bon',g);i.classList.toggle('faux',!g);if(!g)ok=false});
 zone.querySelectorAll('select[data-ans]').forEach(function(s){var g=s.value===s.dataset.ans;s.classList.toggle('bon',g);s.classList.toggle('faux',!g);if(!g)ok=false});
 return ok}
document.addEventListener('click',function(e){var b=e.target.closest('.chk');if(!b)return;
 var z=b.closest('.calc,.qs,.blocs-zone')||b.parentNode,ok=verifie(z),a=z.querySelector('.aide');
 if(a){a.className='aide'+(ok?' ok':'');a.textContent=ok?'✓ Bravo !':'💡 '+(b.dataset.aide||'Regarde les cases en rouge.')}
 progression()});

/* Barre de progression des vérifications réussies */
function progression(){var p=$('progres');if(!p)return;var all=document.querySelectorAll('.chk').length,ok=document.querySelectorAll('.aide.ok').length;
 p.querySelector('div').style.width=(all?100*ok/all:0)+'%';var t=$('progtxt');if(t)t.textContent=ok+' / '+all+' vérifications réussies'}

/* Sauvegarde automatique des réponses écrites (dans ce navigateur) */
document.addEventListener('DOMContentLoaded',function(){var k='pt:'+location.pathname+':';
 document.querySelectorAll('textarea').forEach(function(t,i){t.value=localStorage.getItem(k+i)||'';t.addEventListener('input',function(){localStorage.setItem(k+i,t.value)})});
 document.querySelectorAll('.check input[type=checkbox]').forEach(function(c,i){c.checked=localStorage.getItem(k+'c'+i)==='1';c.addEventListener('change',function(){localStorage.setItem(k+'c'+i,c.checked?'1':'0')})});
 progression()});

/* Petit traceur de courbes en SVG : series=[{d:[[x,y],...],c:'#color',l:'label'}] */
function trace(svg,o){var W=o.w||640,H=o.h||230,L=48,R=W-12,T=12,B=H-30,
 X=function(x){return L+(R-L)*(x-o.x0)/(o.x1-o.x0)},Y=function(y){return B-(B-T)*(y-o.y0)/(o.y1-o.y0)},s='';
 s+='<rect x="0" y="0" width="'+W+'" height="'+H+'" fill="#fff"/>';
 (o.xt||[]).forEach(function(x){s+='<line x1="'+X(x)+'" x2="'+X(x)+'" y1="'+T+'" y2="'+B+'" stroke="#eef2f6"/><text x="'+X(x)+'" y="'+(B+15)+'" font-size="11" text-anchor="middle" fill="#6b7785">'+String(x).replace('.',',')+'</text>'});
 (o.yt||[]).forEach(function(y){s+='<line x1="'+L+'" x2="'+R+'" y1="'+Y(y)+'" y2="'+Y(y)+'" stroke="#eef2f6"/><text x="'+(L-6)+'" y="'+(Y(y)+4)+'" font-size="11" text-anchor="end" fill="#6b7785">'+String(y).replace('.',',')+'</text>'});
 s+='<line x1="'+L+'" x2="'+R+'" y1="'+B+'" y2="'+B+'" stroke="#1d2733"/><line x1="'+L+'" x2="'+L+'" y1="'+T+'" y2="'+B+'" stroke="#1d2733"/>';
 s+='<text x="'+R+'" y="'+(H-2)+'" font-size="11" text-anchor="end" fill="#1d2733">'+(o.xl||'')+'</text><text x="'+(L+4)+'" y="'+(T+10)+'" font-size="11" fill="#1d2733">'+(o.yl||'')+'</text>';
 (o.zones||[]).forEach(function(z){s+='<rect x="'+X(z.x0)+'" y="'+Y(z.y1)+'" width="'+(X(z.x1)-X(z.x0))+'" height="'+(Y(z.y0)-Y(z.y1))+'" fill="'+z.c+'" opacity=".18"/>'});
 (o.hl||[]).forEach(function(h){s+='<line x1="'+L+'" x2="'+R+'" y1="'+Y(h.y)+'" y2="'+Y(h.y)+'" stroke="'+h.c+'" stroke-dasharray="6 4" stroke-width="1.5"/><text x="'+(R-4)+'" y="'+(Y(h.y)-4)+'" font-size="11" text-anchor="end" fill="'+h.c+'">'+h.l+'</text>'});
 (o.series||[]).forEach(function(se){var p='';se.d.forEach(function(q,i){var yy=Math.max(o.y0,Math.min(o.y1,q[1]));p+=(i?'L':'M')+X(q[0]).toFixed(1)+','+Y(yy).toFixed(1)});
  s+='<path d="'+p+'" fill="none" stroke="'+se.c+'" stroke-width="'+(se.w||2.4)+'"'+(se.dash?' stroke-dasharray="5 4"':'')+'/>'});
 (o.pts||[]).forEach(function(q){s+='<circle cx="'+X(q[0])+'" cy="'+Y(q[1])+'" r="'+(q[3]||6)+'" fill="'+(q[2]||'#e8913a')+'" stroke="#fff" stroke-width="2"/>'});
 svg.setAttribute('viewBox','0 0 '+W+' '+H);svg.innerHTML=s}

/* Modèle du motoréducteur (valeurs d'exemple, modifiables dans chaque page) */
var MOT={R:6,L:0.002,k:0.0068,J:1.2e-6,f:2e-7,Cs:0.0006,U:12};
/* simule le moteur : u(t) fonction de la tension, blocage(t) booléen ; renvoie t, i, w */
function simuleMoteur(o){var p=Object.assign({},MOT,o.p||{}),dt=o.dt||1e-4,i=0,w=0,res={t:[],i:[],w:[]},n=Math.round(o.tmax/dt),ech=Math.max(1,Math.round((o.pas||0.005)/dt));
 for(var k=0;k<=n;k++){var t=k*dt,u=o.u(t),bl=o.blocage&&o.blocage(t);
  i+=dt*(u-p.R*i-p.k*w)/p.L;
  if(bl){w=0}else{var cm=p.k*i,cr=p.f*w+(Math.abs(w)>1e-3?Math.sign(w)*p.Cs:(Math.abs(cm)<p.Cs?cm:Math.sign(cm)*p.Cs))+(o.cr?o.cr(t):0);w+=dt*(cm-cr)/p.J}
  if(k%ech===0){res.t.push(t);res.i.push(i);res.w.push(w)}}
 return res}
