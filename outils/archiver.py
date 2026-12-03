#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Remplace dans index.html les liens PDF (Drive) par les pages HTML converties
et range le PDF d'origine dans les Archives, par séquence et sous-partie.
Usage : python3 outils/archiver.py   (idempotent)
Table REMPLACE : id Drive -> (page HTML, nouveau sous-titre)
"""
import json, os, re, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX = os.path.join(ROOT, "index.html")

REMPLACE = {
 # Séquence 2
 "15PkjfBo0sgGWAFQfwkf51tK8_uYzGAId": ("seq02/13_Exercice_Pilote_TP30_cinematique.html", "Exercice à rendre : phases du mouvement, modèle en 2 phases, équations horaires, comparaison avec la simulation — graphe interactif"),
 "1yvalLNBFviPuLBOrlBDI535Gw8BHp3bl": ("seq02/14_TP_Dobot_Sujet_37A_fidelite_positionnement.html", "Sujet d'épreuve pratique : performances attendue, mesurée et simulée — calculs automatiques"),
 "1Uu4-ThGnxvo8Fjyg2RfvHSaWfpml4leG": ("seq02/15_TP_Dobot_Dossier_ressources_37A.html", "Mise en marche DobotStudio, protocole du comparateur, paramètres du moteur pas à pas"),
 "162F2fxVWbQ9_CFjeM3wztLd6uAV660lN": ("seq02/16_Doc_ressource_Volant_G27.html", "Architecture, rapport de réduction, équations horaires, vitesse moyenne ou instantanée — graphe interactif"),
 "1WwdGyyiCjlp92wOlWjoFzkGVXpiLxwGK": ("seq02/17_Synthese_Cinematique_graphique.html", "Mouvements, trajectoires, vitesses, composition, équiprojectivité, CIR"),
 "1lkzW5KMTSBfh4cHM9TCDyoFf-ylW03-3": ("seq02/18_Methodes_graphiques_animees.html#equi", "Tracé animé étape par étape"),
 "1DSVxqGleOXbtK9fqshESOf6wGhCIrUmD": ("seq02/18_Methodes_graphiques_animees.html#verin", "Tracé animé étape par étape"),
 "1_6IubVrB5tU4Td20HH1Sxzq2A5FLA0S9": ("seq02/18_Methodes_graphiques_animees.html#glissement", "Tracé animé étape par étape"),
 "1BFnGYRZhqXEycup0iihEixJ7uBhy2pk3": ("seq02/18_Methodes_graphiques_animees.html#triangle", "Tracé animé étape par étape"),
 # Séquence 3
 "13-aX8ro75lqsXyOVIUC17XXAZEXBp3Im": ("seq03/01_Cours_CAN_CNA.html", "Numérisation, quantum, résolution, CNA — simulateur de bits et calculateurs CAN / CNA"),
 "1NNK6ec64sFxjOivjuSY-iFVD1RUmeKZZ": ("seq03/02_TD_CAN_CNA.html", "3 exercices + problème de la cuve sous pression — réponses vérifiées dans la page"),
 "1hBf8Y5AqLVaMpppPEQi9YOABwGtoChTw": ("seq03/03_Situation_declenchante_Imprimante_3D.html", "Fonctionnement d'une imprimante 3D et chaîne d'information du plateau chauffant"),
 "1jQ7J3bKTFVLnHxiS08C6aHv4gxDFZ8t_": ("seq03/03b_Mini_projet_Imprimante_3D.html", "Capteur LM35, CAN 10 bits de l'Arduino, simulation Tinkercad avec TMP36 — simulateur"),
 "1dGm3OL82EwgZ7lqF8oSJ9rXbD1vvJqz5": ("seq03/06_TP4_Pilote_surcharge.html", "Détection de surcharge : signal HE1, période et charge, algorigramme — courbe de tendance automatique"),
 "1u5WxncBOLhpLKWu4X4P_fCLmxaTkJH1g": ("seq03/07_Activite_Chaine_information.html", "27 questions en binôme, avec liens vers la synthèse"),
 "1sshXDWeN4hI5sgw7a5RpJ_GmnRO03f1K": ("seq03/08_Synthese_Ingenierie_systeme.html", "Chaîne d'information (acquérir, coder, traiter, restituer, communiquer) et chaîne de puissance — hacheur interactif"),
 "1McbyVD3hUlVcDm8JnyCAx9yB64_mfaiz": ("seq03/04_Cours_Signaux_periodiques.html", "Période, fréquence, valeurs moyenne et efficace, déphasage — générateur de signaux"),
 "1C8Ld4YKrnDspuBGA5iGXssgsh8EA4NAc": ("seq03/05_TD_Signaux.html", "7 exercices sur oscillogrammes — réponses vérifiées dans la page"),
 "17OpBuxPQA7qYu_xiPxAlFOGuLhbD5sCV": ("seq03/09_Cours_Detecteurs.html", "Position, inductif, capacitif, photoélectrique, ILS — questionnaire de choix"),
 "1dFk8LciYANrW0-bqhHiZw4V-EkJI-edc": ("seq03/10_Cours_Codeurs.html", "Choisir un codeur incrémental ou absolu : exemples résolus, calculateur, exercices"),
 "1iHd-z5rhwZfP05R7c7xcz8N1g2AZa9Hk": ("seq03/11_TP5_Pilote_capteurs.html", "Montage bâbord/tribord, sens de déplacement, capteurs HE1/HE2 — signaux animés"),
 "1UOIX50E1u6Ov76EQFO5qiX2GWdHz6jWp": ("seq03/12_Fiches_a_retenir.html#signaux", "Fiche interactive"),
 "1SwIA4ZF4EstRjs4n2CkBqeQ-oKDP7N39": ("seq03/12_Fiches_a_retenir.html#capteurs", "Fiche interactive"),
 "1rmo52ZdNS6ql3jGOKk0x9zdhKbUJaS1Y": ("seq03/12_Fiches_a_retenir.html#classif", "Fiche interactive"),
 "19T0j9FX_ZQfk1rP0H_oGwXqFQJof46FG": ("seq03/12_Fiches_a_retenir.html#capteur", "Fiche interactive"),
 "1LMTn7jDvchxg87_Dyie9_zx-DdC_POe5": ("seq03/12_Fiches_a_retenir.html#codeurs", "Fiche interactive"),
 "10PqAqqbN7uqAt3kB7MaMt7HDOtbp_k_s": ("seq03/12_Fiches_a_retenir.html#can", "Fiche interactive"),
 "1torGQgsRO6R1rxo4Ij75q_cOgDEUC9oS": ("seq03/12_Fiches_a_retenir.html#spectre", "Fiche interactive : fondamental et harmoniques"),
 "1AofuGDhIAQZAFGX-30GqIxs--BnGDD3h": ("seq03/12_Fiches_a_retenir.html#modul", "Fiche interactive : AM et FM animées"),
 "1uHVQ0FBFK36t1fzr9zD7xV3eqZ7aT_ww": ("seq03/12_Fiches_a_retenir.html#antenne", "Fiche interactive : calcul de la longueur d'onde"),
 # Séquence 4
 "1nMPV_NuNEMg6dZtuKU1tbiFdIHH7imz7": ("seq04/01_Activite_decouverte_reseaux.html", "9 animations vidéo et 21 questions — modèle OSI à remettre dans l'ordre"),
 "1f2BaUUSPlHuGe2nKI_dvWNmN2GpyIVzd": ("seq04/02_Cours_Reseaux.html", "Classification, topologies animées, modèle OSI, composants, adressage — calculateur IP"),
 "19GhIQL2US1BU7w9LqCNEZVfxYEiIXI-8": ("seq04/03_TD_Reseaux_adressage_IP.html", "Binaire ↔ décimal, classes, réseau d'un lycée — réponses vérifiées dans la page"),
 "1qp3aB3Mv_uS6yhKeJO39A9VcOByP0rwX": ("seq04/04_TD_Telesurveillance_trolleybus.html", "Localisation des bus, plan d'adressage 10.0.y.z /22 — réponses vérifiées dans la page"),
 "1h8K2r0jWI1-WruiGFr7lgg4D83Zkejpk": ("seq04/05_TP_Packet_Tracer_niveau1.html", "Deux PC en pair à pair : IP, MAC, ping, PDU en mode simulation"),
 "1PtGiFlJRXS7LyMFpFMXT2ymWv0_Iq_Ek": ("seq04/06_TP_Packet_Tracer_niveau2.html", "Routeur et passerelle, Wi-Fi, interconnexion, services HTTP et DNS"),
 "1UipIt8XhlccIDbf6zdNmAuVUEYGLmPtx": ("seq04/07_TP5_Volant_G27_reseau.html", "Client/serveur, Wireshark, ASCII, réels IEEE 754 — convertisseurs intégrés"),
 "1hlgXuUJBcYpbyq4-1I0xMRY7-F3gB20p": ("seq04/08_TP_AppInventor_initiation.html", "Première application, puis « piloter une lampe » — blocs à reproduire"),
 "1mwxiJhgoqesTvx51zhwGZH_bf9IyKiAo": ("seq04/09_TP_AppInventor_Bluetooth.html", "Smartphone → HC-05 → Arduino → LED : application, programme et câblage"),
 "1NLjDpR0nPUm3pvDVaRt54RwcYg5JhT6x": ("seq04/10_Fiches_reseaux.html#synth", "Fiche"),
 "1bgvisXLiv_CjvGecEKJjcOUpJ_C-r8Wd": ("seq04/10_Fiches_reseaux.html#r1", "Fiche"),
 "1Qhp6ue-vLDOHJHcRVST74CAr29A65l2p": ("seq04/10_Fiches_reseaux.html#r2", "Fiche"),
 "13fcLVlwmrsQs91pAbEdTdmbs1u5xcZVz": ("seq04/10_Fiches_reseaux.html#r3", "Fiche"),
 "1lN_ZSPc-y0XIaf3OxVwyWEV280LcpjvE": ("seq04/10_Fiches_reseaux.html#r4", "Fiche"),
 "1rQiiRFHtl8gnRSQdkaxXhEA0wwkKv54F": ("seq04/10_Fiches_reseaux.html#iot", "Fiche"),
 # Séquence 5
 "1Uly3rhFCpgwDtYN5IoKn3ID-j4nJcBbl": ("seq05/01_Cours_Transmission_donnees.html", "Codages NRZ, NRZI, Manchester, débit, modes, bus — encodeur et trame UART interactifs"),
 "1jspotTH4zca_GTITXjWEZu1XecwFymaT": ("seq05/02_TD_Bus_transmission.html#tondeuse", "ASCII et trame UART avec parité — réponses vérifiées dans la page"),
 "1K4EOvIs9VLFpG2i34yVmY9u4mUCY3koN": ("seq05/02_TD_Bus_transmission.html#lunettes", "Carte magnétique ISO 2, alphabet 5 bits, RS-232 — réponses vérifiées dans la page"),
 "11AAgyla4zusOE9mfY7phzOc1IkYPTH_z": ("seq05/02_TD_Bus_transmission.html#toit", "Sonde hygrométrique, CAN 13 bits, registre — réponses vérifiées dans la page"),
 "11dOAyC_aVvl37P_r_c_Y8zeKt41dd06M": ("seq05/02_TD_Bus_transmission.html#projecteur", "Bus DMX512 : adressage, mot TILT, durée de trame — réponses vérifiées dans la page"),
 "1v19GyAomTeKRFpkWie14rIML7fwdNloT": ("seq05/02_TD_Bus_transmission.html#triode", "Centrale inertielle, RS232, temps de réaction — réponses vérifiées dans la page"),
 "1jwPyc9qfOMJ2lRXNOvtkSmjA1clQSqVl": ("seq05/07_Cours_Bus_I2C.html", "Structure et protocole START / adresse / ACK / STOP — chronogramme pas à pas"),
 "19llgmPW9Vy4vJYNSEvO1cZ8j1-kbVBJO": ("seq05/08_TP_Pilote_bus_CAN.html", "Arbitrage, signaux CANH/CANL, trames SimNet — simulateurs d'arbitrage et de stuffing"),
 "10VE88d4Jn6j9wX_dfp5XO9gvVuiC5hEh": ("seq05/09_Ressources_bus_CAN.html", "Présentation, arbitrage, signaux et trame du bus CAN"),
 "1SB-YoLHRuyUEACJNCjtHClA42WQPiWWB": ("seq05/09_Ressources_bus_CAN.html#releve", "Relevé d'une trame du pilote TP32 (cap 181°)"),
 "197z65G-q39qsFjP3LH6r7EUjqYAyJMDX": ("seq05/10_Cours_Algorithmie.html", "Algorithme, algorigramme, pseudo-code, structures en Python et Arduino"),
 "1MijjzlA_6iR-SX-2qgCOFa8vkPV9a1to": ("seq05/11_TD_Algorithmie.html", "Porte de garage, chemin de la gare, état de l'eau, lave-linge"),
 "17Xj1e3EI6TMaWSLrcagZa_OZvbq393tr": ("seq05/10_Cours_Algorithmie.html#struct", "Les structures de base (pseudo-code, Python, Arduino)"),
 "10nPS0nO89Jl3KB-3OddF-z3EJZgcykQJ": ("seq05/10_Cours_Algorithmie.html#struct", "Structures et équivalents Python / Arduino"),
 "1q65PznP2hILZG1-e2ntcWsQTKyNst-vy": ("seq05/13_Cours_Numeration.html", "Bases 2, 10, 16 et changements de base — convertisseur pas à pas"),
 "19asWem0mKm0hTD6kfKq8JxdomCxH2RTY": ("seq05/14_TD_Numeration.html", "Tableau des bases, conversions — réponses vérifiées dans la page"),
 "18gklkED41qZwE1dLZ6Z-NsYWigm19bTV": ("seq05/15_Exercices_Numeration.html", "6 exercices de conversion et message ASCII à décoder"),
 "1Ltvrg6zQ2YxvQHCi3_Pz8vxC5e-hmef9": ("seq05/16_TP_Capteur_ultrasons.html", "HC-SR04 + Arduino : principe, montage, programme — simulateur de l'écho"),
# Séquence 6
 "1_MhPqcB62xcdZHo92D_jJQ3GrYV4OQVu": ("seq06/00_Cours_Schema_cinematique_liaisons.html#def", "Définitions, contacts, degrés de liberté — page interactive"),
 "1Dqy0-MMeHmJi071gaNwSAhebj6CSQ6Nx": ("seq06/00_Cours_Schema_cinematique_liaisons.html#etapes", "CEC, graphe, schéma cinématique, méthode en 3 étapes"),
 "11f-DYOEYRHoOfIxdhKgolXsEDqSVCQDk": ("seq06/00_Cours_Schema_cinematique_liaisons.html#liaisons", "Tableau des 11 liaisons avec symboles et ddl"),
 "1DZB8pS7uWMNAElcVumDQ__6Vi5EWocui": ("seq06/03_Activite_decouverte_liaisons.html", "6 exercices guidés sur NewECligne — réponses vérifiées"),
 "139YSKs1vqImrQnh7ni7UyETtzCpUcMxL": ("seq06/01_TD_Modelisation_liaisons_cinematiques.html#bride", "CEC, graphe et schéma de la bride — dans le TD interactif"),
 "1RfbY5hB9u5hXvvPmH0bn59qDYvm6D1cx": ("seq06/01_TD_Modelisation_liaisons_cinematiques.html#dobot", "Dobot, étau, prothèse — dans le TD interactif"),
 "1uz4IrlOyNdIZ8-hDmbKreMOgc-J6o2Ix": ("seq06/02_TP_Liaisons_cinematiques.html#pilote", "CEC, graphe et schéma du pilote — page interactive"),
 "1pH_FAQDhDto4wiUT_RCfk2rDzVTfcl9z": ("seq06/02_TP_Liaisons_cinematiques.html#astrolab", "Rapports de réduction et écarts — calculs vérifiés"),
 "1Cz36RZtoQ4EMlfXp_VdEHizSozEO-mSi": ("seq06/02_TP_Liaisons_cinematiques.html#meca3d", "Méthode Méca3D pas à pas"),
# Séquence 9
 "1u5uLzusFBkaUttaxJ2dZ8Gvotdui6NlO": ("seq09/00_Cours_Systemes_asservis.html", "Boucle ouverte / fermée, SLCI, 1er et 2e ordre — cours animé"),
 "14m5cfQrU_G1tpt0CsNIhV9fsyjapb-hq": ("seq09/04_Synthese_Asservissement.html#boucle", "Précision, stabilité, rapidité — page de synthèse"),
 "15-0unYSet4B4Ph0ZyxnxyQUjoWoszlOt": ("seq09/12_TP1bis_Chauffage_maison.html", "Présentation de la ressource et TP chauffage"),
 "175GtyBgUh119C9HkPElsoh9zCwMojK12": ("seq09/04_Synthese_Asservissement.html", "Fiche à retenir interactive"),
 "1igmWJGZR3mXhDCslmqtGpgccsdJTuto2": ("seq09/03_TD_Asservissement_Schemas_blocs_et_courbes.html", "Schémas-blocs et courbes — réponses vérifiées"),
 "12l4iZVMiCrZlhFhXLijvH9vze-uVCssn": ("seq09/11_TD_Pilote_bateau_PI8000.html", "Schéma-blocs, SLCI, boucle du safran, performances"),
 "1JnBbrpNNFidJVb-MES9fyey3qzrqN5-U": ("seq09/06_TP1_Regulation_thermique_correction_interactive.html", "Trois modèles Simulink commentés — page interactive"),
 "1aVi5hypjeEXs-3dy3-Tod2KbdpzX0oWT": ("seq09/12_TP1bis_Chauffage_maison.html", "Simulink : boucle ouverte, boucle fermée, consommation — courbe du coût"),
 "1dP3p7YLQg7JbcFniQPi41dLjHi5thup-": ("seq09/07_TP2_Volant_SSI_systeme_asservi.html", "Réponse temporelle du volant — page interactive"),
 "1m8Df4nJwLT9UNSBBWcAD51TVeS9aONTy": ("seq09/07_TP2_Volant_SSI_systeme_asservi.html", "Boucle ouverte, boucle fermée — page interactive"),
 "1AIr3lPiHgIBW3Xsxsdf0oecvLsi9tBsX": ("seq09/08_TP4_Pilote_TP11_codeur_hysteresis_correction.html", "Effet Hall, codeur, hystérésis — page interactive"),
 "1IJihJDaCnzfKfQU1pXZJFAOD93Tqajpd": ("seq09/08_TP4_Pilote_TP11_codeur_hysteresis_correction.html#a2", "Tableaux et diagrammes à remplir dans la page"),
 "1rJfZZQfp6xYoZMjCSQIOGwa7CFS03Ib0": ("seq09/01_TP_Asservissement_TP12_Pilote_voilier.html", "Bode, réponse indicielle, boucle fermée — page interactive"),
 "1nyxDnbRDFHBFoWFOJzJuzZaYwafYyk7X": ("seq09/01_TP_Asservissement_TP12_Pilote_voilier.html#a1", "Le modèle du voilier — dans le TP interactif"),
 "1KFfeu2iNcSPPN62c5pC89Ue2Y8hV7S37": ("seq09/01_TP_Asservissement_TP12_Pilote_voilier.html#a1", "Diagramme de Bode commenté — dans le TP interactif"),
 "1St639iXjsDAA-5JZ_gOaglU0VoFGV5v7": ("seq09/13_TP6_Balancier_PID.html", "Programmes Arduino / Python, réglage P, I, D + simulateur"),
 "1YQtreAlk-ZGtFb5guJFT6rBP55kUQqt3": ("seq09/14_TD02_Revision_systemes_asservis.html", "15 exercices de révision — réponses numériques vérifiées"),
# Séquence 10
 "1OrcY-O8DOXhCvRE-NRoVXRGQIJk-gOOR": ("seq10/01_Cours_Diagramme_d_etat.html", "États, transitions, entry/do/exit, composites, orthogonaux — simulateur de lampe"),
 "1OHXj6K57F2pxkoD3FQkfFemayNIHNu40": ("seq10/02_TD_SED.html", "Métro-câble, éolienne, machine Emuage — réponses vérifiées"),
 "1cB5IBmnrQQbSXjMxzX1lZI3gtc_kL8RC": ("seq10/03_TP_Volant_prise_d_origine.html", "Codeur incrémental animé, précision, diagramme de prise d'origine"),
# Séquence 11
 "1SJW0FnuJGOsBXp5G07_YE-Rg7MeYepto": ("seq11/01_Cours_Interrupteurs_parfaits.html#secateur", "Schéma du sécateur et rôle des transistors"),
 "1awSo4zzcZAS5XHPPBwZb8RQUgbmL5P8x": ("seq11/01_Cours_Interrupteurs_parfaits.html", "Diode, relais, bipolaire, MOSFET — simulateur bloqué / passant"),
 "1bsx0L1xvIuf5wVBv3sMFTk3QYf7L3qfr": ("seq11/02_TD_Interrupteurs.html#diode", "4 exercices dont le redresseur — réponses vérifiées, chronogrammes tracés"),
 "11w3buzs0e6GrBwVchkshKvc7ztkIsQ2C": ("seq11/02_TD_Interrupteurs.html#bipolaire", "NPN et PNP en commutation — réponses vérifiées"),
 "1OlxIUQqEzl6cBuSLZoCxUZ3YIzsAwj3Q": ("seq11/02_TD_Interrupteurs.html#mosfet", "Canal N et canal P en commutation — réponses vérifiées"),
 "1Yj-BSJft_1KuohPlosZNua9OL-GixhmU": ("seq11/03_TP_Ouvre_porte_garage.html", "Simulation Matlab de l'interface de puissance — tableaux à remplir"),
 "1agw8FZNaAmhn4tGPeiL1TpSMvMWZgiNw": ("seq11/01_Cours_Interrupteurs_parfaits.html#synthese", "Tableau à retenir : diode, relais, bipolaire, MOSFET"),
 "1qBB80crHY7nUHD6jvxjYFutsB7yz_AGo": ("seq11/01_Cours_Interrupteurs_parfaits.html#distribuer", "Pourquoi un préactionneur : chaîne d'information → puissance"),
# Séquence 12
 "1wJK9RvTKYc8tpzY53LX0tg6WxzzZPOle": ("seq12/01_Cours_Sources_alimentation.html#alimenter", "Signaux continus et périodiques, mono et triphasé, puissances — calculateurs"),
 "1OzW6djjHBvmctFFpEmJ_VhIlDSdAbjSF": ("seq12/02_Activite_decouverte_energies.html", "42 questions guidées par des vidéos, réponses dans la page"),
 "1TxFoNxyrCFG3tVKTocLOkEMdYghnFrLa": ("seq12/01_Cours_Sources_alimentation.html#energie", "Formes, sources, production et stockage de l'énergie"),
 "1mThpP0UjMEoZVlsE7wWusKZfEvEdxgAs": ("seq12/03_Cours_Distribuer.html#tor", "Relais et contacteur — calcul vérifié"),
 "159p6ird84_30aYjVcUOZfHdFLLc7GIfl": ("seq12/03_Cours_Distribuer.html#variable", "Hacheur, pont en H, variateur MLI — simulateurs"),
 "1GLhDizaw_rXxCJp4wWztRSvq_fR95-2k": ("seq12/04_TD_Convoyeur_copeaux.html", "Réducteur, moteur, sécurité — réponses vérifiées"),
 "1mjL8pAyZFfrXc5xD5Usfg4vQVQqMP_T6": ("seq12/03_Cours_Distribuer.html#convertisseurs", "Les 4 convertisseurs et la MLI"),
 "1NcUPfcS0h95KJvWDtht502dTykDJonlr": ("seq12/05_Cours_Convertir.html#lancement", "Vidéos MCC et MAS + questionnaire"),
 "1Edj0HTKJDhruEZzGvNdJ04Cs_sNtK3bo": ("seq12/05_Cours_Convertir.html#energetique", "Travail, puissance, énergies, rendement"),
 "1LVs-uW_7UU9vzXXOT8cri_mUWcADFpEy": ("seq12/05_Cours_Convertir.html#mcc", "MCC et MAS — calculateurs"),
 "168kaTMFAkn14r7FAVvQSmpN1WJX49-DA": ("seq12/06_TD_Machines.html#mcc", "Broche à graver, grue, treuil — réponses vérifiées"),
 "1bC48oP0pLN_ToHXr9M39SBSVuQVo3X04": ("seq12/06_TD_Machines.html#treuil", "Bilan de puissance et choix du moteur — réponses vérifiées"),
 "1z-ssm4lFH65tD8WdQiNmF-9E1J84sLq_": ("seq12/06_TD_Machines.html#levage", "Moteur et variateur — réponses vérifiées"),
 "1rkZC6ww4nfKmc80iSK5NS1NDfrYWjFes": ("seq12/06_TD_Machines.html#ascenseur", "Puissances avec contrepoids — réponses vérifiées"),
 "1DeXWxD9ud_o7UxWaJZahP25Q3-mKQhtT": ("seq12/06_TD_Machines.html#radio", "Moteur, variateur et codeur — réponses vérifiées"),
 "1r7QZZFmg9-MG-XchEKjkCZoOFOBlgBCB": ("seq12/05_Cours_Convertir.html#machines", "MCC, MAS, pas à pas, synchrone, universel"),
 "1ok9QrZNnPApE1IFwXFLu4M7GVkQoFaPX": ("seq12/05_Cours_Convertir.html#transmissions", "Fiche transmissions de puissance"),
 "1-hbVyBoulsB4sQWHnXA2RSqt4Ffn1iX3": ("seq12/07_TP_Aspirateur_autonome.html", "Vitesse et couple du Roomba — calculs vérifiés"),
 "154iaAyrs7_v3I0YVtEuu0prHcLslSqB9": ("seq12/08_TP_Batteur_melangeur.html", "Mesures et rendements de la chaîne de puissance"),
 "1qx9Geja5Dohv8Q9FsT3eGqH1aSPVDg4m": ("seq12/09_TP8_Rendement_pilote.html", "Rendement de chaque fonction du pilote — tableaux à remplir"),
 "1PwlEBR9SdtYdoeXrbMPqJ-Ci8rZ1neZ8": ("seq12/10_TP_Pont_en_H.html", "Demi-pont et pont complet du pilote TP32"),
 "13qm3VaDfTJbW21QBaVr3uMuRJY3OTAl0": ("seq12/11_Projet_IoT_Ressources.html#iot", "Objet connecté, IoT, M2M, domaines d'application"),
 "1NF8POr_zqpbjM83c1Fs2ML1NQZ6wM7vK": ("seq12/11_Projet_IoT_Ressources.html#activation", "Le parcours du projet en 9 étapes"),
 "1xbaEmwIZvHYxq7amXYt0I99Je25IsMiF": ("seq12/11_Projet_IoT_Ressources.html#act2", "Programmes PGR11 / PGR12 commentés"),
 "1ouXsFIzcDESHOl9zkPsOtS1eR98bm01p": ("seq12/11_Projet_IoT_Ressources.html#act3", "Température sur ThingSpeak — programmes"),
 "1blDm2LPSUFSEGtMQbYehKz1yksM51qaI": ("seq12/11_Projet_IoT_Ressources.html#annexes", "Carte micro:bit V1 / V2"),
 "1RF5OHFBt4ZYXDWrjIHHwb-Fg4SbtAxbb": ("seq12/11_Projet_IoT_Ressources.html#annexes", "Carte Kitronik Compact Robotics"),
 "1_3m1TY8ygI96fFxaeHC7wtZW1I6DpzTV": ("seq12/11_Projet_IoT_Ressources.html#annexes", "Programme CameraWebServer commenté"),
 "1iKO8nb-rCow24c4jLjgVs7t8RJ613QTv": ("seq12/11_Projet_IoT_Ressources.html#act5", "Modifier le programme pour créer un point d'accès"),
 "1UhbbbWIo9IWuQ7iuqraKZRtJMmL5US-C": ("seq12/11_Projet_IoT_Ressources.html#act6", "Webcam ESP32-CAM sur Internet avec e-mail"),
 "1p8RBFrhDaWeWysgmAwaGl1qvmt0K45_W": ("seq12/11_Projet_IoT_Ressources.html#reseaux", "Supports, adresses IP, TCP/UDP, encapsulation"),
 "1NwYF3upsUutLS7HwFyUBnbnG14jt5530": ("seq12/11_Projet_IoT_Ressources.html#go", "Web 1.0 à 4.0, enjeux et sobriété numérique"),
# Séquence 13
 "1ucXkfhaQ1skw2oRUg_lblZLSZDpnus9e": ("seq13/01_Cours_Systemes_microprogrammes.html", "Microcontrôleur, micro:bit, langages, Python — simulateur et exercices"),
 "1Rza3OOQZK1HYpYjmlA4E6HlZijWm5ToJ": ("seq13/02_Synthese_IA.html", "IA, machine learning, deep learning — simulateur d'apprentissage"),
 "10xIjhdGSXvODX_gWhvJx6gV-NNV-ubhs": ("seq13/03_TP1_HuskyLens.html", "Apprentissage d'objets et programme micro:bit à compléter"),
 "1gDtsTDCRXSCaDGZ2Zw88n4EnJgGVeVnf": ("seq13/04_TP2_Dobot_tri.html", "Bras Dobot + caméra IA : chaîne de tri"),
 "1-KlHqcPrpQ1e9DiH-h9REQ5Y73-TVzU7": ("seq13/02_Synthese_IA.html#ia", "Types d'IA et repères historiques"),
 "1Ch5Kh7yaURhwWxQhr1zB3hW5E06wuKw7": ("seq13/02_Synthese_IA.html#mlfiche", "Machine learning, réseaux de neurones, deep learning"),
# Projet 12h et Grand oral
 "1sBdTuO3IMRChjWTNbGRSPm_nhE5xuCn2": ("projet12h/01_Projet_12h_consignes.html", "Mission, livrables, soutenance, planning — listes à cocher"),
 "1fqXbXl98CfAxAcx0wsaJqaIpirCEa_WR": ("grandoral/01_Grand_oral_fiches.html", "Choisir ses questions, stress, temps 1 — minuteur et listes à cocher"),
 "19kAlHUDJyByxfFcxvqp91TF-eo_dHC48": ("grandoral/01_Grand_oral_fiches.html#epreuve", "Déroulement de l'épreuve"),
}

src = open(IDX, encoding="utf-8").read()
js = re.search(r"const S=\[[\s\S]*?\n\];", src).group(0)
S = json.loads(subprocess.check_output(["node", "-e", js.replace("const S", "global.S") + ";process.stdout.write(JSON.stringify(S))"]))
arch = next(s for s in S if s["id"] == "archives")
deja = {r[3] for r in arch["p"]}
# anciens groupes d'archives -> nom de sous-partie
for r in arch["p"]:
    if r[5] == "Séquence 2 — Cinématique":
        r[5] = "Séquence 2 — 2_d_TP"

n = 0
for s in S:
    if s["id"] == "archives":
        continue
    for r in s["p"]:
        m = re.search(r"drive\.google\.com/file/d/([^/]+)", r[3])
        if not m or m.group(1) not in REMPLACE:
            continue
        page, sous = REMPLACE[m.group(1)]
        old = r[3]
        if old not in deja:
            arch["p"].append([r[0], r[1] + " (ancien PDF)", f"Remplacé par la page « {r[1]} »", old, 0, (f"Séquence {s['n']} — {r[5]}" if s["id"].startswith("seq") else f"{s['t']} — {r[5]}")])
            deja.add(old)
        r[2], r[3], r[4] = sous, page, 1
        n += 1

# tri des archives par séquence puis sous-partie (ordre stable)
def cle(r):
    m = re.match(r"Séquence (\d+) — (\d+)_?([a-z])?", r[5])
    return (int(m.group(1)), m.group(3) or "") if m else (99, "")
arch["p"].sort(key=cle)

def fmt(s):
    head = {k: v for k, v in s.items() if k != "p"}
    h = json.dumps(head, ensure_ascii=False)[:-1]
    rows = ",\n".join("  " + json.dumps(r, ensure_ascii=False) for r in s["p"])
    return " " + h + ",p:[\n" + rows + "]}"

newS = "const S=[\n" + ",\n".join(fmt(s) for s in S) + "\n];"
src = src.replace(js, newS)
open(IDX, "w", encoding="utf-8").write(src)
print(n, "liens remplacés ;", len(arch["p"]), "documents en archives")
