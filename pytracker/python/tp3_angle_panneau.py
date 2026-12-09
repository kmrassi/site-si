"""TP3 - Position angulaire du panneau.

Le potentiomètre commande le moteur (milieu = arrêt), l'angle du plateau
est calculé à partir du codeur et affiché. Version corrigée du script 15
(indentation, constantes centralisées dans config.py).
"""
import time

import config
from pytracker import *

init(config.PORT)
reset_codeur()
print("Impulsions par tour de plateau :", round(config.impulsions_par_tour_plateau()))
try:
    while True:
        p = potentiometre() // 4          # 0..255
        consigne = (p - 128) * 2          # -256..+254
        if abs(consigne) < 20:            # zone morte autour du milieu
            consigne = 0
        moteur(-consigne)
        n = lire_codeur()
        print(f"PWM = {-consigne:+4d}   codeur = {n:7d}   "
              f"angle plateau = {config.impulsions_vers_degres(n):7.1f}°")
        time.sleep(0.3)
except KeyboardInterrupt:
    pass
finally:
    stop()
    close()
