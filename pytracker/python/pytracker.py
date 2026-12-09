"""
pytracker.py : communication entre le PC (Python) et la carte Arduino Leonardo
du suiveur solaire PY TRACKER.

Remplace le module tools.py du kit, avec les mêmes fonctions
(init, entree, sortie, lireSerie, close) pour que les anciens scripts
continuent de fonctionner, et en plus :
  - choix automatique OU manuel du port (ex. init("COM5")) ;
  - délai d'attente (timeout) : le programme ne reste plus bloqué ;
  - attente du redémarrage de la Leonardo à l'ouverture du port ;
  - fonctions simples : moteur(), stop(), lire_codeur(), courant_moteur()...

Le firmware Arduino attendu est Prog-Arduino-JSON.ino (version 2) fourni avec
le kit. Les messages sont des objets JSON terminés par '}'.
"""

import time

import serial
import serial.tools.list_ports

BAUDRATE = 115200
TIMEOUT = 2  # secondes

port = None


# ---------------------------------------------------------------------------
# Connexion
# ---------------------------------------------------------------------------
def lister_ports():
    """Affiche les ports série visibles (utile pour trouver COMx)."""
    for p in serial.tools.list_ports.comports():
        print(f"{p.device:10s} {p.description}  [{p.hwid}]")


def _ouvrir(nom_port):
    p = serial.Serial(port=nom_port, baudrate=BAUDRATE, timeout=TIMEOUT)
    p.dtr = True          # indispensable avec la Leonardo (USB natif)
    time.sleep(2)         # la carte peut redémarrer à l'ouverture
    p.write(b"}")         # vide un éventuel message incomplet côté Arduino
    time.sleep(0.1)
    p.reset_input_buffer()
    return p


def _repond(p):
    """Vérifie que la carte répond à la demande de version."""
    p.write(b'{"cible":"version"}')
    rep = p.readline().strip()
    return rep != b""


def init(nom_port=None):
    """Ouvre la communication avec la carte.

    init()        -> cherche automatiquement la carte
    init("COM5")  -> utilise le port indiqué (Windows)
    init("/dev/ttyACM0") -> Linux
    """
    global port
    if nom_port:
        port = _ouvrir(nom_port)
        if not _repond(port):
            raise RuntimeError(
                f"La carte ne répond pas sur {nom_port}. "
                "Le programme Prog-Arduino-JSON est-il téléversé ?")
        return port

    candidats = list(serial.tools.list_ports.comports())
    # on essaie d'abord les ports qui ressemblent à une Arduino
    candidats.sort(key=lambda p: ("arduino" not in (p.description or "").lower()
                                  and "2341" not in (p.hwid or "")))
    for p in candidats:
        try:
            essai = _ouvrir(p.device)
        except (serial.SerialException, OSError):
            continue
        if _repond(essai):
            port = essai
            print(f"Carte PY TRACKER trouvée sur {p.device}")
            return port
        essai.close()

    lister_ports()
    raise RuntimeError("Aucune carte PY TRACKER trouvée. "
                       "Indiquez le port : init('COM5')")


def close():
    global port
    if port is not None:
        port.close()
        port = None


# ---------------------------------------------------------------------------
# Fonctions de base (compatibles avec tools.py)
# ---------------------------------------------------------------------------
def sortie(commande):
    """Envoie une commande sans attendre de réponse."""
    port.write(commande.encode())


def entree(commande):
    """Envoie une commande et renvoie la valeur lue (int ou float)."""
    port.write(commande.encode())
    rep = port.readline().strip()
    if rep == b"":
        raise TimeoutError(f"Pas de réponse de la carte à {commande}")
    texte = rep.decode(errors="replace")
    return float(texte) if "." in texte else int(texte)


def lireSerie():
    return port.readline().strip()


# ---------------------------------------------------------------------------
# Fonctions de confort pour les TP
# ---------------------------------------------------------------------------
def version():
    return entree('{"cible":"version"}')


def moteur(pwm):
    """Commande le moteur : pwm de -255 à +255 (signe = sens)."""
    pwm = max(-255, min(255, int(pwm)))
    if pwm > 0:
        sortie('{"cible":"moteurCC1","action":"sensPlus","PWM":%d}' % pwm)
    elif pwm < 0:
        sortie('{"cible":"moteurCC1","action":"sensMoins","PWM":%d}' % -pwm)
    else:
        stop()


def stop():
    sortie('{"cible":"moteurCC1","action":"stop"}')


def freiner():
    sortie('{"cible":"moteurCC1","action":"freinage"}')


def reset_codeur():
    sortie('{"cible":"codeurMoteurCC1","action":"reset"}')


def lire_codeur():
    return entree('{"cible":"codeurMoteurCC1","action":"lecture"}')


def periode_codeur_us():
    return entree('{"cible":"periodeMoteurCC1"}')


def courant_moteur():
    """Courant moteur en A."""
    return entree('{"cible":"Imoteur"}')


def courant_batterie():
    """Courant batterie en A (signe selon charge / décharge)."""
    return entree('{"cible":"Ibat"}')


def tension_panneau():
    """Tension mesurée côté panneau / charge en V."""
    return entree('{"cible":"Ucharge"}')


def ldr():
    """Renvoie (LDR1, LDR2), valeurs brutes 0..1023."""
    return entree('{"cible":"LDR1"}'), entree('{"cible":"LDR2"}')


def potentiometre():
    return entree('{"cible":"potentiometre"}')


def bouton():
    return entree('{"cible":"bp"}')


def relais(etat):
    sortie('{"cible":"relais","etat":"%s"}' % ("on" if etat else "off"))
