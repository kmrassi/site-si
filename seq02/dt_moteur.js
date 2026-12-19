/* Moteur des devoirs types – Séquence 2 (chrono, seuil 90 %, correction, envoi des résultats) */
(function(){
const D=window.DEVOIR, CFG=window.DEVOIRS_CONFIG||{};
const $=id=>document.getElementById(id);
const KEY='seq02-devoir-'+D.id;
const SEUIL=0.9, SERIEUX_MIN=45;
let S=charger();
function charger(){try{return JSON.parse(localStorage.getItem(KEY))||null}catch(e){return null}}
function sauver(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
const esc=s=>String(s).replace(/[&<>"]/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m]));
const fmt=(x,n)=>{if(n===undefined)n=2;return(Math.round(x*Math.pow(10,n))/Math.pow(10,n)).toString().replace('.',',')};

/* ---------- correction codée ---------- */
function corr(){const b=atob(D.c),k=D.id+'-kmrassi';let u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i)^k.charCodeAt(i%k.length);return JSON.parse(new TextDecoder().decode(u))}

/* ---------- construction des questions ---------- */
const QS=[];
function construire(){const m=$('sujet');let h='';
  D.sections.forEach((s,si)=>{h+=`<section class="partie"><h2>${s.titre}</h2>`;if(s.intro)h+=`<div class="card">${s.intro}</div>`;
    (s.figs||[]).forEach((f,fi)=>{h+=`<figure class="fig"><canvas id="fig_${si}_${fi}" width="${f.w||900}" height="${f.h||380}"></canvas>${f.legende?`<figcaption>${f.legende}</figcaption>`:''}</figure>`});
    s.questions.forEach(q=>{QS.push(q);h+=`<div class="q" id="q_${q.id}"><div class="qt"><b>${q.id}.</b> ${q.q} <span class="pts">(${fmt(q.pts)} pt)</span></div>`;
      if(q.type==='qcm')h+=`<div class="qcm">${q.opts.map((o,i)=>`<label><input type="radio" name="r_${q.id}" value="${i}"> ${o}</label>`).join('')}</div>`;
      else if(q.type==='select')h+=`<select id="r_${q.id}"><option value="">Choisir…</option>${q.opts.map((o,i)=>`<option value="${i}">${o}</option>`).join('')}</select>`;
      else if(q.type==='num')h+=`<div class="num"><input type="text" inputmode="decimal" id="r_${q.id}" autocomplete="off"> <span>${q.unite||''}</span></div>`;
      h+=`<div class="corr" id="c_${q.id}"></div></div>`});
    h+='</section>'});
  m.innerHTML=h;
  D.sections.forEach((s,si)=>(s.figs||[]).forEach((f,fi)=>dessiner($(`fig_${si}_${fi}`),f)));
  QS.forEach(q=>{const els=q.type==='qcm'?document.querySelectorAll(`input[name="r_${q.id}"]`):[$('r_'+q.id)];
    els.forEach(e=>e.addEventListener(q.type==='num'?'input':'change',()=>{if(S.verrou)return;S.rep[q.id]=lire(q);sauver();progression()}))})}
function lire(q){if(q.type==='qcm'){const r=document.querySelector(`input[name="r_${q.id}"]:checked`);return r?+r.value:null}
  const v=$('r_'+q.id).value.trim();if(v==='')return null;return q.type==='select'?+v:v}
function remplir(){QS.forEach(q=>{const v=S.rep[q.id];if(v===undefined||v===null)return;
  if(q.type==='qcm'){const r=document.querySelector(`input[name="r_${q.id}"][value="${v}"]`);if(r)r.checked=true}else $('r_'+q.id).value=v})}
const repondu=q=>{const v=S.rep[q.id];return v!==undefined&&v!==null&&v!==''};
function taux(){return QS.filter(repondu).length/QS.length}

/* ---------- figures ---------- */
function dessiner(cv,f){const c=cv.getContext('2d'),W=cv.width,H=cv.height;c.clearRect(0,0,W,H);
  if(f.type==='graphe')return graphe(c,W,H,f);
  if(window.FIGURES&&window.FIGURES[f.type])window.FIGURES[f.type](c,W,H,f)}
function graphe(c,W,H,f){const L=70,R=W-30,T=30,B=H-55;const X=t=>L+(t-f.xmin)/(f.xmax-f.xmin)*(R-L),Y=v=>B-(v-f.ymin)/(f.ymax-f.ymin)*(B-T);
  c.font='14px Segoe UI, Arial';c.strokeStyle='#e3e8ef';c.lineWidth=1;
  for(let x=f.xmin;x<=f.xmax+1e-9;x+=f.xstep){c.beginPath();c.moveTo(X(x),T);c.lineTo(X(x),B);c.stroke()}
  for(let y=f.ymin;y<=f.ymax+1e-9;y+=f.ystep){c.beginPath();c.moveTo(L,Y(y));c.lineTo(R,Y(y));c.stroke()}
  c.strokeStyle='#1d2430';c.lineWidth=1.6;c.beginPath();c.moveTo(L,T-10);c.lineTo(L,B);c.lineTo(R+10,B);c.stroke();
  c.fillStyle='#1d2430';c.textAlign='center';for(let x=f.xmin;x<=f.xmax+1e-9;x+=f.xstep)c.fillText(fmt(x),X(x),B+20);
  c.textAlign='right';for(let y=f.ymin;y<=f.ymax+1e-9;y+=f.ystep)c.fillText(fmt(y),L-8,Y(y)+5);
  c.textAlign='center';c.fillText(f.xlabel,(L+R)/2,H-10);c.save();c.translate(18,(T+B)/2);c.rotate(-Math.PI/2);c.fillText(f.ylabel,0,0);c.restore();
  c.strokeStyle='#1f4e8c';c.lineWidth=3;c.beginPath();f.pts.forEach((p,i)=>i?c.lineTo(X(p[0]),Y(p[1])):c.moveTo(X(p[0]),Y(p[1])));c.stroke();
  c.fillStyle='#1f4e8c';f.pts.forEach(p=>{c.beginPath();c.arc(X(p[0]),Y(p[1]),4,0,7);c.fill()})}

/* ---------- chrono ---------- */
let tick=null,derniere=Date.now();
function restant(){return Math.max(0,D.duree-(Date.now()-S.debut)/1000)}
function hms(s){s=Math.ceil(s);const h=Math.floor(s/3600),m=Math.floor(s%3600/60),x=s%60;return h+' h '+String(m).padStart(2,'0')+' min '+String(x).padStart(2,'0')+' s'}
function boucle(){const now=Date.now();if(!document.hidden&&!S.rendu){S.actif+=(now-derniere)/1000;sauver()}derniere=now;
  const r=restant();$('chrono').textContent=S.rendu?'Devoir rendu':hms(r);$('chrono').classList.toggle('alerte',!S.rendu&&r<600);
  if(!S.rendu&&r<=0)rendre('temps écoulé')}
document.addEventListener('visibilitychange',()=>{derniere=Date.now()});

/* ---------- progression et rendu ---------- */
function progression(){const t=taux(),n=QS.filter(repondu).length;$('prog').style.width=(t*100)+'%';
  $('avance').textContent=`${n} / ${QS.length} réponses (${Math.round(t*100)} %)`;
  const b=$('btnRendre');
  if(S.verrou){b.disabled=true;b.textContent='Correction affichée';return}
  if(S.rendu){b.disabled=t<SEUIL;b.textContent=t<SEUIL?`Réponds à 90 % des questions pour voir la correction`:'Voir la correction';return}
  b.disabled=t<SEUIL;b.textContent=t<SEUIL?`Rendre (possible à partir de 90 % de réponses)`:'Rendre mon devoir et voir la correction'}
function noter(){const C=corr();let pts=0,max=0;const det={};
  QS.forEach(q=>{max+=q.pts;const k=C[q.id],v=S.rep[q.id];let ok=false;
    if(v!==undefined&&v!==null&&v!==''){if(q.type==='num'){const x=parseFloat(String(v).replace(',','.').replace(/\s/g,''));const tol=k.tol!==undefined?k.tol:Math.abs(k.val)*0.03;ok=!isNaN(x)&&Math.abs(x-k.val)<=tol}else ok=(+v===k.rep)}
    if(ok)pts+=q.pts;det[q.id]=ok});
  return{note:Math.round(pts/max*20*100)/100,det}}
function rendre(mode){if(S.rendu&&mode!=='correction')return;
  if(!S.rendu){const r=noter(),t=taux(),act=S.actif/60;
    S.rendu=true;S.fin=Date.now();S.resultat={devoir:D.titreCourt,nom:S.nom,prenom:S.prenom,classe:S.classe,tentative:S.tentative,
      debut:new Date(S.debut).toLocaleString('fr-FR'),fin:new Date(S.fin).toLocaleString('fr-FR'),
      duree_min:Math.round((S.fin-S.debut)/600)/100,temps_actif_min:Math.round(act*100)/100,
      repondu_pct:Math.round(t*1000)/10,nb_reponses:QS.filter(repondu).length,nb_questions:QS.length,note20:r.note,
      fin_par:mode,serieux:(t>=SEUIL&&act>=SERIEUX_MIN)?'Oui':'Non',jeton:CFG.jeton||''};
    S.envoye=false;sauver();envoyer()}
  if(taux()>=SEUIL){S.verrou=true;sauver();afficherCorrection()}
  else{$('msgFin').innerHTML=`<b>Le temps est écoulé : ton devoir a été rendu.</b> Tu as répondu à ${Math.round(taux()*100)} % des questions. La correction s'affichera quand tu auras répondu à au moins 90 % des questions (ces nouvelles réponses ne changent plus ta note).`;$('msgFin').style.display='block'}
  progression()}
function envoyer(){if(S.envoye||!S.resultat)return;const st=$('envoi');
  if(!CFG.url){st.textContent='⏳ Résultat gardé sur cet ordinateur : il sera envoyé automatiquement plus tard.';return}
  st.textContent='📨 Envoi du résultat au professeur…';
  fetch(CFG.url,{method:'POST',mode:'no-cors',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify(S.resultat)})
    .then(()=>{S.envoye=true;sauver();st.textContent='✅ Ton résultat a été envoyé au professeur.'})
    .catch(()=>{st.innerHTML='⚠️ Envoi impossible (pas de connexion ?). <button class="btn sec" id="reEnv">Réessayer</button>';$('reEnv').onclick=envoyer})}

/* ---------- correction ---------- */
function afficherCorrection(){const C=corr(),r=noter();
  QS.forEach(q=>{const k=C[q.id],ok=r.det[q.id],v=S.rep[q.id],d=$('c_'+q.id);
    let bonne=q.type==='num'?k.aff:q.opts[k.rep];
    d.className='corr '+(ok?'ok':'ko');
    d.innerHTML=`${ok?'✅ Juste':(v===undefined||v===null||v==='')?'⬜ Pas de réponse':'❌ Faux'} · <b>Réponse attendue :</b> ${bonne}<div class="exp">${k.exp}</div>`;
    $('q_'+q.id).classList.add(ok?'bon':'faux');
    if(q.type==='qcm')document.querySelectorAll(`input[name="r_${q.id}"]`).forEach(e=>e.disabled=true);else $('r_'+q.id).disabled=true});
  const R=S.resultat;$('bilan').innerHTML=`<h2>Ta note : ${fmt(R.note20)} / 20</h2>
    <p>Réponses données : <b>${R.repondu_pct.toString().replace('.',',')} %</b> · Temps de travail : <b>${Math.round(R.temps_actif_min)} min</b> · Fin : ${R.fin_par}</p>
    <p>Relis la correction de chaque question ci-dessous (vert = juste, rouge = à revoir).</p>
    <button class="btn sec" id="btnRecom">↺ Refaire ce devoir (nouvelle tentative)</button>`;
  $('bilan').style.display='block';$('msgFin').style.display='none';$('btnRecom').onclick=recommencer;
  window.scrollTo({top:0,behavior:'smooth'})}
function recommencer(){if(!confirm('Recommencer le devoir ? Tes réponses actuelles seront effacées et un nouveau chrono de 2 h démarrera.'))return;
  const n={nom:S.nom,prenom:S.prenom,classe:S.classe,tentative:(S.tentative||1)+1,debut:Date.now(),actif:0,rep:{},rendu:false,verrou:false};
  if(S.resultat&&!S.envoye)n.enAttente=S.resultat;S=n;sauver();location.reload()}

/* ---------- démarrage ---------- */
function demarrer(){const nom=$('iNom').value.trim(),pre=$('iPrenom').value.trim(),cl=$('iClasse').value.trim();
  if(!nom||!pre||!cl){$('errId').textContent='Remplis ton nom, ton prénom et ta classe.';return}
  S={nom:nom.toUpperCase(),prenom:pre,classe:cl,tentative:1,debut:Date.now(),actif:0,rep:{},rendu:false,verrou:false};sauver();lancer()}
function lancer(){$('accueil').style.display='none';$('epreuve').style.display='block';$('barre').style.display='flex';
  $('qui').textContent=`${S.prenom} ${S.nom} · ${S.classe}${S.tentative>1?' · tentative '+S.tentative:''}`;
  construire();remplir();progression();derniere=Date.now();
  if(S.enAttente&&CFG.url){fetch(CFG.url,{method:'POST',mode:'no-cors',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify(S.enAttente)}).then(()=>{delete S.enAttente;sauver()})}
  if(S.rendu){envoyer();if(S.verrou)afficherCorrection();else if(taux()<SEUIL)rendre('correction')}
  boucle();tick=setInterval(boucle,1000)}
$('btnRendre').onclick=()=>{if(taux()<SEUIL)return;if(!S.rendu){if(!confirm('Rendre ton devoir maintenant ? Tu ne pourras plus modifier tes réponses.'))return;rendre('rendu par l\'élève')}else rendre('correction')};
$('btnGo').onclick=demarrer;
if(S&&S.debut)lancer();else{$('accueil').style.display='block'}
})();
