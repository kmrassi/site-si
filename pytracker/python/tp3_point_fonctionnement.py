"""TP3 - Point de fonctionnement et rendement du moteur.

Pour plusieurs valeurs de PWM, mesure vitesse et courant en régime établi,
puis calcule puissance électrique, puissance mécanique (k.I.w) et rendement.
Le k vient du TP2 : renseignez-le ci-dessous.
"""
import time

import matplotlib.pyplot as plt

import config
from pytracker import *

K = 0.0068        # V/(rad/s), valeur mesurée au TP2 (à remplacer)
PI = 3.14159
PWM_ESSAIS = [80, 110, 140, 170, 200, 230, 254]

init(config.PORT)
res = []
try:
    for pwm in PWM_ESSAIS:
        moteur(pwm)
        time.sleep(0.5)
        reset_codeur()
        t0 = time.time()
        i_l = []
        while time.time() - t0 < 0.8:
            i_l.append(abs(courant_moteur()))
        w = 2 * PI * abs(lire_codeur()) / config.IMPULSIONS_PAR_TOUR_MOTEUR / (time.time() - t0)
        i = sum(i_l) / len(i_l)
        u = config.U_ALIM * pwm / 255
        p_elec = u * i
        p_meca = K * i * w
        rendement = p_meca / p_elec if p_elec > 0 else 0
        res.append((pwm, w, i, p_elec, p_meca, rendement))
        print(f"PWM {pwm:3d} : w = {w:6.1f} rad/s  I = {i:.3f} A  "
              f"Pe = {p_elec:.2f} W  Pm = {p_meca:.3f} W  rendement = {100*rendement:.0f} %")
        stop()
        moteur(-pwm)          # retour pour ne pas atteindre la butée
        time.sleep(1.3)
        stop()
        time.sleep(0.3)
finally:
    stop()
    close()

plt.plot([r[1] for r in res], [100 * r[5] for r in res], "o-")
plt.xlabel("Vitesse moteur (rad/s)"); plt.ylabel("Rendement (%)")
plt.title("Rendement mesuré du moteur"); plt.grid(True); plt.show()
