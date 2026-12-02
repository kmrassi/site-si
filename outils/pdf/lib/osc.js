/* Petit traceur d'oscillogrammes partagé (inséré dans les pages par pdf2html.py quand la page utilise osc(...)) */
function osc(id,o){const el=document.getElementById(id);if(!el)return;const W=o.w||440,H=o.h||(o.dy||8)*(W/(o.dx||10)),dx=o.dx||10,dy=o.dy||8,px=W/dx,py=H/dy,cy=o.cy!==undefined?o.cy:dy/2;
 let s=`<rect x="0" y="0" width="${W}" height="${H}" fill="${o.bg||'#0f2a1d'}"/>`;
 for(let i=0;i<=dx;i++)s+=`<line x1="${i*px}" y1="0" x2="${i*px}" y2="${H}" stroke="${o.grid||'#2f5d45'}" stroke-width="1"/>`;
 for(let j=0;j<=dy;j++)s+=`<line x1="0" y1="${j*py}" x2="${W}" y2="${j*py}" stroke="${o.grid||'#2f5d45'}" stroke-width="1"/>`;
 s+=`<line x1="0" y1="${(dy-cy)*py}" x2="${W}" y2="${(dy-cy)*py}" stroke="#7fb89a" stroke-width="1.5"/>`;
 (o.tr||[]).forEach(t=>{let p='';for(let k=0;k<=800;k++){const x=k/800*dx,y=t.f(x);p+=(p?'L':'M')+(x*px).toFixed(1)+','+((dy-cy-y)*py).toFixed(1)}
  s+=`<path d="${p}" fill="none" stroke="${t.c}" stroke-width="2.5"/>`;if(t.l)s+=`<text x="${(t.lx||0.2)*px}" y="${(dy-cy-(t.ly||0))*py}" fill="${t.c}" font-size="13" font-weight="700">${t.l}</text>`});
 el.setAttribute('viewBox',`0 0 ${W} ${H}`);el.setAttribute('width',W);el.innerHTML=s}
function courbe(id,o){/* repère classique : o.pts (période), o.T, o.tmax, o.ymin, o.ymax, o.xl, o.yl, o.xt (graduations) */
 const el=document.getElementById(id);if(!el)return;const W=o.w||300,H=o.h||190,L=36,B=H-28,R=W-10,T=12,X=t=>L+(R-L)*t/o.tmax,Y=v=>B-(B-T)*(v-o.ymin)/(o.ymax-o.ymin);
 let s=`<line x1="${L}" y1="${Y(0)}" x2="${R}" y2="${Y(0)}" stroke="#1d2733"/><line x1="${L}" y1="${B}" x2="${L}" y2="${T}" stroke="#1d2733"/><text x="${R}" y="${Y(0)-5}" font-size="11" text-anchor="end">${o.xl||'t'}</text><text x="${L+4}" y="${T+8}" font-size="11">${o.yl||'u (V)'}</text>`;
 (o.xt||[]).forEach(t=>s+=`<line x1="${X(t)}" x2="${X(t)}" y1="${Y(0)-3}" y2="${Y(0)+3}" stroke="#1d2733"/><text x="${X(t)}" y="${Y(0)+14}" font-size="10" text-anchor="middle">${t}</text>`);
 (o.yt||[]).forEach(v=>s+=`<line x1="${L-3}" x2="${R}" y1="${Y(v)}" y2="${Y(v)}" stroke="#eef2f6"/><text x="${L-5}" y="${Y(v)+4}" font-size="10" text-anchor="end">${v}</text>`);
 let p='';for(let k=0;k*o.T<o.tmax;k++)o.pts.forEach(([t,v])=>{const tt=t+k*o.T;if(tt<=o.tmax+1e-9)p+=(p?'L':'M')+X(tt).toFixed(1)+','+Y(v).toFixed(1)});
 s+=`<path d="${p}" fill="none" stroke="${o.c||'#2f5d8f'}" stroke-width="2.5"/>`;el.setAttribute('viewBox',`0 0 ${W} ${H}`);el.setAttribute('width',W);el.innerHTML=s}
