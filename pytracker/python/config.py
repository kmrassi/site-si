"""
Paramètres de la maquette. À adapter à VOTRE PY TRACKER.

Les valeurs marquées « à vérifier » diffèrent selon les documents du kit :
le TP3 consiste justement à les mesurer.
"""

# Port série : None = recherche automatique, sinon "COM5", "/dev/ttyACM0"...
PORT = None

# Motoréducteur monté : 53 ou 227
REDUCTEUR = 227

# Impulsions comptées par tour d'arbre MOTEUR (avant réducteur).
# Le firmware compte chaque front d'une voie du codeur.
# Doc du kit : 5442 imp/tour de sortie pour 1:227 (≈ 24 par tour moteur)
#              318 imp/tour de sortie pour 1:53 (= 6 par tour moteur)
IMPULSIONS_PAR_TOUR_MOTEUR = 24 if REDUCTEUR == 227 else 6

# Transmission poulie-courroie entre réducteur et plateau (à vérifier :
# la doc prof indique 12/50, le script d'origine 15 utilise 10/58).
# Comptez les dents des deux poulies et corrigez si besoin.
DENTS_POULIE_MOTEUR = 12
DENTS_POULIE_PLATEAU = 50

# Tension d'alimentation du moteur (batterie) et résistance d'induit
U_ALIM = 12.0
R_MOTEUR = 6.0  # ohms, à mesurer (TP2)

# Courant moteur « normal » en régime établi (A), mesuré au TP1.
# La sécurité blocage coupe si le courant dépasse ce courant de +50 %.
COURANT_ETABLI = 0.15


def impulsions_par_tour_plateau():
    return (IMPULSIONS_PAR_TOUR_MOTEUR * REDUCTEUR
            * DENTS_POULIE_PLATEAU / DENTS_POULIE_MOTEUR)


def impulsions_vers_degres(impulsions):
    """Convertit un comptage codeur en angle du plateau (degrés)."""
    return impulsions * 360.0 / impulsions_par_tour_plateau()


def degres_vers_impulsions(angle):
    return int(round(angle * impulsions_par_tour_plateau() / 360.0))
