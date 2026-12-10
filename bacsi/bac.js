/* Outils communs des pages BAC SI (épreuve pratique) */
/* Valeurs d'exemple tirées au hasard pour chaque élève, gardées dans ce navigateur */
function tirage(nom,min,max,dec){var k='bac:'+location.pathname+':'+nom,v=null;try{v=localStorage.getItem(k)}catch(e){}
 if(v===null){v=(min+Math.random()*(max-min)).toFixed(dec);try{localStorage.setItem(k,v)}catch(e){}}return +v}
function nouveauTirage(){try{Object.keys(localStorage).forEach(function(k){if(k.indexOf('bac:'+location.pathname)===0)localStorage.removeItem(k)})}catch(e){}location.reload()}
function ecart(a,b){return Math.abs(a-b)/Math.abs(a)*100}
function v(id){return num($(id).value)}

/* Démarche de l'épreuve : triangle attendu / mesuré / simulé animé */
function triangle(id,unite){var svg=$(id),etape=0,txt=[
 "Le <b>cahier des charges</b> fixe la performance <b>attendue</b> : c'est la référence du constructeur.",
 "Sur le <b>système réel</b>, tu réalises un protocole de mesure : performance <b>mesurée</b>.",
 "Avec le <b>modèle multiphysique</b> (Matlab Simulink), tu obtiens la performance <b>simulée</b>.",
 "<b>ε1</b> compare l'attendu et le mesuré : le système réel respecte-t-il le cahier des charges ?",
 "<b>ε2</b> compare le mesuré et le simulé : le modèle est-il fidèle au réel ?",
 "<b>ε3</b> compare l'attendu et le simulé : le modèle prévoit-il le respect du cahier des charges ?",
 "Tu <b>conclus</b> : causes des écarts (mesure, modèle, hypothèses, usure…) et réponse à la problématique."];
 var N=[[320,40,'Attendu','cahier des charges','#a65411'],[110,230,'Mesuré','système réel','#1f7a3d'],[530,230,'Simulé','modèle Simulink','#5f2f9a']],
 A=[[0,1,'ε1'],[1,2,'ε2'],[0,2,'ε3']];
 function dess(){var s='<defs><filter id="ombre"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-opacity=".25"/></filter></defs>';
  A.forEach(function(a,i){var p=N[a[0]],q=N[a[1]],on=etape>=3+i,cur=etape===3+i;
   s+='<line x1="'+p[0]+'" y1="'+p[1]+'" x2="'+q[0]+'" y2="'+q[1]+'" stroke="'+(on?'#e8913a':'#dfe5ec')+'" stroke-width="'+(cur?7:4)+'" stroke-dasharray="'+(on?'0':'8 6')+'"/>';
   if(on)s+='<g filter="url(#ombre)"><circle cx="'+(p[0]+q[0])/2+'" cy="'+(p[1]+q[1])/2+'" r="22" fill="#fff" stroke="#e8913a" stroke-width="3"/><text x="'+(p[0]+q[0])/2+'" y="'+((p[1]+q[1])/2+6)+'" text-anchor="middle" font-weight="800" fill="#e8913a">'+a[2]+'</text></g>'});
  N.forEach(function(n,i){var on=etape>=i||etape>=3;s+='<g filter="url(#ombre)" opacity="'+(on?1:.35)+'"><rect x="'+(n[0]-85)+'" y="'+(n[1]-28)+'" width="170" height="56" rx="14" fill="'+n[4]+'"/><text x="'+n[0]+'" y="'+(n[1]-4)+'" text-anchor="middle" fill="#fff" font-weight="800" font-size="17">'+n[2]+'</text><text x="'+n[0]+'" y="'+(n[1]+16)+'" text-anchor="middle" fill="#fff" font-size="12">'+n[3]+'</text></g>'});
  if(etape===6)s+='<text x="320" y="160" text-anchor="middle" font-size="40">✅</text>';
  svg.innerHTML=s;$(id+'t').innerHTML=(etape+1)+' / 7 — '+txt[etape]}
 svg.setAttribute('viewBox','0 0 640 270');
 svg.insertAdjacentHTML('afterend','<div class="player"><button class="btn sec" id="'+id+'p">◀</button><button class="btn" id="'+id+'a">▶ Animer</button><button class="btn sec" id="'+id+'n">▶</button></div><div class="etxt" id="'+id+'t"></div>');
 var tm=null;$(id+'p').onclick=function(){etape=Math.max(0,etape-1);dess()};$(id+'n').onclick=function(){etape=Math.min(6,etape+1);dess()};
 $(id+'a').onclick=function(){clearInterval(tm);etape=0;dess();tm=setInterval(function(){if(etape>=6){clearInterval(tm);return}etape++;dess()},1800)};
 dess()}

