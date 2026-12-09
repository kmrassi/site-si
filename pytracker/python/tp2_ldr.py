"""TP2 - Capteurs de lumière : affichage et décision de déplacement.

Affiche LDR1, LDR2, leur écart et la décision (gauche / droite / ne rien faire).
Le moteur ne tourne PAS : on règle d'abord le seuil avec une lampe.
"""
import time

import config
from pytracker import *

SEUIL = 10   # écart toléré (unités CAN), à régler

init(config.PORT)
try:
    while True:
        l1, l2 = ldr()
        ecart = l1 - l2
        if ecart >= SEUIL:
            decision = "tourner sens -"
        elif ecart <= -SEUIL:
            decision = "tourner sens +"
        else:
            decision = "dans la fenêtre : ne pas bouger"
        print(f"LDR1 = {l1:4d}  LDR2 = {l2:4d}  écart = {ecart:+5d}  -> {decision}")
        time.sleep(0.3)
except KeyboardInterrupt:
    pass
finally:
    close()
