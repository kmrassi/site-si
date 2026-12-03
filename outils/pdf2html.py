#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pages HTML issues des anciens PDF.
Chaque fragment se trouve dans outils/pdf/<seqXX>/<fichier>.html avec une 1re ligne :
<!-- titre | sur-titre | sous-titre -->
Ce script l'enveloppe (style commun du site, impression, retour, compteur, aide) et l'écrit dans seqXX/.
Usage : python3 outils/pdf2html.py
"""
import os, re, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CSS = """<style>
:root{--bleu:#1e3a5f;--bleu2:#2f5d8f;--clair:#eef3f9;--fond:#f4f6f9;--txt:#1d2733;--gris:#6b7785;--ligne:#dfe5ec;--accent:#e8913a;--jaune:#fff8ec;--vert:#1f7a3d;--vertb:#e5f5ea;--rouge:#a32a39;--rougeb:#fbe4e6;--violet:#5f2f9a}
*{box-sizing:border-box}
body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:var(--fond);color:var(--txt);line-height:1.6;font-size:17px}
.w{max-width:900px;margin:0 auto;padding:22px 16px 90px}
.top{background:linear-gradient(135deg,var(--bleu),var(--bleu2));color:#fff;border-radius:18px;padding:22px 24px;margin-bottom:18px}
.top .k{font-size:.78rem;letter-spacing:1.2px;text-transform:uppercase;opacity:.85;font-weight:700}
.top h1{margin:4px 0 4px;font-size:clamp(1.35rem,3.6vw,1.9rem);line-height:1.2}
.top p{margin:0;opacity:.92}
.card{background:#fff;border:1px solid var(--ligne);border-radius:14px;padding:16px 20px;margin:0 0 14px}
.card h2{margin:0 0 8px;font-size:1.18rem;color:var(--bleu)}
.card h3{margin:14px 0 6px;font-size:1.03rem;color:var(--bleu2)}
.card p{margin:6px 0}
.card ul,.card ol{margin:6px 0;padding-left:24px}.card li{margin:4px 0}
.info{background:var(--jaune);border-left:5px solid var(--accent);border-radius:10px;padding:10px 14px;margin:10px 0}
.retenir{background:var(--vertb);border-left:5px solid var(--vert);border-radius:10px;padding:10px 14px;margin:10px 0}
.alerte{background:var(--rougeb);border-left:5px solid var(--rouge);border-radius:10px;padding:10px 14px;margin:10px 0}
.q{background:var(--clair);border-radius:10px;padding:10px 14px;margin:10px 0}
.q b.n{display:inline-grid;place-items:center;width:28px;height:28px;border-radius:50%;background:var(--accent);color:#fff;margin-right:6px;font-size:.9rem}
.f{font-family:"Cambria Math",Cambria,Georgia,serif;font-size:1.08rem;background:#fff;border:1px solid var(--ligne);border-radius:8px;padding:6px 12px;display:inline-block;margin:4px 0}
table{border-collapse:collapse;width:100%;margin:8px 0;font-size:.95rem}
th,td{border:1px solid var(--ligne);padding:7px 10px;text-align:left}
th{background:var(--clair);color:var(--bleu)}
input.r,select.r{border:0;border-bottom:2px dotted var(--bleu2);background:#f7f9fc;font:inherit;padding:2px 6px;width:110px;color:var(--bleu);font-weight:600}
textarea{width:100%;min-height:70px;border:1px solid var(--ligne);border-radius:10px;padding:8px 10px;font:inherit;font-size:.95rem;background:#fbfcfe}
button.b{border:0;background:var(--bleu);color:#fff;border-radius:99px;padding:6px 16px;font:inherit;font-weight:700;font-size:.9rem;cursor:pointer}
button.b.alt{background:#fff;color:var(--bleu);border:1px solid var(--bleu2)}
button.b:disabled{opacity:.4;cursor:default}
.res{font-weight:700;color:var(--vert)}
figure{margin:12px 0;text-align:center}
figure svg,figure canvas{max-width:100%;height:auto;background:#fff;border:1px solid var(--ligne);border-radius:10px}
figcaption{font-size:.86rem;color:var(--gris);margin-top:4px}
.player{display:flex;gap:8px;align-items:center;justify-content:center;flex-wrap:wrap;margin:8px 0}
.player .st{font-weight:700;color:var(--bleu);min-width:90px;text-align:center}
.etxt{min-height:3.2em;background:var(--clair);border-radius:10px;padding:10px 14px}
.toc{display:flex;flex-wrap:wrap;gap:8px}.toc a{background:var(--clair);color:var(--bleu);text-decoration:none;border-radius:99px;padding:4px 12px;font-weight:600;font-size:.9rem}
.src{font-size:.82rem;color:var(--gris);margin-top:18px}
.pr{display:flex;gap:8px;justify-content:flex-end;margin:-6px 0 12px}
.pr button{border:1px solid var(--ligne);background:#fff;border-radius:99px;padding:5px 12px;font:inherit;font-size:.85rem;cursor:pointer}
@media print{.pr,.nav-btns,.player,button.b{display:none!important}body{background:#fff;font-size:13px}.card{break-inside:avoid}}
</style>"""

CHECK = """<script>
/* Vérification des réponses : <input class="r" data-a="valeur" data-t="tolérance relative (défaut 2 %)" data-u="unité"> + <button class="b chk"> */
(function(){const n=x=>parseFloat(String(x).replace(/\\s/g,'').replace(',','.'));
document.querySelectorAll('button.chk').forEach(b=>{b.textContent=b.textContent||'Vérifier';b.onclick=()=>{const box=b.closest('.q')||b.parentElement;let ok=0,tot=0;
 box.querySelectorAll('input[data-a]').forEach(i=>{tot++;const a=i.dataset.a.split('|').map(n),v=n(i.value),t=parseFloat(i.dataset.t||'0.02');
  const good=!isNaN(v)&&a.some(x=>x===0?Math.abs(v)<1e-9:Math.abs(v-x)<=Math.abs(x)*t);i.style.background=good?'#e5f5ea':'#fbe4e6';if(good)ok++});
 let m=box.querySelector('.fb');if(!m){m=document.createElement('span');m.className='fb';m.style.cssText='margin-left:10px;font-weight:700';b.after(m)}
 m.textContent=ok===tot?'✅ Bravo !':'❌ '+(tot-ok)+' réponse(s) à revoir. Relis le cours et réessaie.';m.style.color=ok===tot?'#1f7a3d':'#a32a39'}})})();
</script>"""

ANCRE = {}

def nav(sid):
    return ('<div class="nav-btns" style="position:fixed;bottom:16px;left:16px;z-index:99999;display:flex;gap:8px;flex-wrap:wrap">'
            f'<a href="../index.html#{ANCRE.get(sid, sid)}" style="background:#1e3a5f;color:#fff;padding:10px 16px;border-radius:24px;font:600 14px system-ui,sans-serif;text-decoration:none;box-shadow:0 2px 8px rgba(0,0,0,.25)">← Retour {"à la séquence" if sid.startswith("seq") else "au site"}</a></div>')

for frag in sorted([f for f in glob.glob(os.path.join(ROOT, "outils", "pdf", "*", "*.html")) if "/lib/" not in f]):
    sid = os.path.basename(os.path.dirname(frag))
    os.makedirs(os.path.join(ROOT, sid), exist_ok=True)
    txt = open(frag, encoding="utf-8").read()
    m = re.match(r"<!--(.*?)-->\s*", txt, re.S)
    titre, kick, sous = [x.strip() for x in m.group(1).split("|")]
    corps = txt[m.end():]
    corps = re.sub(r"<!--FIG:([\w-]+)(?:\|([^>]*))?-->", lambda m: f'<details class="card fig"><summary style="cursor:pointer;font-weight:700;color:var(--bleu)">🖼️ {m.group(2) or "Voir les dessins du document original"}</summary><iframe src="https://drive.google.com/file/d/{m.group(1)}/preview" style="width:100%;height:80vh;border:0;border-radius:10px;margin-top:10px" loading="lazy" allow="autoplay"></iframe><p style="font-size:.85rem;color:var(--gris)">Si le document ne s\'affiche pas, connecte-toi avec ton compte du lycée.</p></details>', corps)
    if re.search(r"\b(osc|courbe)\(", corps):
        corps = "<script>" + open(os.path.join(ROOT, "outils", "pdf", "lib", "osc.js"), encoding="utf-8").read() + "</script>\n" + corps
    if "data-a=" in corps:
        corps += CHECK
    out = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titre}</title>
</head>
<body>
{CSS}<div class="w"><div class="top"><div class="k">{kick}</div><h1>{titre}</h1><p>{sous}</p></div><div class="pr"><button onclick="window.print()">🖨️ Imprimer / PDF</button></div>
{corps}
</div>
{nav(sid)}
<script data-goatcounter="https://mrassi-si.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
<script src="../assistant-ia.js" defer></script>
</body>
</html>
"""
    open(os.path.join(ROOT, sid, os.path.basename(frag)), "w", encoding="utf-8").write(out)
    print("ok", sid, os.path.basename(frag))