/* Bloc « validation de la performance » : l'élève entre SES trois valeurs puis calcule les écarts */
function blocEcarts(id,grandeur,unite){var z=$(id);
 z.innerHTML='<p>Entre tes trois valeurs de '+grandeur+' (en '+unite+'), puis calcule les écarts relatifs en %. On prend la <b>première</b> grandeur citée comme référence : <span class="f">ε(a/b) = |a − b| ÷ a × 100</span></p>'+
 '<div class="calc">'+grandeur+' attendu(e) <input id="'+id+'A"> '+unite+' · mesuré(e) <input id="'+id+'M"> '+unite+' · simulé(e) <input id="'+id+'S"> '+unite+'<br>'+
 'ε1 (attendu/mesuré) = <input data-ans="='+id+'1" data-tol="0.15"> % · ε2 (mesuré/simulé) = <input data-ans="='+id+'2" data-tol="0.15"> % · ε3 (attendu/simulé) = <input data-ans="='+id+'3" data-tol="0.15"> % '+
 '<button class="btn chk" data-aide="Remplis d\'abord les trois valeurs. ε = |a − b| ÷ a × 100, arrondi au dixième.">Vérifier</button><span class="aide"></span></div>'+
 '<figure><svg id="'+id+'g" width="640" height="150" style="width:100%;height:auto"></svg><figcaption>Les trois valeurs côte à côte (mis à jour quand tu tapes)</figcaption></figure>';
 window[id+'1']=function(){return ecart(v(id+'A'),v(id+'M'))};window[id+'2']=function(){return ecart(v(id+'M'),v(id+'S'))};window[id+'3']=function(){return ecart(v(id+'A'),v(id+'S'))};
 function g(){var a=[['Attendu',v(id+'A'),'#a65411'],['Mesuré',v(id+'M'),'#1f7a3d'],['Simulé',v(id+'S'),'#5f2f9a']],mx=Math.max.apply(null,a.map(function(x){return isNaN(x[1])?0:Math.abs(x[1])}))||1,s='';
  a.forEach(function(x,i){var w=isNaN(x[1])?0:500*Math.abs(x[1])/mx;s+='<text x="8" y="'+(34+i*42)+'" font-size="13" fill="#1d2733">'+x[0]+'</text><rect x="80" y="'+(18+i*42)+'" height="24" rx="6" width="'+w+'" fill="'+x[2]+'" style="transition:width .4s"/><text x="'+(86+w)+'" y="'+(35+i*42)+'" font-size="13" font-weight="700" fill="'+x[2]+'">'+(isNaN(x[1])?'':fr(x[1],2)+' '+unite)+'</text>'});
  $(id+'g').setAttribute('viewBox','0 0 640 150');$(id+'g').innerHTML=s}
 z.addEventListener('input',g);g()}

/* Chronomètre réutilisable */
function Chrono(cb){var t0=0,acc=0,run=false,raf;function tick(){if(run){cb(acc+(performance.now()-t0)/1000);raf=requestAnimationFrame(tick)}}
 return {start:function(){if(run)return;run=true;t0=performance.now();tick()},stop:function(){if(!run)return;run=false;acc+=(performance.now()-t0)/1000;cb(acc)},raz:function(){run=false;acc=0;cb(0)},get:function(){return run?acc+(performance.now()-t0)/1000:acc},on:function(){return run}}}

/* Multimètre dessiné en SVG */
function multimetre(x,y,val,unite,nom,coul){return '<g transform="translate('+x+','+y+')"><rect width="120" height="150" rx="14" fill="'+(coul||'#f2c230')+'" stroke="#333" stroke-width="2"/><rect x="12" y="12" width="96" height="40" rx="4" fill="#cfe0b8" stroke="#333"/><text x="102" y="42" text-anchor="end" font-family="Consolas,monospace" font-size="22" font-weight="700" fill="#1a2a05">'+val+'</text><text x="60" y="70" text-anchor="middle" font-size="12" font-weight="700">'+unite+'</text><circle cx="60" cy="102" r="22" fill="#444"/><line x1="60" y1="102" x2="60" y2="84" stroke="#fff" stroke-width="4"/><text x="60" y="142" text-anchor="middle" font-size="12" font-weight="700">'+nom+'</text></g>'}
