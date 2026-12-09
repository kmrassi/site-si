"""TP1 - Commande du moteur avec rampes d'accélération et de décélération.

Enregistre le courant et la vitesse pendant un déplacement :
  - sans rampe (démarrage brutal) puis
  - avec rampe, pour comparer le pic de courant.
Les mesures sont tracées et sauvegardées en CSV (à comparer au modèle).
"""
import csv
import time

import matplotlib.pyplot as plt

import config
from pytracker import *

PWM_MAX = 200
DUREE_RAMPE = 1.0    # s (à optimiser avec le modèle)
DUREE_PALIER = 1.5   # s
PAS_MESURE = 0.02    # s


def vitesse_moteur_rad_s(n_prec, n, dt):
    tours = (n - n_prec) / config.IMPULSIONS_PAR_TOUR_MOTEUR
    return 2 * 3.14159 * tours / dt


def essai(duree_rampe):
    t, i, w, consigne = [], [], [], []
    reset_codeur()
    n_prec, t_prec = 0, 0.0
    duree_totale = 2 * duree_rampe + DUREE_PALIER
    t0 = time.time()
    while True:
        tt = time.time() - t0
        if tt > duree_totale:
            break
        # profil trapézoïdal : montée, palier, descente
        if duree_rampe > 0 and tt < duree_rampe:
            pwm = PWM_MAX * tt / duree_rampe
        elif tt < duree_rampe + DUREE_PALIER:
            pwm = PWM_MAX
        elif duree_rampe > 0:
            pwm = PWM_MAX * (duree_totale - tt) / duree_rampe
        else:
            pwm = 0
        moteur(pwm)
        n = lire_codeur()
        courant = abs(courant_moteur())
        dt = tt - t_prec if tt > t_prec else PAS_MESURE
        t.append(tt); i.append(courant); consigne.append(pwm)
        w.append(vitesse_moteur_rad_s(n_prec, n, dt))
        n_prec, t_prec = n, tt
        time.sleep(PAS_MESURE)
    stop()
    return t, i, w, consigne


init(config.PORT)
try:
    resultats = {"sans rampe": essai(0), "avec rampe": None}
    time.sleep(1)
    resultats["avec rampe"] = essai(DUREE_RAMPE)
finally:
    stop()
    close()

with open("tp1_mesures.csv", "w", newline="") as f:
    ecr = csv.writer(f, delimiter=";")
    ecr.writerow(["essai", "t (s)", "I (A)", "w moteur (rad/s)", "PWM"])
    for nom, (t, i, w, c) in resultats.items():
        for ligne in zip(t, i, w, c):
            ecr.writerow([nom, *[round(x, 4) for x in ligne]])

fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True, figsize=(10, 6))
for nom, (t, i, w, c) in resultats.items():
    ax1.plot(t, i, label=nom)
    ax2.plot(t, w, label=nom)
    print(f"{nom:11s} : I max = {max(i):.3f} A")
ax1.set_ylabel("Courant moteur (A)"); ax1.grid(True); ax1.legend()
ax2.set_ylabel("Vitesse moteur (rad/s)"); ax2.set_xlabel("Temps (s)"); ax2.grid(True)
fig.suptitle("Démarrage du moteur : effet de la rampe")
plt.show()
