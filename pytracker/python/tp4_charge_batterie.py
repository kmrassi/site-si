"""TP4 - Courant de charge de la batterie et quantité d'électricité.

Mesure le courant batterie toutes les 0,1 s (cahier des charges), calcule la
charge accumulée Q = somme(I.dt) en mAh et trace les courbes en direct.
Les données sont enregistrées dans tp4_charge.csv. Fermez la fenêtre pour arrêter.
"""
import csv
import time

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

import config
from pytracker import *

PERIODE = 0.1   # s

init(config.PORT)
# Le script 08 du kit active le relais avant de mesurer Ibat.
# À vérifier sur votre carte : si Ibat reste à 0, essayez RELAIS = False.
RELAIS = True
relais(RELAIS)

t_l, i_l, q_l, u_l = [], [], [], []
q_mAh = 0.0
t0 = time.time()
t_prec = 0.0
fichier = open("tp4_charge.csv", "w", newline="")
ecr = csv.writer(fichier, delimiter=";")
ecr.writerow(["t (s)", "Ibat (A)", "Upanneau (V)", "Q (mAh)"])

fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True, figsize=(10, 6))


def mise_a_jour(_):
    global q_mAh, t_prec
    t = time.time() - t0
    i = courant_batterie()
    u = tension_panneau()
    q_mAh += i * (t - t_prec) * 1000 / 3600
    t_prec = t
    t_l.append(t); i_l.append(i); u_l.append(u); q_l.append(q_mAh)
    ecr.writerow([round(t, 2), i, u, round(q_mAh, 3)])
    ax1.clear(); ax2.clear()
    ax1.plot(t_l, [1000 * x for x in i_l]); ax1.set_ylabel("Ibat (mA)"); ax1.grid(True)
    ax2.plot(t_l, q_l, "g"); ax2.set_ylabel("Q (mAh)"); ax2.set_xlabel("t (s)"); ax2.grid(True)
    ax1.set_title(f"I = {1000*i:.0f} mA   U = {u:.2f} V   Q = {q_mAh:.2f} mAh")


anim = FuncAnimation(fig, mise_a_jour, interval=int(PERIODE * 1000), cache_frame_data=False)
try:
    plt.show()
finally:
    fichier.close()
    relais(False)
    close()
