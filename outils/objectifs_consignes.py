# -*- coding: utf-8 -*-
# Objectifs « À la fin, je sais… » et phrase d'accroche de chaque sous-partie.
# Clé = nom exact de la sous-partie dans index.html (6e champ des ressources).
# (accroche, [objectifs], conseil facultatif)

OBJ = {
"0_Diagramme SysML": ("Je décris un objet technique avec les diagrammes SysML.", [
  "dire <b>à quoi sert</b> un système et <b>qui l'utilise</b> (diagramme des cas d'utilisation) ;",
  "lire et écrire des <b>exigences</b> chiffrées ;",
  "décrire les <b>blocs</b> d'un système (BDD, IBD) et les échanges entre eux ;",
  "lire un <b>diagramme de séquence</b>."],
  "Pour les études de cas, je prends le produit donné par le professeur. Si je finis en avance, j'en fais un deuxième."),

"1_a_Lois de Kirchhoff": ("Je calcule des courants et des tensions dans un circuit.", [
  "appliquer la <b>loi des nœuds</b> (courants) ;",
  "appliquer la <b>loi des mailles</b> (tensions) ;",
  "calculer une <b>résistance équivalente</b> (série, parallèle) ;",
  "simuler un circuit dans <b>Matlab Simulink</b>."], None),
"1_b_Transmission": ("Je comprends comment un mouvement est transmis et réduit.", [
  "reconnaître les éléments d'une <b>transmission</b> (engrenages, poulies-courroie, vis-écrou…) ;",
  "calculer un <b>rapport de transmission</b> et un <b>rapport de réduction</b> ;",
  "calculer une <b>vitesse de sortie</b> à partir de la vitesse du moteur ;",
  "vérifier un résultat sur un <b>système réel</b> ou avec <b>Méca3D</b>."], None),
"1_c_Énergie": ("Je suis l'énergie de la source jusqu'à l'action.", [
  "calculer une <b>énergie</b> et une <b>puissance</b> (électrique, mécanique) ;",
  "faire un <b>bilan de puissance</b> sur une chaîne d'énergie ;",
  "calculer un <b>rendement</b> et une <b>autonomie</b>."], None),
"1_d_Révision et synthèse": ("Je révise toute la séquence 1 et je corrige mes évaluations.", [
  "refaire seul des exercices sur l'<b>énergie</b>, la <b>puissance</b> et le <b>rendement</b> ;",
  "connaître les <b>batteries</b>, les <b>moteurs</b> et les <b>vérins</b> ;",
  "<b>corriger</b> mes évaluations et comprendre mes erreurs."],
  "Je refais d'abord les exercices <b>sans regarder la correction</b>. Ensuite seulement je compare."),

"2_a_Mouvements et trajectoires": ("Je décris le mouvement d'une pièce.", [
  "choisir un <b>référentiel</b> ;",
  "reconnaître une <b>translation</b>, une <b>rotation</b> ou un <b>mouvement plan</b> ;",
  "tracer une <b>trajectoire</b>."], None),
"2_b_Équations horaires": ("J'écris les équations d'un mouvement.", [
  "reconnaître un mouvement <b>uniforme</b> (MRU) ou <b>uniformément varié</b> (MRUV) ;",
  "écrire les équations <b>x(t)</b>, <b>v(t)</b> et <b>a(t)</b> ;",
  "lire une <b>courbe</b> de position ou de vitesse."], None),
"2_c_TD et exercices": ("Je m'entraîne sur des systèmes réels.", [
  "décrire les mouvements d'un système réel ;",
  "utiliser les <b>équations horaires</b> pour calculer une durée, une distance ou une vitesse ;",
  "faire une <b>construction graphique</b> (vitesses, trajectoires)."],
  "Pour l'exercice du pilote TP30, je rends mon travail avec le formulaire : la correction ne s'ouvre qu'aux élèves qui ont rendu."),
"2_d_TP": ("J'étudie la cinématique sur un système du labo.", [
  "<b>mesurer</b> un mouvement sur un système réel ;",
  "trouver un <b>modèle</b> (équations horaires) qui colle aux mesures ;",
  "comparer <b>réel</b> et <b>modèle</b>, et expliquer les écarts."],
  "Je fais <b>le TP donné par le professeur</b> (un seul TP par séance, pas tous). Les TP « Approfondissement » sont pour les Terminales ou les élèves avancés."),
"2_e_Synthèse cinématique": ("Je retiens les méthodes de la cinématique graphique.", [
  "lire un <b>schéma cinématique</b> ;",
  "utiliser l'<b>équiprojectivité</b>, la <b>composition des vitesses</b> et le <b>triangle des vitesses</b>."], None),

"3_a_CAN – CNA": ("Je comprends comment un signal devient numérique.", [
  "expliquer la différence entre un signal <b>analogique</b> et un signal <b>numérique</b> ;",
  "calculer la <b>résolution</b> (quantum) d'un CAN ;",
  "convertir une tension en <b>valeur numérique</b>, et l'inverse."], None),
"3_b_Chaîne d'information et signaux": ("Je suis l'information dans un système.", [
  "repérer les fonctions de la <b>chaîne d'information</b> : acquérir, traiter, communiquer ;",
  "décrire un <b>signal périodique</b> : période, fréquence, amplitude."], None),
"3_c_Capteurs et détecteurs": ("Je choisis le bon capteur.", [
  "faire la différence entre un <b>détecteur</b> (TOR) et un <b>capteur</b> ;",
  "expliquer le fonctionnement d'un <b>codeur</b> ;",
  "lire une <b>documentation</b> de capteur."], None),
"3_d_Synthèses": ("Je révise la séquence 3 avec les fiches.", [
  "retrouver l'essentiel sur les <b>signaux</b>, les <b>capteurs</b>, les <b>codeurs</b> et le <b>CAN</b> ;",
  "connaître l'<b>analyse spectrale</b>, la <b>modulation</b> et l'<b>antenne</b>."],
  "Je lis une fiche, je ferme la page, et j'essaie de réécrire l'essentiel de mémoire."),

"4_a_Réseaux : cours et TD": ("Je découvre comment les objets communiquent.", [
  "décrire un <b>réseau</b> : postes, switch, routeur ;",
  "lire et écrire une <b>adresse IP</b> et un <b>masque</b> ;",
  "expliquer le rôle des protocoles <b>TCP/IP</b>."], None),
"4_b_Réseaux et IoT : TP": ("Je construis et j'observe un réseau.", [
  "simuler un réseau avec <b>Packet Tracer</b> ;",
  "observer des trames avec <b>Wireshark</b> ;",
  "créer une application connectée avec <b>App Inventor</b>."],
  "Je fais <b>le TP donné par le professeur</b>. J'installe Wireshark seulement si le TP le demande."),
"4_c_Synthèses": ("Je révise les réseaux avec les fiches.", [
  "expliquer ce qu'est un réseau et <b>comment il marche</b> ;",
  "connaître <b>TCP/IP</b>, les <b>adresses IP</b> et l'<b>IoT</b>."],
  "Je lis les fiches dans l'ordre (Réseau 1, 2, 3, 4)."),

"5_a_Bus de communication": ("Je comprends comment les données circulent sur un bus.", [
  "décrire une <b>transmission</b> série ou parallèle ;",
  "lire une <b>trame</b> (début, données, contrôle) ;",
  "connaître les bus <b>I2C</b> et <b>CAN</b>."],
  "Il y a plusieurs TD : je fais ceux donnés par le professeur."),
"5_b_Algorithmie": ("J'écris et je lis un algorithme.", [
  "lire un <b>algorigramme</b> ;",
  "utiliser une <b>condition</b> (si… alors… sinon) et une <b>boucle</b> ;",
  "écrire un algorithme simple."], None),
"5_c_Numération": ("Je compte en binaire et en hexadécimal.", [
  "convertir un nombre entre <b>décimal</b>, <b>binaire</b> et <b>hexadécimal</b> ;",
  "utiliser la numération dans un <b>TP</b> (capteur à ultrasons)."], None),

"6_a_Liaisons : cours": ("Je découvre les liaisons entre les pièces.", [
  "trouver les <b>degrés de liberté</b> entre deux pièces ;",
  "reconnaître les <b>liaisons normalisées</b> et leur symbole ;",
  "repérer les <b>classes d'équivalence</b> (CEC) et faire le <b>graphe des liaisons</b>."], None),
"6_b_Liaisons : TD": ("Je modélise des mécanismes.", [
  "trouver les liaisons d'un mécanisme réel ;",
  "tracer un <b>schéma cinématique</b>."], None),
"6_c_Liaisons : TP": ("Je fais le schéma cinématique d'un système du labo.", [
  "démonter / observer un système et trouver ses liaisons ;",
  "tracer son <b>schéma cinématique</b> ;",
  "vérifier le mouvement avec <b>Méca3D</b>."],
  "Je fais <b>le TP donné par le professeur</b>. La fiche d'aide Méca3D m'aide si je bloque dans le logiciel."),

"7_a_Moment d'une force : cours et test": ("Je calcule l'effet de rotation d'une force.", [
  "calculer un <b>moment</b> avec le <b>bras de levier</b> ;",
  "utiliser le <b>théorème de Varignon</b> ;",
  "écrire un <b>torseur</b> d'action mécanique."],
  "Je fais le test <b>seul</b>. J'ouvre le corrigé seulement quand le professeur le dit."),
"7_b_Torseurs, statique, frottements": ("J'applique le principe fondamental de la statique.", [
  "isoler un solide et faire le <b>bilan des actions</b> ;",
  "appliquer le <b>PFS</b> (somme des forces et des moments = 0) ;",
  "tenir compte du <b>frottement</b> (loi de Coulomb)."], None),
"7_c_TP de statique": ("Je mesure des efforts sur un système réel.", [
  "<b>mesurer</b> un effort ou un couple ;",
  "le <b>calculer</b> avec le PFS ou le <b>simuler</b> ;",
  "comparer les résultats et <b>analyser les écarts</b>."],
  "Je fais <b>le TP donné par le professeur</b>. Pour les écarts, j'utilise la méthode de la partie 7_d."),
"7_d_Rappels maths, synthèse, analyse des écarts": ("Je consolide les outils de la statique.", [
  "utiliser les <b>vecteurs</b>, la <b>trigonométrie</b> et le <b>produit vectoriel</b> ;",
  "savoir si un effort est une <b>force</b> ou un <b>moment</b> ;",
  "<b>analyser un écart</b> entre réel, simulé et attendu."], None),
"7_e_Évaluations corrigées": ("Je corrige mon devoir.", [
  "comprendre mes <b>erreurs</b> ;",
  "refaire les questions ratées."], None),

"8_Dynamique": ("Je relie les efforts au mouvement.", [
  "appliquer le <b>PFD</b> en translation (F = m·a) et en rotation (C = J·α) ;",
  "vérifier qu'une pièce <b>résiste</b> : contrainte, flèche, coefficient de sécurité."], None),

"9_a_Systèmes asservis : cours": ("Je découvre les systèmes qui se corrigent tout seuls.", [
  "faire la différence entre <b>boucle ouverte</b> et <b>boucle fermée</b> ;",
  "repérer la <b>consigne</b>, l'<b>erreur</b> et le <b>retour</b> sur un schéma bloc ;",
  "connaître les systèmes du <b>1er</b> et du <b>2e ordre</b>."], None),
"9_b_Systèmes asservis : TD": ("Je m'entraîne sur les schémas blocs et les courbes.", [
  "compléter un <b>schéma bloc</b> ;",
  "lire une <b>réponse à un échelon</b> : stabilité, erreur, temps de réponse à 5 %."], None),
"9_c_TP1 Régulation thermique": ("Je modélise une régulation de température.", [
  "construire un modèle dans <b>Simulink</b> ;",
  "comparer la boucle ouverte et la <b>boucle fermée</b> ;",
  "régler le système pour respecter le cahier des charges."], None),
"9_d_TP2 Volant G27": ("J'étudie la réponse d'un système asservi réel.", [
  "relever la <b>réponse temporelle</b> du volant ;",
  "identifier un modèle du <b>2e ordre</b> ;",
  "comparer mesure et simulation."], None),
"9_e_TP4 Pilote : codeur et hystérésis": ("J'étudie le capteur du pilote automatique.", [
  "expliquer le fonctionnement d'un <b>codeur incrémental</b> ;",
  "comprendre le rôle de l'<b>hystérésis</b>."], None),
"9_f_TP5 Pilote + voilier": ("Je valide un modèle de bateau asservi.", [
  "lire un <b>diagramme de Bode</b> ;",
  "tracer une <b>réponse indicielle</b> ;",
  "étudier le système en <b>boucle fermée</b>."], None),
"9_g_TP6 Balancier": ("J'asservis un balancier avec Arduino.", [
  "câbler et programmer le balancier ;",
  "régler un correcteur pour le stabiliser."], None),
"9_h_Révision bac": ("Je me prépare à l'épreuve écrite.", [
  "traiter un <b>sujet de bac</b> sur l'asservissement ;",
  "me corriger avec le corrigé et le barème."],
  "Je traite le sujet <b>en temps limité</b>, comme le jour du bac, avant d'ouvrir la correction."),
"9_i_Synthèse": ("Je retiens l'essentiel de l'asservissement.", [
  "connaître fonction de transfert, 1er et 2e ordre, erreurs, stabilité ;",
  "connaître <b>Bode</b> et les correcteurs <b>PID</b>."], None),

"10_Diagramme d'état (SED)": ("Je décris un système avec des états.", [
  "lire un <b>diagramme d'état</b> : états, transitions, événements ;",
  "construire le diagramme d'état d'un système réel."], None),

"11_a_Lancement : le sécateur électrique": ("Je découvre le problème de la séquence.", [
  "décrire le fonctionnement du <b>sécateur électrique</b> ;",
  "repérer où l'énergie est <b>redressée</b> et <b>commandée</b>."], None),
"11_b_Interrupteurs parfaits : cours, TD et TP": ("Je commande l'énergie avec des interrupteurs électroniques.", [
  "connaître la <b>diode</b>, le <b>transistor bipolaire</b> et le <b>MOSFET</b> ;",
  "dire si un interrupteur est <b>ouvert</b> ou <b>fermé</b> ;",
  "commander un moteur (TP ouvre-porte de garage)."], None),

"12_a_Alimenter": ("Je découvre les sources d'énergie.", [
  "citer les <b>sources d'alimentation</b> (réseau, batterie, panneau solaire…) ;",
  "comparer leurs avantages et inconvénients."], None),
"12_b_Distribuer": ("Je commande l'énergie envoyée à un moteur.", [
  "faire la différence entre commande <b>tout ou rien</b> et commande <b>variable</b> ;",
  "comprendre le <b>hacheur</b> et le <b>rapport cyclique</b>."], None),
"12_c_Convertir et transmettre": ("Je transforme l'énergie électrique en mouvement.", [
  "connaître le <b>moteur à courant continu</b> (MCC) et le <b>moteur asynchrone</b> (MAS) ;",
  "faire un <b>bilan de puissance</b> et calculer un <b>rendement</b>."],
  "Il y a beaucoup de TD : je fais ceux donnés par le professeur, puis je me corrige."),
"12_d_TP": ("Je mesure les puissances sur un système réel.", [
  "<b>mesurer</b> tensions, courants, vitesses ;",
  "calculer des <b>puissances</b> et un <b>rendement</b> ;",
  "comparer avec un <b>modèle</b>."],
  "Je fais <b>le TP donné par le professeur</b>."),
"12_e_Projet : ressources IoT": ("Je prépare mon projet d'objet connecté.", [
  "comprendre ce qu'est l'<b>IoT</b> ;",
  "programmer une carte <b>micro:bit</b> ou un <b>ESP32-CAM</b> ;",
  "envoyer des données sur un réseau ou sur Internet."],
  "Je suis les activités dans l'ordre des numéros. Les annexes m'aident si je bloque."),

"13_a_Présentation": ("Je découvre le TP de tri des déchets par IA.", [
  "expliquer le problème du <b>tri des déchets</b> ;",
  "dire ce que l'<b>IA</b> peut apporter."], None),
"13_b_IA : cours et synthèse": ("Je comprends comment une machine apprend.", [
  "décrire un <b>système microprogrammé</b> ;",
  "expliquer le principe du <b>machine learning</b> (apprentissage à partir d'exemples)."], None),
"13_c_TP Tri IA — Dobot et HuskyLens": ("Je fais trier des objets par un robot avec une caméra IA.", [
  "faire <b>apprendre</b> des objets à la caméra <b>HuskyLens</b> ;",
  "programmer le <b>Dobot</b> pour trier selon ce que voit la caméra."], None),
"13_d_Ressources IA": ("Je vais plus loin sur l'IA.", [
  "approfondir l'<b>intelligence artificielle</b> et le <b>machine learning</b>."], None),
}
