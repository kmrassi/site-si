"""TP2 - Mesure des paramètres du motoréducteur (moteur à vide).

Calcule : coefficient k, couple résistant à deux vitesses, frottement visqueux
et sec, moment d'inertie (essai de lâcher). Version corrigée du script 20 du kit :
une seule constante de résolution codeur (config.py) pour tous les calculs.

ATTENTION : le plateau doit pouvoir tourner librement pendant ~3 s.
Placez-le à mi-course avec 01_sortir_de_butee.py avant l'essai.
"""
import time

import config
from pytracker import *

PI = 3.14159
RES = config.IMPULSIONS_PAR_TOUR_MOTEUR


def mesure_regime(pwm):
    """Renvoie (vitesse moteur rad/s, courant A, tension moyenne V)."""
    moteur(pwm)
    time.sleep(0.5)                 # attendre le régime établi
    reset_codeur()
    t0 = time.time()
    courants = []
    while time.time() - t0 < 1.0:
        courants.append(abs(courant_moteur()))
    n = abs(lire_codeur())
    duree = time.time() - t0
    w = 2 * PI * n / RES / duree
    i = sum(courants) / len(courants)
    u = config.U_ALIM * pwm / 255
    return w, i, u


init(config.PORT)
try:
    w1, i1, u1 = mesure_regime(254)
    e1 = u1 - config.R_MOTEUR * i1
    k = e1 / w1
    c1 = k * i1
    print(f"Vitesse rapide : w = {w1:.1f} rad/s ({w1*60/2/PI:.0f} tr/min), I = {i1:.3f} A")
    print(f"  k = {k:.4f} V/(rad/s) = N.m/A    couple résistant = {c1*1000:.2f} mN.m")

    w2, i2, u2 = mesure_regime(80)
    c2 = k * i2
    print(f"Vitesse lente  : w = {w2:.1f} rad/s, I = {i2:.3f} A, couple = {c2*1000:.2f} mN.m")

    f_visq = (c1 - c2) / (w1 - w2)
    c_sec = c1 - f_visq * w1
    print(f"Frottement visqueux f = {f_visq:.2e} N.m/(rad/s)")
    print(f"Frottement sec Cs     = {c_sec*1000:.2f} mN.m")

    # Essai de lâcher : on coupe l'alimentation et on mesure l'angle parcouru
    moteur(254)
    time.sleep(1)
    reset_codeur()
    stop()
    t0 = time.time()
    n_prec, n = -1, 0
    while n != n_prec:
        n_prec = n
        time.sleep(0.02)
        n = abs(lire_codeur())
    duree = time.time() - t0
    angle = 2 * PI * n / RES
    c_moy = (c1 + c2) / 2
    j = c_moy * angle / (0.5 * w1 ** 2)   # 1/2 J w² = C.theta
    print(f"Lâcher : arrêt en {duree:.2f} s après {angle:.1f} rad")
    print(f"Moment d'inertie ramené au moteur J ≈ {j:.2e} kg.m²")
finally:
    stop()
    close()
