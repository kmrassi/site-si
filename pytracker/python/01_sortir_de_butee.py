"""Déplacer le panneau à la main, par petits pas (dépannage, mise en position).

Tapez + ou - puis Entrée pour tourner un court instant dans un sens ou l'autre,
q pour quitter. Le courant est affiché pour repérer une butée.
"""
import time

import config
from pytracker import *

PWM = 120          # vitesse modérée
DUREE_PAS = 0.4    # secondes de rotation par appui

init(config.PORT)
reset_codeur()
try:
    while True:
        c = input("+ / - / q : ").strip()
        if c == "q":
            break
        if c not in ("+", "-"):
            continue
        moteur(PWM if c == "+" else -PWM)
        i_max = 0.0
        t0 = time.time()
        while time.time() - t0 < DUREE_PAS:
            i_max = max(i_max, abs(courant_moteur()))
        stop()
        n = lire_codeur()
        print(f"codeur = {n:6d}   angle ≈ {config.impulsions_vers_degres(n):6.1f}°   "
              f"I max = {i_max:.3f} A")
        if n == 0:
            print("  Le codeur ne compte pas : moteur bloqué ou codeur débranché ?")
finally:
    stop()
    close()
