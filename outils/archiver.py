#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Remplace dans index.html les liens PDF (Drive) par les pages HTML converties
et range le PDF d'origine dans les Archives, par séquence et sous-partie.
Usage : python3 outils/archiver.py   (idempotent)
Table REMPLACE : id Drive -> (page HTML, nouveau sous-titre)
"""
import json, os, re, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX = os.path.join(ROOT, "index.html")

REMPLACE = {
 # Séquence 2
 "15PkjfBo0sgGWAFQfwkf51tK8_uYzGAId": ("seq02/13_Exercice_Pilote_TP30_cinematique.html", "Exercice à rendre : phases du mouvement, modèle en 2 phases, équations horaires, comparaison avec la simulation — graphe interactif"),
 "1yvalLNBFviPuLBOrlBDI535Gw8BHp3bl": ("seq02/14_TP_Dobot_Sujet_37A_fidelite_positionnement.html", "Sujet d'épreuve pratique : performances attendue, mesurée et simulée — calculs automatiques"),
 "1Uu4-ThGnxvo8Fjyg2RfvHSaWfpml4leG": ("seq02/15_TP_Dobot_Dossier_ressources_37A.html", "Mise en marche DobotStudio, protocole du comparateur, paramètres du moteur pas à pas"),
 "162F2fxVWbQ9_CFjeM3wztLd6uAV660lN": ("seq02/16_Doc_ressource_Volant_G27.html", "Architecture, rapport de réduction, équations horaires, vitesse moyenne ou instantanée — graphe interactif"),
 "1WwdGyyiCjlp92wOlWjoFzkGVXpiLxwGK": ("seq02/17_Synthese_Cinematique_graphique.html", "Mouvements, trajectoires, vitesses, composition, équiprojectivité, CIR"),
 "1lkzW5KMTSBfh4cHM9TCDyoFf-ylW03-3": ("seq02/18_Methodes_graphiques_animees.html#equi", "Tracé animé étape par étape"),
 "1DSVxqGleOXbtK9fqshESOf6wGhCIrUmD": ("seq02/18_Methodes_graphiques_animees.html#verin", "Tracé animé étape par étape"),
 "1_6IubVrB5tU4Td20HH1Sxzq2A5FLA0S9": ("seq02/18_Methodes_graphiques_animees.html#glissement", "Tracé animé étape par étape"),
 "1BFnGYRZhqXEycup0iihEixJ7uBhy2pk3": ("seq02/18_Methodes_graphiques_animees.html#triangle", "Tracé animé étape par étape"),
}

src = open(IDX, encoding="utf-8").read()
js = re.search(r"const S=\[[\s\S]*?\n\];", src).group(0)
S = json.loads(subprocess.check_output(["node", "-e", js.replace("const S", "global.S") + ";process.stdout.write(JSON.stringify(S))"]))
arch = next(s for s in S if s["id"] == "archives")
deja = {r[3] for r in arch["p"]}
# anciens groupes d'archives -> nom de sous-partie
for r in arch["p"]:
    if r[5] == "Séquence 2 — Cinématique":
        r[5] = "Séquence 2 — 2_d_TP"

n = 0
for s in S:
    if s["id"] == "archives":
        continue
    for r in s["p"]:
        m = re.search(r"drive\.google\.com/file/d/([^/]+)", r[3])
        if not m or m.group(1) not in REMPLACE:
            continue
        page, sous = REMPLACE[m.group(1)]
        old = r[3]
        if old not in deja:
            arch["p"].append([r[0], r[1] + " (ancien PDF)", f"Remplacé par la page « {r[1]} »", old, 0, f"Séquence {s['n']} — {r[5]}"])
            deja.add(old)
        r[2], r[3], r[4] = sous, page, 1
        n += 1

# tri des archives par séquence puis sous-partie (ordre stable)
def cle(r):
    m = re.match(r"Séquence (\d+) — (\d+)_?([a-z])?", r[5])
    return (int(m.group(1)), m.group(3) or "") if m else (99, "")
arch["p"].sort(key=cle)

def fmt(s):
    head = {k: v for k, v in s.items() if k != "p"}
    h = json.dumps(head, ensure_ascii=False)[:-1]
    rows = ",\n".join("  " + json.dumps(r, ensure_ascii=False) for r in s["p"])
    return " " + h + ",p:[\n" + rows + "]}"

newS = "const S=[\n" + ",\n".join(fmt(s) for s in S) + "\n];"
src = src.replace(js, newS)
open(IDX, "w", encoding="utf-8").write(src)
print(n, "liens remplacés ;", len(arch["p"]), "documents en archives")
