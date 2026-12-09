"""TP0 - Vérifier la communication PC <-> carte PY TRACKER.

Lancez ce script en premier (bouton vert dans Thonny).
Si la recherche automatique échoue, indiquez le port dans config.py (PORT = "COM5").
"""
import time

import config
from pytracker import *

init(config.PORT)
print("Version du programme Arduino :", version())
print("Potentiomètre :", potentiometre())
print("LDR1, LDR2    :", ldr())
print("Bouton        :", bouton())
print("Courant moteur (moteur arrêté, doit être proche de 0) :", courant_moteur(), "A")
print("Codeur        :", lire_codeur())
close()
print("Communication OK")
