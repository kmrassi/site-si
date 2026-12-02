#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère une page « Consignes » pour chaque sous-partie des séquences 0 à 13
et l'ajoute en tête de la sous-partie dans index.html.
Relancer après chaque modification du sommaire :  python3 outils/consignes.py
"""
import json, os, re, subprocess, unicodedata, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
exec(open(os.path.join(ROOT, "outils", "objectifs_consignes.py"), encoding="utf-8").read())

IDX = os.path.join(ROOT, "index.html")
src = open(IDX, encoding="utf-8").read()
js = re.search(r"const S=\[[\s\S]*?\n\];", src).group(0)
S = json.loads(subprocess.check_output(["node", "-e", js.replace("const S", "global.S") + ";process.stdout.write(JSON.stringify(S))"]))

def slug(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return re.sub(r"[^A-Za-z0-9]+", "_", t).strip("_")

E = lambda s: html.escape(s, quote=False)

GENERIQUE = re.compile(r"^(Cours|Exercices|Correction|Corrigé|Sujet|Sujet de TP|Document|Fiche à retenir|Vidéo|Dossier Google Drive|Page interactive|Logiciel à télécharger)( \((PDF|Word|PPSX)\))?$|^(Document|Diaporama) ", re.I)

# --- textes par type -------------------------------------------------------
def verbe(k, t, s, h, n):
    inter = not h.startswith("http")
    d = "" if GENERIQUE.match(s or "") else f" <span class='d'>({E(s)})</span>"
    T = f"<b>{E(t)}</b>{d}"
    if k == "COURS":
        return ("Je découvre le cours", f"Je lis {T}." + (" Je fais les animations et les petits exercices au fur et à mesure." if inter else " Je note l'essentiel dans mon cahier."))
    if k == "TD":
        return ("Je m'entraîne", f"Je fais {T} sur ma feuille, <b>d'abord seul</b>." + (" Je vérifie mes réponses dans la page." if inter else ""))
    if k == "TP":
        return ("Je réalise le TP", f"Avec mon binôme, je fais {T}. Je réponds aux questions au fur et à mesure.")
    if k == "ETUDE":
        return ("J'analyse un produit réel", f"J'étudie {T}." if n == 1 else f"Je choisis un produit et j'étudie ses diagrammes SysML ({n} produits au choix).")
    if k == "SYNTHESE":
        return ("Je retiens l'essentiel", f"Je lis {T} et je la garde pour réviser." if n == 1 else f"Je lis les {n} fiches à retenir et je les garde pour réviser.")
    if k == "EVAL":
        return ("Je fais le point", f"Je fais {T} <b>seul</b>, sans regarder la correction.")
    if k == "EVALC":
        return ("Je corrige mon évaluation", f"Avec {T}, je corrige ma copie et je repère mes erreurs.")
    if k == "CORRIGE":
        return ("Je vérifie mon travail", f"Je compare mes réponses avec {T}.")
    if k == "VIDEO":
        return ("Je regarde", f"Je regarde {T} et je note ce que je retiens." if n == 1 else "Je regarde les vidéos et je note ce que je retiens.")
    if k == "LOGICIEL":
        return ("J'installe le logiciel", f"Je récupère {T}.")
    if k == "DOC" and re.search(r"Activit", t):
        return ("Je fais l'activité", f"Je fais {T} en suivant le document.")
    if k == "DOC" and re.search(r"Annexe", t):
        return ("J'utilise l'annexe si besoin", f"{T} : je la garde ouverte pour m'aider pendant les activités.")
    if k == "DOC":
        return ("Je consulte le document", f"Je lis {T}." if n == 1 else "Je consulte les documents.")
    if k == "DOSSIER":
        return ("J'ouvre les fichiers", f"J'ouvre {T}.")
    return ("J'ouvre la ressource", f"J'ouvre {T}.")

BTN = {"COURS": "📘 Ouvrir le cours", "TD": "✏️ Ouvrir le TD", "TP": "🔧 Ouvrir le TP", "ETUDE": "🔍 Ouvrir",
       "SYNTHESE": "🧠 Ouvrir la fiche", "EVAL": "📝 Ouvrir le sujet", "EVALC": "✅ Ouvrir le corrigé",
       "CORRIGE": "✅ Correction", "VIDEO": "🎬 Regarder", "LOGICIEL": "💾 Télécharger", "DOC": "📄 Document",
       "DOSSIER": "📁 Fichiers", "LIEN": "🌐 Ouvrir le site", "PROJET": "🚀 Ouvrir"}
ACC = {"CORRIGE": "✅ Correction (après avoir répondu)", "EVALC": "✅ Corrigé (après le test)", "DOC": "📄 ", "DOSSIER": "📁 ", "LOGICIEL": "💾 "}

def href(h):
    if h.startswith("#"):
        return "../index.html" + h, False
    if h.startswith("http"):
        return h, True
    return "../" + h, False

def bouton(k, t, h, acc=False):
    u, ext = href(h)
    if acc and k in ("DOC", "DOSSIER", "LOGICIEL"):
        lab = ACC[k] + E(t)
    elif acc and k in ("CORRIGE", "EVALC"):
        lab = "✅ " + E(t) + " <small>(après avoir répondu)</small>"
    elif acc:
        lab = ACC.get(k, BTN.get(k, "Ouvrir"))
    else:
        lab = BTN.get(k, "Ouvrir")
    cls = "go" + (" alt" if k in ("CORRIGE", "EVALC") else " doc" if acc else "")
    tg = ' target="_blank" rel="noopener"' if ext else ""
    return f'<a class="{cls}" href="{u}"{tg}>{lab}{" ↗" if ext else ""}</a>'

FORM = re.compile(r"docs\.google\.com/forms", re.I)

def etapes(items):
    """Regroupe : ressources principales + annexes (corrigé, document, fichiers) rattachées."""
    st = []
    for r in items:
        k, t, s, h = r[0], r[1], r[2], r[3]
        if FORM.search(h):
            continue
        prev = st[-1] if st else None
        annexe = prev and (k in ("CORRIGE", "EVALC", "DOSSIER") or (k == "DOC" and prev["k"] not in ("DOC",)) or (k == "LOGICIEL" and prev["k"] == "TP"))
        if annexe and k == "EVALC" and prev["k"] not in ("EVAL", "TD"):
            annexe = prev["k"] == "EVALC"
        same = prev and k == prev["k"] and k in ("ETUDE", "SYNTHESE", "VIDEO") and not prev["acc"]
        if same:
            prev["main"].append((k, t, s, h)); continue
        if annexe:
            prev["acc"].append((k, t, s, h)); continue
        st.append({"k": k, "main": [(k, t, s, h)], "acc": []})
    return st

def li(e):
    k = e["k"]; n = len(e["main"])
    k0, t, s, h = e["main"][0]
    titre, txt = verbe(k, t, s, h, n)
    if n > 1:
        btns = " ".join(bouton(k, "", hh).replace(BTN.get(k, "Ouvrir"), ("🎬 " if k == "VIDEO" else "") + E(tt)) for (_, tt, _, hh) in e["main"])
    else:
        btns = bouton(k, t, h)
    btns += "".join(" " + bouton(a[0], a[1], a[3], True) for a in e["acc"])
    if any(a[0] == "CORRIGE" for a in e["acc"]) and k in ("TD", "TP"):
        txt += " Ensuite seulement, j'ouvre la correction."
    if any(a[0] == "EVALC" for a in e["acc"]) and k == "EVAL":
        txt += " J'ouvre le corrigé seulement quand le professeur le dit."
    return f'<li><b class="t">{titre}</b>{txt}<br>{btns}</li>'

CSS = """<style>
:root{--bleu:#1e3a5f;--bleu2:#2f5d8f;--clair:#eef3f9;--fond:#f4f6f9;--txt:#1d2733;--gris:#6b7785;--ligne:#dfe5ec;--accent:#e8913a;--jaune:#fff8ec;--vert:#1f7a3d;--vertb:#e5f5ea;--rouge:#a32a39;--rougeb:#fbe4e6}
*{box-sizing:border-box}
body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:var(--fond);color:var(--txt);line-height:1.6;font-size:17px}
.w{max-width:860px;margin:0 auto;padding:22px 16px 90px}
.top{background:linear-gradient(135deg,var(--bleu),var(--bleu2));color:#fff;border-radius:18px;padding:22px 24px;margin-bottom:18px}
.top .k{font-size:.78rem;letter-spacing:1.2px;text-transform:uppercase;opacity:.85;font-weight:700}
.top h1{margin:4px 0 4px;font-size:clamp(1.35rem,3.6vw,1.9rem);line-height:1.2}
.top p{margin:0;opacity:.92}
.card{background:#fff;border:1px solid var(--ligne);border-radius:14px;padding:16px 20px;margin:0 0 14px}
.card h2{margin:0 0 8px;font-size:1.15rem;color:var(--bleu)}
.card ul{margin:6px 0;padding-left:24px}.card li{margin:4px 0}
.info{background:var(--jaune);border-left:5px solid var(--accent);border-radius:10px;padding:10px 14px;margin:0 0 14px}
.aide{background:var(--clair);border-left:5px solid var(--bleu2);border-radius:10px;padding:10px 14px;margin:0 0 14px}
.rendu{background:var(--vertb);border-left:5px solid var(--vert);border-radius:10px;padding:10px 14px;margin:0 0 14px}
.steps{list-style:none;padding:0!important;margin:0;counter-reset:st}
.steps>li{position:relative;padding:12px 14px 12px 58px;margin:0 0 10px!important;background:#fff;border:1px solid var(--ligne);border-radius:12px}
.steps>li::before{counter-increment:st;content:counter(st);position:absolute;left:12px;top:11px;width:34px;height:34px;border-radius:50%;background:var(--accent);color:#fff;font-weight:800;display:grid;place-items:center}
.steps>li b.t{display:block;font-size:1.03rem;margin-bottom:2px;color:var(--bleu)}
.steps .d{color:var(--gris);font-size:.92rem}
.go{display:inline-block;margin:6px 4px 0 0;background:var(--bleu);color:#fff!important;text-decoration:none;border-radius:99px;padding:5px 14px;font-weight:700;font-size:.9rem}
.go.alt{background:var(--rouge)}
.go.doc{background:#fff;color:var(--bleu)!important;border:1px solid var(--bleu2)}
.go:hover{filter:brightness(1.1)}
.pr{display:flex;gap:8px;justify-content:flex-end;margin:-6px 0 12px}
.pr button{border:1px solid var(--ligne);background:#fff;border-radius:99px;padding:5px 12px;font:inherit;font-size:.85rem;cursor:pointer}
@media print{.pr,.go,.nav-btns{display:none!important}body{background:#fff;font-size:13px}.card,.steps>li{break-inside:avoid}}
</style>"""

def nav(sid):
    return ('<div class="nav-btns" style="position:fixed;bottom:16px;left:16px;z-index:99999;display:flex;gap:8px;flex-wrap:wrap">'
            f'<a href="../index.html#{sid}" style="background:#1e3a5f;color:#fff;padding:10px 16px;border-radius:24px;font:600 14px system-ui,sans-serif;text-decoration:none;box-shadow:0 2px 8px rgba(0,0,0,.25)">← Retour à la séquence</a></div>')

def page(s, g, items):
    acc, objs, conseil = OBJ[g]
    nom = re.sub(r"^\d+_([a-z]_)?", "", g)
    st = etapes(items)
    forms = [r for r in items if FORM.search(r[3])]
    corps = ('<div class="card"><h2>🎯 À la fin, je sais…</h2><ul>' + "".join(f"<li>{o}</li>" for o in objs) + "</ul></div>")
    if not conseil and sum(e["k"] == "TP" for e in st) >= 2:
        conseil = "Il y a plusieurs TP : je fais <b>celui donné par le professeur</b> (pas tous à la suite)."
    if conseil:
        corps += f'<div class="info">💡 {conseil}</div>'
    corps += '<div class="card"><h2>✏️ Je suis les étapes dans l\'ordre</h2><ol class="steps">' + "".join(li(e) for e in st) + "</ol></div>"
    if forms:
        corps += '<div class="rendu">📤 <b>Je rends mon travail :</b> ' + " ".join(
            f'{bouton("TD", "", f[3]).replace(BTN["TD"], "📤 " + E(f[1]))}<br><span style="font-size:.9rem">{E(f[2])}</span>' for f in forms) + "</div>"
    corps += ('<div class="aide">🆘 <b>Si je bloque :</b> je relis la question, j\'utilise les <b>indices</b> de la page, '
              'je demande à mon binôme, puis au professeur. Je n\'ouvre une <b>correction</b> qu\'après avoir vraiment essayé.</div>')
    titre = f"Consignes — {nom}"
    m = re.match(r"^(\d+_[a-z])_", g)
    part = f" · Partie {m.group(1)}" if m else ""
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(titre)}</title>
</head>
<body>
{CSS}<div class="w"><div class="top"><div class="k">Séquence {s['n']}{part} · Consignes</div><h1>📋 Ce que je dois faire — {E(nom)}</h1><p>{acc}</p></div><div class="pr"><button onclick="window.print()">🖨️ Imprimer / PDF</button></div>{corps}</div>
{nav(s['id'])}
<script data-goatcounter="https://mrassi-si.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
<script src="../assistant-ia.js" defer></script>
</body>
</html>
"""

CONS = {}
manque = []
for s in S:
    if s.get("g"):
        continue
    groupes = []
    for r in s["p"]:
        if len(r) > 5 and r[5] not in groupes:
            groupes.append(r[5])
    for g in groupes:
        if g not in OBJ:
            manque.append(g); continue
        items = [r for r in s["p"] if len(r) > 5 and r[5] == g]
        code = re.match(r"^(\d+)(?:_([a-z]))?_", g)
        fn = f"{s['id']}/c{code.group(1)}{code.group(2) or ''}_Consignes_{slug(re.sub(r'^[0-9]+_([a-z]_)?', '', g))}.html"
        os.makedirs(os.path.join(ROOT, s["id"]), exist_ok=True)
        open(os.path.join(ROOT, fn), "w", encoding="utf-8").write(page(s, g, items))
        CONS[g] = fn
if manque:
    print("Sous-parties sans objectifs :", manque)

# --- index.html ------------------------------------------------------------
if "--CONSIGNES:" not in src:
    src = src.replace("--DOC:#475569;--DOCb:#eef2f6}", "--DOC:#475569;--DOCb:#eef2f6;--CONSIGNES:#b45309;--CONSIGNESb:#fef3c7}", 1)
    src = src.replace(".card .go{flex:none;", ".card.cons{background:var(--CONSIGNESb);border:2px solid var(--CONSIGNES);border-left:8px solid var(--CONSIGNES)}\n.card.cons b{color:var(--CONSIGNES)}\n.card .go{flex:none;", 1)
if "CONSIGNES:{l:" not in src:
    src = src.replace("const T={\n", 'const T={\n CONSIGNES:{l:"CONSIGNES",i:"📋",d:"Je commence ici : ce que je dois faire, dans l\'ordre"},\n', 1)
    src = src.replace("const rk=k=>[", "const rk=k=>k==='CONSIGNES'?-1:[", 1)
    src = src.replace("return `<a class=\"card\" href=\"${h}\"", "return `<a class=\"card${k==='CONSIGNES'?' cons':''}\" href=\"${h}\"", 1)
    # carte Consignes en tête de chaque sous-partie
    src = src.replace("function groups(p){const th=", "const consCard=t=>CONS[t]?card([\"CONSIGNES\",\"Consignes — \"+t.replace(/^\\d+_([a-z]_)?/,''),\"Je commence ici : les étapes dans l'ordre\",CONS[t],0,t]):'';\nfunction groups(p){const th=", 1)
    src = src.replace("if(th.length<2)return `<ol class=\"path\">${sorted(p)", "if(th.length<2)return `<ol class=\"path\">${CONS[th[0]]?`<li>${consCard(th[0])}</li>`:''}${sorted(p)", 1)
    src = src.replace("<ol class=\"path\">${it.map(r=>`<li>${card(r)}</li>`).join('')}</ol></details>", "<ol class=\"path\">${CONS[t]?`<li>${consCard(t)}</li>`:''}${it.map(r=>`<li>${card(r)}</li>`).join('')}</ol></details>", 1)
    src = src.replace('${["COURS","TD","TP","SYNTHESE"].map(', '${["CONSIGNES","COURS","TD","TP","SYNTHESE"].map(', 1)
    src = src.replace("<p style=\"color:var(--gris);font-size:.9rem;margin:10px 2px 0\">Dans les pages :", "<p style=\"color:var(--gris);font-size:.9rem;margin:10px 2px 0\">👉 Dans chaque partie de séquence, commence toujours par la carte <b>📋 CONSIGNES</b> : elle te dit quoi faire, dans l'ordre. Dans les pages :", 1)

bloc = "/*CONS-DEBUT*/const CONS=" + json.dumps(CONS, ensure_ascii=False) + ";/*CONS-FIN*/"
if "/*CONS-DEBUT*/" in src:
    src = re.sub(r"/\*CONS-DEBUT\*/.*?/\*CONS-FIN\*/", lambda m: bloc, src, flags=re.S)
else:
    src = src.replace("const $=s=>document.querySelector(s);", bloc + "\nconst $=s=>document.querySelector(s);", 1)
open(IDX, "w", encoding="utf-8").write(src)
print(len(CONS), "pages Consignes")
