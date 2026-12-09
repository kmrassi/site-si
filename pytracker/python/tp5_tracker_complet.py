"""TP5 - Programme complet du suiveur solaire (cahier des charges).

Fonctions réalisées :
  1. suivi du soleil par les LDR, recalage à intervalle régulier avec une
     fenêtre de tolérance (pas de réglage permanent) ;
  2. rampes d'accélération et de décélération à chaque déplacement ;
  3. sécurité blocage : arrêt si I > 1,5 x courant établi, nouvel essai 30 s après ;
  4. position angulaire du panneau suivie par le codeur ;
  5. mesure du courant batterie toutes les 0,1 s et de la charge accumulée ;
  6. retour à l'est (position du matin) quand le courant de charge est nul
     depuis 30 min (durée réduite pour les essais).

Au lancement, le panneau doit être orienté vers l'EST (position du matin) :
cette position devient l'angle 0. Ctrl+C pour arrêter proprement.
"""
import time

import config
from pytracker import *

# ----- Réglages (mode ESSAI : durées réduites) -----------------------------
MODE_ESSAI = True
PERIODE_RECALAGE = 10 if MODE_ESSAI else 300      # s entre deux recalages
DUREE_SANS_CHARGE = 60 if MODE_ESSAI else 30 * 60  # s avant retour à l'est
ATTENTE_BLOCAGE = 5 if MODE_ESSAI else 30          # s avant nouvelle tentative
SEUIL_LDR = 10            # fenêtre de tolérance sur l'écart des LDR
TOLERANCE_ANGLE = 5       # ° pour le retour à l'est
I_CHARGE_NULLE = 0.005    # A, en dessous : pas de charge
PWM_MAX = 160
DUREE_RAMPE = 0.5         # s
ANGLE_MAX = 330           # ° : limite logicielle (butée mécanique = 1 tour)

PERIODE_MESURE = 0.1      # s, mesure du courant batterie

seuil_blocage = 1.5 * config.COURANT_ETABLI


class Bilan:
    """Mesure du courant batterie toutes les 0,1 s et charge accumulée."""

    def __init__(self):
        self.q_mAh = 0.0
        self.t_prec = time.time()
        self.t_derniere_charge = time.time()
        self.i = 0.0

    def mesurer(self):
        t = time.time()
        if t - self.t_prec < PERIODE_MESURE:
            return
        self.i = courant_batterie()
        self.q_mAh += self.i * (t - self.t_prec) * 1000 / 3600
        self.t_prec = t
        if abs(self.i) > I_CHARGE_NULLE:
            self.t_derniere_charge = t

    def sans_charge_depuis(self):
        return time.time() - self.t_derniere_charge


def angle():
    return config.impulsions_vers_degres(lire_codeur())


def deplacer(sens, doit_arreter, bilan):
    """Déplace le panneau dans le sens donné (+1 / -1) avec rampes.

    doit_arreter() est appelée en boucle ; le mouvement s'arrête quand elle
    renvoie True. Renvoie False si un blocage a été détecté.
    """
    t0 = time.time()
    depassements = 0
    pwm = 0
    while not doit_arreter():
        # rampe d'accélération
        pwm = min(PWM_MAX, PWM_MAX * (time.time() - t0) / DUREE_RAMPE)
        moteur(sens * max(pwm, 40))
        i = abs(courant_moteur())
        if time.time() - t0 > DUREE_RAMPE:          # pic de démarrage ignoré
            depassements = depassements + 1 if i > seuil_blocage else 0
        if depassements >= 3:
            stop()
            print(f"  BLOCAGE (I = {i:.3f} A) à {angle():.1f}°")
            return False
        a = angle()
        if (sens > 0 and a > ANGLE_MAX) or (sens < 0 and a < -ANGLE_MAX):
            print("  Limite angulaire atteinte")
            break
        bilan.mesurer()
    # rampe de décélération
    for k in range(5, 0, -1):
        moteur(sens * pwm * k / 5)
        time.sleep(DUREE_RAMPE / 5)
    stop()
    return True


def ecart_ldr():
    l1, l2 = ldr()
    return l1 - l2


def suivre_soleil(bilan):
    e = ecart_ldr()
    if abs(e) < SEUIL_LDR:
        return True
    sens = -1 if e > 0 else +1      # même convention que le script 14 du kit
    print(f"Recalage : écart LDR = {e:+d}, sens {sens:+d}")
    return deplacer(sens, lambda: abs(ecart_ldr()) < SEUIL_LDR / 2, bilan)


def retour_est(bilan):
    a = angle()
    if abs(a) <= TOLERANCE_ANGLE:
        return True
    sens = -1 if a > 0 else +1
    print(f"Retour à l'est depuis {a:.1f}°")
    return deplacer(sens, lambda: abs(angle()) <= TOLERANCE_ANGLE, bilan)


def main():
    init(config.PORT)
    reset_codeur()                      # position de départ = est = 0°
    bilan = Bilan()
    nuit = False
    prochain_recalage = 0
    try:
        while True:
            bilan.mesurer()
            maintenant = time.time()

            if not nuit and bilan.sans_charge_depuis() > DUREE_SANS_CHARGE:
                print("Plus de charge : nuit, retour à l'est")
                if retour_est(bilan):
                    nuit = True
                else:
                    time.sleep(ATTENTE_BLOCAGE)
            elif nuit and bilan.sans_charge_depuis() < 1:
                print("La charge reprend : jour")
                nuit = False

            if not nuit and maintenant >= prochain_recalage:
                if suivre_soleil(bilan):
                    prochain_recalage = maintenant + PERIODE_RECALAGE
                else:
                    prochain_recalage = maintenant + ATTENTE_BLOCAGE

            print(f"\rangle {angle():6.1f}°  Ibat {1000*bilan.i:6.0f} mA  "
                  f"Q {bilan.q_mAh:7.2f} mAh  {'nuit' if nuit else 'jour'}   ",
                  end="")
            time.sleep(PERIODE_MESURE)
    except KeyboardInterrupt:
        print("\nArrêt demandé")
    finally:
        stop()
        close()


if __name__ == "__main__":
    main()
