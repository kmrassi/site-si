"""TP1 - Sécurité en cas de blocage (cahier des charges).

Le moteur tourne ; si le courant dépasse le courant établi de 50 %,
il s'arrête, attend 30 s puis refait une tentative.
Pour l'essai : bloquez doucement le plateau à la main.
Ctrl+C pour arrêter.
"""
import time

import config
from pytracker import *

PWM = 150
ATTENTE_APRES_BLOCAGE = 30   # s (réduire à 5 s pour les essais en classe)
DEMARRAGE = 0.5              # s pendant lesquelles on ignore le pic de démarrage
NB_DEPASSEMENTS = 3          # mesures consécutives avant de déclarer un blocage

seuil = 1.5 * config.COURANT_ETABLI
init(config.PORT)
print(f"Seuil de blocage : {seuil:.3f} A")
try:
    while True:
        moteur(PWM)
        t_depart = time.time()
        depassements = 0
        while True:
            i = abs(courant_moteur())
            if time.time() - t_depart > DEMARRAGE:
                depassements = depassements + 1 if i > seuil else 0
            print(f"I = {i:.3f} A")
            if depassements >= NB_DEPASSEMENTS:
                stop()
                print(f"BLOCAGE détecté. Nouvelle tentative dans {ATTENTE_APRES_BLOCAGE} s")
                time.sleep(ATTENTE_APRES_BLOCAGE)
                break
            time.sleep(0.05)
except KeyboardInterrupt:
    pass
finally:
    stop()
    close()
