/* Schémas des systèmes des devoirs types (dessins statiques) */
window.FIGURES=(function(){
const BL='#1f4e8c',RG='#d62828',VT='#2a9d4b',OR='#e07a00',NR='#1d2430';
function seg(c,a,b,col,w,dash){c.save();c.strokeStyle=col;c.lineWidth=w;c.lineCap='round';c.setLineDash(dash||[]);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();c.restore()}
function pivot(c,p){c.save();c.fillStyle='#fff';c.strokeStyle='#000';c.lineWidth=2;c.beginPath();c.arc(p[0],p[1],7,0,7);c.fill();c.stroke();c.restore()}
function bati(c,p,haut){const s=haut?-1:1;c.save();c.strokeStyle='#000';c.lineWidth=1.6;c.beginPath();c.moveTo(p[0],p[1]);c.lineTo(p[0]-13,p[1]+s*22);c.lineTo(p[0]+13,p[1]+s*22);c.closePath();c.stroke();
  c.beginPath();c.moveTo(p[0]-22,p[1]+s*22);c.lineTo(p[0]+22,p[1]+s*22);c.stroke();for(let k=-20;k<=14;k+=7){c.beginPath();c.moveTo(p[0]+k,p[1]+s*22);c.lineTo(p[0]+k+7,p[1]+s*31);c.stroke()}c.restore()}
function t(c,s,p,dx,dy,col,f){c.save();c.fillStyle=col||NR;c.font=f||'bold 16px Segoe UI, Arial';c.textAlign='center';c.textBaseline='middle';c.fillText(s,p[0]+(dx||0),p[1]+(dy||0));c.restore()}
function fleche(c,a,b,col){seg(c,a,b,col,2.5);const ang=Math.atan2(b[1]-a[1],b[0]-a[0]);c.save();c.fillStyle=col;c.beginPath();c.moveTo(b[0],b[1]);c.lineTo(b[0]-12*Math.cos(ang-0.4),b[1]-12*Math.sin(ang-0.4));c.lineTo(b[0]-12*Math.cos(ang+0.4),b[1]-12*Math.sin(ang+0.4));c.fill();c.restore()}
function hachures(c,x1,x2,y){c.save();c.strokeStyle='#555';c.lineWidth=2;c.beginPath();c.moveTo(x1,y);c.lineTo(x2,y);c.stroke();c.lineWidth=1;for(let x=x1;x<x2;x+=12){c.beginPath();c.moveTo(x,y);c.lineTo(x+10,y-10);c.stroke()}c.restore()}

return{
/* Volet battant VOLTEC, vue de dessus */
voltec(c,W,H){hachures(c,60,840,70);t(c,'0 : mur',[700,45],0,0,NR,'15px Segoe UI, Arial');
  const B=[150,78],ang=38*Math.PI/180,u=[Math.cos(ang),Math.sin(ang)],Lv=560;const E=[B[0]+Lv*u[0],B[1]+Lv*u[1]];
  // volet
  c.save();c.fillStyle='rgba(31,78,140,.12)';c.strokeStyle=BL;c.lineWidth=3;const n=[-u[1],u[0]];c.beginPath();
  c.moveTo(B[0],B[1]);c.lineTo(E[0],E[1]);c.lineTo(E[0]+16*n[0],E[1]+16*n[1]);c.lineTo(B[0]+16*n[0],B[1]+16*n[1]);c.closePath();c.fill();c.stroke();c.restore();
  // rail
  const r1=[B[0]+120*u[0]-6*n[0],B[1]+120*u[1]-6*n[1]],r2=[B[0]+330*u[0]-6*n[0],B[1]+330*u[1]-6*n[1]];seg(c,r1,r2,'#777',7);t(c,'rail',[r2[0]+20,r2[1]-22],0,0,'#555','italic 14px Segoe UI, Arial');
  // bras
  const A=[330,90];const L=[B[0]+250*u[0]-6*n[0],B[1]+250*u[1]-6*n[1]];const coude=[A[0]+20,A[1]+95];
  seg(c,A,coude,OR,7);seg(c,coude,L,OR,7);bati(c,[A[0],A[1]-2],true);bati(c,[B[0],B[1]-2],true);pivot(c,A);pivot(c,B);
  c.save();c.fillStyle=OR;c.beginPath();c.arc(L[0],L[1],7,0,7);c.fill();c.restore();
  t(c,'A',A,24,-4);t(c,'B',B,-22,6);t(c,'L',L,-4,24);t(c,'2 : bras',coude,60,0,OR);t(c,'3 : volet',[B[0]+470*u[0],B[1]+470*u[1]],30,-28,BL);
  [[160,'K1'],[380,'K2'],[530,'K3']].forEach(([d,s])=>{const p=[B[0]+d*u[0]+8*n[0],B[1]+d*u[1]+8*n[1]];c.save();c.fillStyle=RG;c.beginPath();c.arc(p[0],p[1],5,0,7);c.fill();c.restore();t(c,s,p,16,16,RG,'bold 14px Segoe UI, Arial')});
  // moteur
  c.save();c.fillStyle='#ddd';c.strokeStyle='#555';c.fillRect(A[0]+60,74,150,36);c.strokeRect(A[0]+60,74,150,36);c.restore();t(c,'motoréducteur (caisson)',[A[0]+135,92],0,0,'#333','12px Segoe UI, Arial');
  t(c,'Vue de dessus (schéma simplifié, sans échelle)',[200,H-18],0,0,'#666','italic 13px Segoe UI, Arial')},

/* Portique de levage : trajet de la charge (vue de côté) */
portique(c,W,H){const sol=H-60;hachures(c,40,W-40,sol);
  const P0=[260,sol],P1=[260,120],P2=[640,120],P3=[640,sol];
  seg(c,[100,80],[W-100,80],'#888',10);t(c,'poutre du portique',[W/2,60],0,0,'#555','14px Segoe UI, Arial');
  fleche(c,P0,[P1[0],P1[1]+6],RG);fleche(c,P1,[P2[0]-6,P2[1]],BL);fleche(c,P2,[P3[0],P3[1]-6],VT);
  c.save();c.fillStyle='#aaa';c.strokeStyle='#333';c.fillRect(P0[0]-25,sol-36,50,36);c.strokeRect(P0[0]-25,sol-36,50,36);c.restore();t(c,'charge',[P0[0],sol-18],0,0,'#111','13px Segoe UI, Arial');
  t(c,'Phase 1 : levage selon Z',[P0[0],(P0[1]+P1[1])/2],100,-35,RG,'bold 14px Segoe UI, Arial');
  t(c,'Phase 2 : translation selon X',[(P1[0]+P2[0])/2,P1[1]],0,-22,BL,'bold 14px Segoe UI, Arial');
  t(c,'Phase 3 : descente selon Z',[P3[0],(P2[1]+P3[1])/2],-105,35,VT,'bold 14px Segoe UI, Arial');
  fleche(c,[60,sol-20],[60,sol-90],'#000');fleche(c,[60,sol-20],[130,sol-20],'#000');t(c,'Z',[60,sol-100]);t(c,'X',[142,sol-20]);
  t(c,'Z = 0 au sol',[330,sol+22],0,0,'#333','13px Segoe UI, Arial')},

/* Essuie-glace : bielle-manivelle, vue de face */
essuie(c,W,H){const O1=[200,250],R1=55,th=-50*Math.PI/180;const A=[O1[0]+R1*Math.cos(th),O1[1]+R1*Math.sin(th)];
  const O2=[560,270],Bp=[O2[0]-80,O2[1]+40];
  c.save();c.strokeStyle='#bbb';c.setLineDash([5,5]);c.beginPath();c.arc(O1[0],O1[1],R1,0,7);c.stroke();c.restore();
  seg(c,O1,A,OR,8);seg(c,A,Bp,VT,6);seg(c,Bp,O2,BL,8);
  const G=[O2[0]+260*Math.cos(-2.0),O2[1]+260*Math.sin(-2.0)];seg(c,O2,G,'#333',5);
  const bal=[[G[0]-60,G[1]-20],[G[0]+60,G[1]+20]];seg(c,bal[0],bal[1],'#111',6);
  bati(c,[O1[0],O1[1]+2],false);bati(c,[O2[0],O2[1]+2],false);[O1,A,Bp,O2].forEach(p=>pivot(c,p));
  t(c,'O1',O1,-26,-6);t(c,'A',A,10,-18);t(c,'B',Bp,-6,24);t(c,'O2',O2,26,-4);t(c,'G',G,-14,-20);
  t(c,'4 : manivelle',[O1[0],O1[1]-80],0,0,OR);t(c,'6 : bielle',[(A[0]+Bp[0])/2,(A[1]+Bp[1])/2],0,-24,VT);t(c,'7 : grand levier',[O2[0]+20,O2[1]+60],60,0,BL);
  t(c,'bras + balai (fixé sur 7)',[G[0],G[1]],150,30,'#333','14px Segoe UI, Arial');t(c,'1 : châssis (bâti)',[110,H-20],0,0,NR,'14px Segoe UI, Arial');
  t(c,'Vue de face (schéma simplifié, sans échelle)',[W-190,H-18],0,0,'#666','italic 13px Segoe UI, Arial')},

/* Bras du robot : déplacement rectiligne de l'outil */
robot(c,W,H){hachures(c,60,W-60,H-40);const P=[160,H-130],Q=[740,H-130];
  c.save();c.fillStyle='#ccd6e6';c.strokeStyle=BL;c.lineWidth=2;c.fillRect(70,H-40-60,80,60);c.strokeRect(70,H-40-60,80,60);c.restore();t(c,'robot',[110,H-70],0,0,BL,'bold 14px Segoe UI, Arial');
  seg(c,[150,H-90],P,BL,8);pivot(c,P);fleche(c,[P[0]+20,P[1]-40],[Q[0],Q[1]-40],RG);
  t(c,'déplacement rectiligne de l\'outil P : 0 → 280 mm',[(P[0]+Q[0])/2,P[1]-62],0,0,RG,'bold 15px Segoe UI, Arial');
  c.save();c.strokeStyle='#999';c.setLineDash([6,5]);c.strokeRect(Q[0]-10,Q[1]-10,20,20);c.restore();t(c,'P (départ)',P,40,-14);t(c,'arrivée',Q,0,26)}
}})();
