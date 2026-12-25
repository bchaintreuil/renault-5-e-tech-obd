#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Découverte et identification des calculateurs 11 bits (CAN 500 kbit/s)
d'une Renault 5 E-Tech, via un adaptateur ELM327 Bluetooth basse consommation
(vLinker iCar Pro 2S, annoncé « IOS-Vlink »).

Étape 1, sondage : Tester Present (3E 00) puis lecture 22 F1A0 envoyés à chaque
    adresse 700..7FF, en écoutant toutes les réponses 7xx. L'identifiant CAN de la réponse donne
    l'adresse de réponse du calculateur.
Étape 2, identification : pour chaque paire trouvée, lecture (service 22) des
    DID d'identification F011, F18A, F187, F188, F191, F194, F195, F197, F1A0,
    F190, F18C.

Étape 3, PIDs normalisés : masques de support du Mode 01 (01 00, 01 20...) en
    adresse diffusée, en 11 bits (7DF) puis en 29 bits (18DB33F1), puis lecture
    de chaque PID annoncé en notant quel calculateur répond.

Lecture seule : uniquement les services UDS 3E (Tester Present) et 22
(ReadDataByIdentifier), et le Mode 01 de l'OBD-II (données courantes). Aucun service d'écriture, de session, de routine ni
d'effacement de défauts.

Le script tourne sans aucune interaction. Par défaut, le VIN (F190) et le
numéro de série (F18C) sont masqués dans tous les fichiers produits ;
--montrer-prives les écrit en clair (ne pas publier ces fichiers).

Usage :
    python3 identifier_ecus_11bits.py
    python3 identifier_ecus_11bits.py --simulation     (essai sans voiture)
    python3 identifier_ecus_11bits.py --aide
"""
from __future__ import annotations

import argparse
import asyncio
import csv
import datetime as dt
import re
import sys
from pathlib import Path

# --------------------------------------------------------------------------
# Constantes
# --------------------------------------------------------------------------

# Codes de sortie
OK = 0
ERR_INTROUVABLE = 2      # adaptateur absent ou occupé par une autre application
ERR_CONNEXION = 3        # connexion BLE ou dialogue ELM impossible
ERR_BUS = 4              # bus CAN muet (contact coupé ?)
ERR_INTERROMPU = 5       # arrêt demandé (Ctrl-C) : résultats partiels écrits

# Initialisation de l'ELM327 (séquence décrite dans docs/fr/03-11-bit-bus.md).
# ATAT0 est ajouté pour que le délai ATST soit toujours respecté en entier,
# ce qui laisse le temps à plusieurs calculateurs de répondre à la même requête.
INIT = ["ATE0", "ATL0", "ATS1", "ATH1", "ATSP6", "ATCAF1", "ATAT0"]
INIT_INDISPENSABLES = {"ATH1", "ATSP6"}

# Requêtes de sondage envoyées à chaque adresse. Un calculateur peut rester
# muet à 3E 00 (l'airbag 752 l'a fait lors d'un passage) : la lecture 22 F1A0 (VDIAG, réponse courte)
# rattrape ceux-là. Lecture seule dans les deux cas.
SONDES = ["3E00", "22F1A0"]

ST_SONDAGE = 0x19        # 25 x 4 ms = 100 ms d'écoute par requête
ST_LECTURE = 0x64        # 100 x 4 ms = 400 ms
ST_LONG = 0xFF           # 1 020 ms, pour les réponses « en attente » (7F 22 78)

# DID d'identification lus à l'étape 2, dans l'ordre demandé.
DIDS = [
    ("F011", "Nom réseau Renault"),
    ("F18A", "Fournisseur"),
    ("F187", "Référence pièce"),
    ("F188", "Numéro de logiciel"),
    ("F191", "Numéro de matériel"),
    ("F194", "Logiciel fournisseur"),
    ("F195", "Version du logiciel"),
    ("F197", "Nom du système"),
    ("F1A0", "VDIAG"),
    ("F190", "VIN"),
    ("F18C", "Numéro de série"),
]
DIDS_PRIVES = {"F190", "F18C"}

# Les calculateurs 11 bits déjà connus (docs/fr/02-ecus.md).
CONNUS = {
    (0x70C, 0x700): "IDM-CDM, dynamique intégrée",
    (0x714, 0x734): "MIU, multimédia",
    (0x723, 0x735): "FRRAD, radar avant",
    (0x73F, 0x761): "VSP, bruiteur piétons",
    (0x742, 0x762): "EPS, direction assistée",
    (0x743, 0x763): "TDB, combiné",
    (0x744, 0x764): "HVAC, climatisation",
    (0x745, 0x765): "UCH, habitacle (BCM)",
    (0x74D, 0x76D): "USM / UPC-EMM",
    (0x74E, 0x76E): "Sonar de stationnement",
    (0x752, 0x772): "Airbag-SRS",
    (0x799, 0x7B9): "HFM, accès mains libres",
    (0x7AA, 0x7AD): "WCGS, chargeur à induction",
    (0x7CA, 0x7DA): "DCM, boîtier télématique",
    (0x7D8, 0x7C8): "PLC-PLGW, modem CPL de charge",
    (0x7DC, 0x7DD): "FCAM, caméra frontale",
    (0x7F1, 0x7F9): "répondeur non identifié",
}

# Sigles de la table d'adressage Renault (ddt4all) pour les paires jamais vues :
# simple indice affiché si l'une d'elles répond.
CANDIDATS = {
    (0x7C5, 0x7C4): "e-shifter", (0x786, 0x7A6): "DMS, modes de conduite",
    (0x746, 0x726): "SCCM, colonne de direction",
    (0x708, 0x728): "DIU-MID, afficheur", (0x756, 0x776): "Superviseur-DCDC",
    (0x719, 0x739): "VCCU, contrôleur de charge", (0x75A, 0x77E): "PEB, électronique de puissance",
    (0x785, 0x7A5): "INSULATOR, passerelle CAN", (0x78A, 0x7D7): "CSHV, sécurité haute tension",
    (0x788, 0x7A8): "SR, enregistreur d'événements", (0x7C7, 0x7D3): "SIB, interface sécurisée",
    (0x70B, 0x72B): "DDR, enregistreur de diagnostic", (0x705, 0x725): "DDCM, porte conducteur",
    (0x706, 0x726): "PDCM, porte passager", (0x711, 0x731): "Chauffage additionnel",
    (0x712, 0x732): "Audio", (0x716, 0x736): "LDCM, porte gauche", (0x717, 0x737): "RDCM, porte droite",
    (0x750, 0x770): "HFCK, kit mains libres", (0x751, 0x771): "HLS, feux de route",
    (0x780, 0x7A0): "C-Box, connectivité", (0x78B, 0x7AB): "AFBCU, carrosserie additionnel",
    (0x79F, 0x7A7): "Commandes au volant", (0x7C6, 0x7D1): "WSU, pare-brise",
    (0x7CD, 0x7CF): "Module d'ingénierie", (0x7D6, 0x7D2): "AAM / BAC",
    (0x7E2, 0x7EA): "LNG", (0x711, 0x701): "Nav2 / SOUND / ASBM", (0x714, 0x704): "Tuner Box",
    (0x7C6, 0x7C7): "TransAxle Control Unit", (0x79C, 0x79D): "Tachygraphe",
    (0x74F, 0x757): "Capteur de batterie 12 V", (0x792, 0x793): "BCB, chargeur",
    (0x79B, 0x7BB): "LBC, batterie de traction", (0x7E4, 0x7EC): "EVC, superviseur",
}

NRC = {
    0x10: "rejet général", 0x11: "service non supporté", 0x12: "sous-fonction non supportée",
    0x13: "longueur ou format incorrect", 0x14: "réponse trop longue",
    0x21: "occupé, réessayer", 0x22: "conditions non remplies",
    0x31: "requête hors plage (DID absent)", 0x33: "accès sécurisé refusé",
    0x78: "réponse en attente", 0x7E: "sous-fonction non supportée dans la session active",
    0x7F: "service non supporté dans la session active",
}

# Caractéristiques BLE connues des adaptateurs ELM327 (notification, écriture).
# Elles sont essayées en premier ; sinon toutes les paires plausibles le sont.
UUID_BASE = "0000{}-0000-1000-8000-00805f9b34fb"
PAIRES_CONNUES = [
    (UUID_BASE.format("fff1"), UUID_BASE.format("fff2")),
    (UUID_BASE.format("2af0"), UUID_BASE.format("2af1")),
    (UUID_BASE.format("ffe1"), UUID_BASE.format("ffe1")),
    ("bef8d6c9-9c21-4c9e-b632-bd58c1009f9f", "bef8d6c9-9c21-4c9e-b632-bd58c1009f9f"),
    ("6e400003-b5a3-f393-e0a9-e50e24dcca9e", "6e400002-b5a3-f393-e0a9-e50e24dcca9e"),
]
SERVICES_STANDARD = {UUID_BASE.format(x) for x in ("1800", "1801", "180a", "180f")}


class ArretScript(Exception):
    """Erreur attendue : message lisible et code de sortie, sans trace Python."""

    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


class DelaiDepasse(Exception):
    pass


def dire(texte=""):
    print(texte, flush=True)


# --------------------------------------------------------------------------
# Dialogue ELM327 (indépendant du transport)
# --------------------------------------------------------------------------

class Elm:
    def __init__(self, journal):
        self.envoyer = None          # coroutine (bytes) -> None, fournie par le transport
        self._tampon = bytearray()
        self._pret = asyncio.Event()
        self._journal = journal
        self.recu_hors_commande = 0  # octets reçus sans qu'on ait rien demandé

    def recevoir(self, donnees):
        """Appelé par le transport à chaque paquet reçu."""
        self._tampon.extend(donnees)
        if b">" in donnees:
            self._pret.set()

    def vider(self):
        self._tampon.clear()
        self._pret.clear()

    def en_attente(self):
        return len(self._tampon)

    async def cmd(self, texte, attente=3.0, prive=False):
        """Envoie une commande, attend l'invite « > », rend les lignes reçues."""
        self.vider()
        await self.envoyer((texte + "\r").encode("ascii"))
        try:
            await asyncio.wait_for(self._pret.wait(), attente)
        except asyncio.TimeoutError:
            self._journal.ecrire(texte, ["<pas d'invite après %.1f s>" % attente])
            raise DelaiDepasse(texte)
        brut = self._tampon.decode("ascii", "replace").replace(">", "").replace("\x00", "")
        lignes = [l.strip() for l in re.split(r"[\r\n]+", brut)]
        lignes = [l for l in lignes if l and l.upper() != texte.upper()]
        self._journal.ecrire(texte, ["[masqué]"] if prive else lignes)
        return lignes

    async def cmd_ok(self, texte, indispensable=True):
        """Commande AT dont on attend « OK »."""
        lignes = await self.cmd(texte)
        ok = any("OK" in l.upper() for l in lignes)
        if not ok and indispensable:
            raise ArretScript(ERR_CONNEXION, "L'adaptateur a refusé la commande %s (réponse : %s)."
                              % (texte, " | ".join(lignes) or "vide"))
        return ok


class Journal:
    """Journal brut des échanges ELM (commande, réponses), horodaté."""

    def __init__(self):
        self.lignes = []

    def ecrire(self, commande, reponses):
        h = dt.datetime.now().strftime("%H:%M:%S.%f")[:-3]
        self.lignes.append("%s  %-12s %s" % (h, commande, " | ".join(reponses)))

    def note(self, texte):
        self.lignes.append("# " + texte)


# --------------------------------------------------------------------------
# Analyse des trames CAN et réassemblage ISO-TP
# --------------------------------------------------------------------------

RE_TRAME = re.compile(r"^([0-7][0-9A-F]{2})((?:[0-9A-F]{2}){1,8})$")
ERREURS_ELM = ("CAN ERROR", "BUS ERROR", "BUFFER FULL", "UNABLE TO CONNECT", "BUS BUSY",
               "FB ERROR", "DATA ERROR", "RX ERROR", "LV RESET", "ERR", "STOPPED")


def trames(lignes):
    """Lignes ELM (ATH1) -> liste de (identifiant, octets). Le reste est ignoré."""
    res = []
    for l in lignes:
        m = RE_TRAME.match(l.replace(" ", "").upper())
        if m:
            res.append((int(m.group(1), 16), bytes.fromhex(m.group(2))))
    return res


def erreur_elm(lignes):
    for l in lignes:
        u = l.upper()
        for e in ERREURS_ELM:
            if u.startswith(e):
                return u
    return None


def reassembler(liste, ident):
    """Réassemble les messages ISO-TP émis par un identifiant.
    Rend une liste de (octets, complet)."""
    messages = []
    en_cours = None  # [octets, longueur attendue]
    for i, d in liste:
        if i != ident or not d:
            continue
        type_ = d[0] >> 4
        if type_ == 0:                      # trame unique
            n = d[0] & 0x0F
            messages.append((bytes(d[1:1 + n]), len(d) >= 1 + n and n > 0))
        elif type_ == 1 and len(d) >= 2:    # première trame
            if en_cours:
                messages.append((bytes(en_cours[0]), False))
            en_cours = [bytearray(d[2:]), ((d[0] & 0x0F) << 8) | d[1]]
        elif type_ == 2 and en_cours:       # trame suivante
            en_cours[0].extend(d[1:])
            if len(en_cours[0]) >= en_cours[1]:
                messages.append((bytes(en_cours[0][:en_cours[1]]), True))
                en_cours = None
    if en_cours:
        messages.append((bytes(en_cours[0]), False))
    return messages


def en_texte(octets):
    """ASCII lisible si toute la donnée l'est (hors bourrage), sinon chaîne vide."""
    utile = octets.strip(b"\x00\xff ")
    if utile and all(0x20 <= b <= 0x7E for b in utile):
        return utile.decode("ascii")
    return ""


def hexa(octets):
    return " ".join("%02X" % b for b in octets)


def nom_nrc(code):
    return "%02X %s" % (code, NRC.get(code, "code inconnu"))


def nom_paire(req, rep):
    if (req, rep) in CONNUS:
        return "connu : " + CONNUS[(req, rep)]
    if (req, rep) in CANDIDATS:
        return "NOUVEAU, candidat table Renault : " + CANDIDATS[(req, rep)]
    return "NOUVEAU, absent des tables"


# --------------------------------------------------------------------------
# Étapes
# --------------------------------------------------------------------------

async def initialiser(elm, etat):
    try:
        lignes = await elm.cmd("ATZ", attente=6.0)
    except DelaiDepasse:
        lignes = []
    await asyncio.sleep(0.3)
    try:
        lignes = await elm.cmd("ATI") or lignes
    except DelaiDepasse:
        raise ArretScript(ERR_CONNEXION, "L'adaptateur ne répond plus après ATZ.")
    etat["version"] = " ".join(lignes)
    for c in INIT:
        if not await elm.cmd_ok(c, indispensable=c in INIT_INDISPENSABLES):
            dire("  Attention : %s non accepté, on continue." % c)
    try:
        etat["tension"] = " ".join(await elm.cmd("ATRV"))
    except DelaiDepasse:
        etat["tension"] = "?"
    dire("Adaptateur : %s, tension lue : %s" % (etat["version"], etat["tension"]))


async def sonder(elm, etat, debut, fin, passes):
    """Étape 1 : chaque sonde sur chaque adresse, écoute de tous les 7xx."""
    await elm.cmd_ok("ATST%02X" % ST_SONDAGE)
    await elm.cmd_ok("ATCF700")
    await elm.cmd_ok("ATCM700")
    attente = ST_SONDAGE * 0.004 + 3.0
    trouves = etat["sondage"]  # (req, rep) -> dict
    erreurs_de_suite = 0
    for passe in range(1, passes + 1):
        dire("Étape 1 : sondage %s de %03X à %03X (passe %d/%d)" % (" + ".join(SONDES), debut, fin, passe, passes))
        for req in range(debut, fin + 1):
            await elm.cmd_ok("ATSH%03X" % req)
            for sonde in SONDES:
                service = int(sonde[:2], 16)
                lignes = await elm.cmd(sonde, attente=attente)
                err = erreur_elm(lignes)
                if err:
                    erreurs_de_suite += 1
                    etat["erreurs"].append("%03X %s : %s" % (req, sonde, err))
                    if erreurs_de_suite >= 5 and not trouves:
                        raise ArretScript(ERR_BUS, "Le bus CAN ne répond pas (%s cinq fois de suite). "
                                          "Vérifier que le contact est mis et l'adaptateur bien enfoncé." % err)
                else:
                    erreurs_de_suite = 0
                for ident, d in trames(lignes):
                    if ident == req or len(d) < 3:
                        continue
                    if d[0] >> 4 == 0 and d[1] == service + 0x40:
                        genre = "positif"
                    elif d[0] >> 4 == 1 and d[2] == service + 0x40:
                        genre = "positif (plusieurs trames)"
                    elif len(d) >= 4 and d[1] == 0x7F and d[2] == service:
                        genre = "refus %s" % nom_nrc(d[3])
                    else:
                        if d[0] >> 4 != 2:      # les trames de suite d'une réponse longue sont normales
                            etat["autres_trames"].append("%03X %s -> %03X %s" % (req, sonde, ident, hexa(d)))
                        continue
                    nouveau = (req, ident) not in trouves
                    v = trouves.setdefault((req, ident), {"sondes": {}, "trame": hexa(d)})
                    if v["sondes"].get(sonde, "refus 78").startswith("refus 78"):
                        v["sondes"][sonde] = genre   # une vraie réponse remplace « en attente »
                    v["genre"] = " ; ".join("%s %s" % (k, v["sondes"][k]) for k in SONDES if k in v["sondes"])
                    if nouveau:
                        dire("  %03X -> %03X  %s %s  [%s]" % (req, ident, sonde, genre, nom_paire(req, ident)))
            if req % 0x20 == 0x1F:
                dire("  ... %03X atteint, %d paire(s) trouvée(s)" % (req, len(trouves)))
    etat["sondage_termine"] = True


async def lire_did(elm, rep, did, prive):
    """Lit un DID. Rend (statut, nrc, données, note)."""
    did_octets = bytes.fromhex(did)

    async def essai(st):
        lignes = await elm.cmd("22" + did, attente=st * 0.004 + 4.0, prive=prive)
        return lignes, reassembler(trames(lignes), rep)

    lignes, messages = await essai(ST_LECTURE)
    utiles = [m for m in messages if not (len(m[0]) >= 3 and m[0][0] == 0x7F and m[0][2] == 0x78)]
    if messages and not utiles:
        # Réponse « en attente » seule : on relit avec un délai d'écoute long.
        await elm.cmd_ok("ATST%02X" % ST_LONG)
        try:
            lignes, messages = await essai(ST_LONG)
        finally:
            await elm.cmd_ok("ATST%02X" % ST_LECTURE)
        utiles = [m for m in messages if not (len(m[0]) >= 3 and m[0][0] == 0x7F and m[0][2] == 0x78)]
        if messages and not utiles:
            return "en_attente", 0x78, b"", "seule la réponse « en attente » est arrivée"
    if not utiles:
        err = erreur_elm(lignes)
        return ("erreur", None, b"", err) if err else ("sans_reponse", None, b"", "")
    m, complet = utiles[-1]
    if len(m) >= 3 and m[0] == 0x7F and m[1] == 0x22:
        return "refus", m[2], b"", nom_nrc(m[2])
    if len(m) >= 3 and m[0] == 0x62 and m[1:3] == did_octets:
        return ("ok" if complet else "incomplet"), None, m[3:], ("" if complet else "réponse tronquée")
    return "inattendu", None, m, "réponse inattendue"


async def identifier(elm, etat, montrer_prives):
    """Étape 2 : lecture des DID d'identification de chaque paire trouvée."""
    paires = sorted(etat["sondage"])
    if not paires:
        return
    dire("Étape 2 : identification de %d paire(s), %d DID chacune" % (len(paires), len(DIDS)))
    await elm.cmd_ok("ATST%02X" % ST_LECTURE)
    for req, rep in paires:
        await elm.cmd_ok("ATSH%03X" % req)
        await elm.cmd_ok("ATCRA%03X" % rep)
        # Contrôle de flux explicite, pour les réponses sur plusieurs trames.
        await elm.cmd_ok("ATFCSH%03X" % req, indispensable=False)
        await elm.cmd_ok("ATFCSD300000", indispensable=False)
        await elm.cmd_ok("ATFCSM1", indispensable=False)
        lus = []
        for did, libelle in DIDS:
            prive = did in DIDS_PRIVES and not montrer_prives
            statut, nrc, donnees, note = await lire_did(elm, rep, did, prive)
            # VDIAG est un octet numérique : jamais de décodage ASCII.
            texte = "" if did == "F1A0" else en_texte(donnees)
            ligne = {"requete": "%03X" % req, "reponse": "%03X" % rep,
                     "calculateur": nom_paire(req, rep), "did": did, "libelle": libelle,
                     "statut": statut, "nrc": "" if nrc is None else "%02X" % nrc,
                     "note": note, "octets": len(donnees),
                     "hex": hexa(donnees), "texte": texte}
            if prive and donnees:
                ligne["hex"] = ""
                ligne["texte"] = "[masqué, %d octets]" % len(donnees)
            etat["identification"].append(ligne)
            if statut == "ok":
                lus.append("%s=%s" % (did, ligne["texte"] or ligne["hex"]))
        dire("  %03X -> %03X  %s" % (req, rep, " ; ".join(lus) or "aucun DID lu"))
    etat["identification_terminee"] = True


async def remettre_en_etat(elm):
    """Retour aux réglages par défaut de l'adaptateur (au mieux)."""
    for c in ("ATFCSM0", "ATCRA", "ATD"):
        try:
            await elm.cmd(c, attente=2.0)
        except Exception:
            return


# --------------------------------------------------------------------------
# Étape 3 : PIDs normalisés (OBD-II, Mode 01)
# --------------------------------------------------------------------------

# Les deux bus où une requête OBD-II diffusée peut aboutir. Sur cette voiture,
# l'OBD-II légal répond en 29 bits (18DB33F1) ; le 11 bits (7DF) est essayé aussi.
BUS_OBD = [
    {"nom": "11 bits", "protocole": "ATSP6", "entete": ["ATSH7DF"], "requete": "7DF", "long_id": 3},
    {"nom": "29 bits", "protocole": "ATSP7", "entete": ["ATCP18", "ATSHDB33F1"], "requete": "18DB33F1",
     "long_id": 8},
]
MASQUES_MODE01 = [0x00, 0x20, 0x40, 0x60, 0x80, 0xA0, 0xC0]
ST_MODE01 = 0x32         # 50 x 4 ms = 200 ms d'écoute par requête

NOMS_PID = {
    0x01: "État des moniteurs depuis l'effacement des défauts", 0x03: "État du circuit carburant",
    0x04: "Charge moteur calculée", 0x05: "Température du liquide de refroidissement",
    0x0C: "Régime moteur", 0x0D: "Vitesse du véhicule", 0x11: "Position du papillon",
    0x1C: "Norme OBD respectée", 0x1F: "Durée depuis le démarrage",
    0x21: "Distance parcourue témoin allumé", 0x2F: "Niveau de carburant",
    0x30: "Démarrages depuis l'effacement des défauts", 0x31: "Distance depuis l'effacement des défauts",
    0x33: "Pression atmosphérique", 0x41: "État des moniteurs sur ce cycle",
    0x42: "Tension du module de commande", 0x45: "Position relative du papillon",
    0x46: "Température de l'air ambiant", 0x49: "Position de la pédale d'accélérateur D",
    0x4A: "Position de la pédale d'accélérateur E", 0x4D: "Durée de roulage témoin allumé",
    0x4E: "Durée depuis l'effacement des défauts", 0x51: "Type de carburant",
    0x5B: "Durée de vie restante de la batterie hybride ou de traction",
    0x5C: "Température de l'huile moteur", 0x61: "Couple demandé par le conducteur",
    0x62: "Couple moteur réel", 0x63: "Couple moteur de référence",
    0x7F: "Durée de fonctionnement du moteur", 0x8E: "Couple de frottement moteur",
    0x9A: "Données du système hybride ou électrique, tension et courant de batterie",
    0xA6: "Odomètre",
}


def trames_obd(lignes, long_id):
    """Comme trames(), pour un identifiant de 3 (11 bits) ou 8 (29 bits) chiffres."""
    res = []
    for l in lignes:
        s = l.replace(" ", "").upper()
        if len(s) < long_id + 2 or (len(s) - long_id) % 2 or re.search(r"[^0-9A-F]", s):
            continue
        res.append((s[:long_id], bytes.fromhex(s[long_id:])))
    return res


def reponses_mode01(lignes, long_id, pid):
    """Rend {répondeur: octets de données} pour une requête 01 <pid>."""
    liste = trames_obd(lignes, long_id)
    res = {}
    for ident in sorted(set(i for i, _ in liste)):
        for m, complet in reassembler(liste, ident):
            if len(m) >= 2 and m[0] == 0x41 and m[1] == pid:
                res[ident] = (bytes(m[2:]), complet)
    return res


async def mode01(elm, etat):
    """Étape 3 : masques de support du Mode 01 en adresse diffusée, puis lecture
    de chaque PID annoncé, en notant quel identifiant répond. Lecture seule."""
    dire("Étape 3 : PIDs normalisés (Mode 01)")
    resultat = etat["mode01"]
    # Retour au contrôle de flux et aux filtres automatiques après l'étape 2.
    for c in ("ATFCSM0", "ATCRA", "ATAR"):
        await elm.cmd_ok(c, indispensable=False)
    await elm.cmd_ok("ATST%02X" % ST_MODE01)
    attente = ST_MODE01 * 0.004 + 4.0
    try:
        for bus in BUS_OBD:
            if not await elm.cmd_ok(bus["protocole"], indispensable=False):
                resultat["notes"].append("%s : protocole refusé par l'adaptateur" % bus["nom"])
                continue
            for c in bus["entete"]:
                await elm.cmd_ok(c, indispensable=False)
            await elm.cmd_ok("ATAR", indispensable=False)
            supportes = {}          # répondeur -> ensemble de PIDs annoncés
            for base in MASQUES_MODE01:
                lignes = await elm.cmd("01%02X" % base, attente=attente)
                rep = reponses_mode01(lignes, bus["long_id"], base)
                if base == 0 and not rep:
                    resultat["notes"].append("%s (requête %s) : aucune réponse à 01 00 (%s)"
                                             % (bus["nom"], bus["requete"], " | ".join(lignes) or "vide"))
                    break
                for ident, (d, _) in rep.items():
                    resultat["lignes"].append({"bus": bus["nom"], "requete": bus["requete"],
                                               "repondeur": ident, "pid": "%02X" % base,
                                               "nom": "Masque des PIDs %02X à %02X" % (base + 1, base + 0x20),
                                               "octets": len(d), "hex": hexa(d)})
                    for n in range(min(len(d), 4) * 8):
                        if d[n // 8] & (0x80 >> (n % 8)):
                            supportes.setdefault(ident, set()).add(base + 1 + n)
            if not supportes:
                continue
            a_lire = sorted(set().union(*supportes.values()) - set(b for b in MASQUES_MODE01) - {0xE0})
            dire("  %s : %s ; %d PID à lire" % (bus["nom"], " ; ".join(
                "%s annonce %d PID" % (i, len(p)) for i, p in sorted(supportes.items())), len(a_lire)))
            for pid in a_lire:
                lignes = await elm.cmd("01%02X" % pid, attente=attente)
                rep = reponses_mode01(lignes, bus["long_id"], pid)
                attendus = [i for i, p in sorted(supportes.items()) if pid in p]
                for ident in sorted(set(attendus) | set(rep)):
                    d, complet = rep.get(ident, (b"", True))
                    resultat["lignes"].append({
                        "bus": bus["nom"], "requete": bus["requete"], "repondeur": ident,
                        "pid": "%02X" % pid, "nom": NOMS_PID.get(pid, ""),
                        "octets": len(d),
                        "hex": (hexa(d) + ("" if complet else " (tronqué)")) if ident in rep
                        else "(annoncé, pas de réponse)"})
    finally:
        # Retour au bus 11 bits, comme au début.
        await elm.cmd_ok("ATSP6", indispensable=False)
    resultat["termine"] = True


# --------------------------------------------------------------------------
# Fichiers de sortie
# --------------------------------------------------------------------------

def ecrire_sorties(etat, journal, dossier, horodatage, montrer_prives):
    dossier.mkdir(parents=True, exist_ok=True)
    base = "identification-11bits-" + horodatage
    f_sondage = dossier / (base + "-sondage.csv")
    f_csv = dossier / (base + ".csv")
    f_resume = dossier / (base + "-resume.txt")
    f_journal = dossier / (base + "-journal-elm.log")
    f_mode01 = dossier / (base + "-mode01.csv")

    with open(f_sondage, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["requete", "reponse", "reponse_sondage", "trame", "calculateur"])
        for (req, rep), v in sorted(etat["sondage"].items()):
            w.writerow(["%03X" % req, "%03X" % rep, v["genre"], v["trame"], nom_paire(req, rep)])

    champs = ["requete", "reponse", "calculateur", "did", "libelle", "statut", "nrc", "note",
              "octets", "hex", "texte"]
    with open(f_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=champs)
        w.writeheader()
        w.writerows(etat["identification"])

    r = []
    r.append("Identification des calculateurs 11 bits, Renault 5 E-Tech")
    r.append("Date : %s" % etat["debut"])
    r.append("Adaptateur : %s (%s), tension lue : %s"
             % (etat.get("adaptateur", "?"), etat.get("version", "?"), etat.get("tension", "?")))
    r.append("Plage sondée : %03X à %03X, %d passe(s), sondes : %s"
             % (etat["plage"][0], etat["plage"][1], etat["passes"], " + ".join(SONDES)))
    if not etat.get("sondage_termine"):
        r.append("ATTENTION : sondage interrompu, résultats partiels.")
    elif not etat.get("identification_terminee") and etat["sondage"]:
        r.append("ATTENTION : identification interrompue, résultats partiels.")
    if not montrer_prives:
        r.append("VIN (F190) et numéro de série (F18C) masqués.")
        if etat["mode01"]["lignes"]:
            r.append("Les valeurs du Mode 01 (kilométrage...) ne le sont pas : ne pas publier ce fichier.")
    else:
        r.append("ATTENTION : ce fichier contient le VIN et les numéros de série. Ne pas le publier.")
    paires = sorted(etat["sondage"])
    nouvelles = [p for p in paires if p not in CONNUS]
    absents = [p for p in sorted(CONNUS) if p not in etat["sondage"]]
    r.append("")
    r.append("%d paire(s) requête/réponse trouvée(s), dont %d nouvelle(s)." % (len(paires), len(nouvelles)))
    if etat.get("sondage_termine"):
        if absents:
            r.append("Calculateurs connus restés muets : "
                     + ", ".join("%03X/%03X (%s)" % (a, b, CONNUS[(a, b)]) for a, b in absents))
        else:
            r.append("Les %d adresses connues ont toutes répondu." % len(CONNUS))
    multi = {}
    for req, rep in paires:
        multi.setdefault(req, []).append(rep)
    for req, reps in sorted(multi.items()):
        if len(reps) > 1:
            r.append("La requête %03X fait répondre plusieurs identifiants : %s."
                     % (req, ", ".join("%03X" % x for x in reps)))
    par_paire = {}
    for l in etat["identification"]:
        par_paire.setdefault((l["requete"], l["reponse"]), []).append(l)
    for req, rep in paires:
        r.append("")
        r.append("%03X -> %03X   [%s]   sondage : %s"
                 % (req, rep, nom_paire(req, rep), etat["sondage"][(req, rep)]["genre"]))
        for l in par_paire.get(("%03X" % req, "%03X" % rep), []):
            if l["statut"] == "ok":
                valeur = l["texte"] if l["texte"] else "hex " + l["hex"]
            elif l["statut"] == "sans_reponse":
                valeur = "(pas de réponse)"
            elif l["statut"] == "refus":
                valeur = "(refus : %s)" % l["note"]
            else:
                valeur = "(%s : %s) %s" % (l["statut"], l["note"], l["texte"] or l["hex"])
            r.append("    %s  %-20s : %s" % (l["did"], l["libelle"], valeur))
    m01 = etat["mode01"]
    if m01["lignes"] or m01["notes"]:
        with open(f_mode01, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["bus", "requete", "repondeur", "pid", "nom", "octets", "hex"])
            w.writeheader()
            w.writerows(m01["lignes"])
        r.append("")
        r.append("PIDs normalisés (Mode 01, requête diffusée)%s" % ("" if m01["termine"] else " : passe interrompue"))
        for n in m01["notes"]:
            r.append("    " + n)
        for l in m01["lignes"]:
            r.append("    %s  %s  01 %s  %-24s  %s" % (l["bus"], l["repondeur"], l["pid"], l["hex"], l["nom"]))
    if etat["autres_trames"]:
        r.append("")
        r.append("Autres trames 7xx vues pendant le sondage (ni réponse positive ni refus) :")
        r.extend("    " + t for t in etat["autres_trames"][:50])
    if etat["erreurs"]:
        r.append("")
        r.append("Erreurs signalées par l'adaptateur :")
        r.extend("    " + t for t in etat["erreurs"][:50])
    f_resume.write_text("\n".join(r) + "\n", encoding="utf-8")
    f_journal.write_text("\n".join(journal.lignes) + "\n", encoding="utf-8")
    fichiers = [f_resume, f_csv, f_sondage, f_journal]
    if m01["lignes"] or m01["notes"]:
        fichiers.append(f_mode01)
    return fichiers, "\n".join(r)


# --------------------------------------------------------------------------
# Transport Bluetooth basse consommation (bleak)
# --------------------------------------------------------------------------

def proprietes(car):
    return {p.lower() for p in car.properties}


def paires_candidates(services):
    """Toutes les paires (notification, écriture) plausibles, les connues d'abord."""
    notif, ecrit = [], []
    for s in services:
        if s.uuid.lower() in SERVICES_STANDARD:
            continue
        for c in s.characteristics:
            p = proprietes(c)
            if p & {"notify", "indicate"}:
                notif.append((s, c))
            if p & {"write", "write-without-response"}:
                ecrit.append((s, c))
    res, vues = [], set()

    def ajouter(cn, ce):
        cle = (cn.handle, ce.handle)
        if cle not in vues:
            vues.add(cle)
            res.append((cn, ce))

    for un, ue in PAIRES_CONNUES:
        for _, cn in notif:
            for _, ce in ecrit:
                if cn.uuid.lower() == un and ce.uuid.lower() == ue:
                    ajouter(cn, ce)
    for sn, cn in notif:            # même service d'abord
        for se, ce in ecrit:
            if sn.uuid == se.uuid:
                ajouter(cn, ce)
    for _, cn in notif:             # puis services différents
        for _, ce in ecrit:
            ajouter(cn, ce)
    return res


async def chercher_adaptateur(args):
    from bleak import BleakScanner
    motifs = [m.lower() for m in args.nom]
    dire("Recherche Bluetooth de l'adaptateur (%d s, noms contenant : %s)..."
         % (args.duree_scan, ", ".join(args.nom)))
    vus = await BleakScanner.discover(timeout=args.duree_scan, return_adv=True)
    trouves, noms = [], []
    for adresse, (appareil, annonce) in vus.items():
        nom = annonce.local_name or appareil.name or ""
        if nom:
            noms.append(nom)
        if args.adresse:
            if adresse.lower() == args.adresse.lower():
                trouves.append((annonce.rssi or -999, appareil, nom))
        elif any(m in nom.lower() for m in motifs):
            trouves.append((annonce.rssi or -999, appareil, nom))
    if not trouves:
        raise ArretScript(
            ERR_INTROUVABLE,
            "Adaptateur introuvable. Un adaptateur déjà connecté à une application ne s'annonce "
            "plus : fermer complètement Car Scanner et Pelican (sur l'iPhone comme sur le Mac), "
            "vérifier que l'adaptateur est alimenté (contact mis), puis relancer.\n"
            "Appareils Bluetooth vus : %s" % (", ".join(sorted(set(noms))) or "aucun"))
    trouves.sort(key=lambda t: -t[0])
    _, appareil, nom = trouves[0]
    dire("Adaptateur trouvé : %s (%s)" % (nom, appareil.address))
    return appareil, nom


async def ouvrir_ble(args, elm, etat):
    """Connexion, découverte des caractéristiques, vérification du dialogue ELM."""
    try:
        from bleak import BleakClient
    except ImportError:
        raise ArretScript(ERR_CONNEXION, "Le module bleak est absent : python3 -m pip install bleak")
    appareil, nom = await chercher_adaptateur(args)
    etat["adaptateur"] = nom
    client = BleakClient(appareil, timeout=20.0)
    await client.connect()
    try:
        candidates = paires_candidates(client.services)
        if not candidates:
            raise ArretScript(ERR_CONNEXION, "Aucune caractéristique de notification et d'écriture "
                              "trouvée sur l'adaptateur.")
        for cn, ce in candidates:
            sans_reponse = "write-without-response" in proprietes(ce)

            async def envoyer(donnees, ce=ce, sans_reponse=sans_reponse):
                for i in range(0, len(donnees), 20):
                    await client.write_gatt_char(ce, donnees[i:i + 20], response=not sans_reponse)

            elm.envoyer = envoyer
            elm.vider()
            try:
                await client.start_notify(cn, lambda _c, d: elm.recevoir(bytes(d)))
            except Exception as e:
                elm._journal.note("notification impossible sur %s : %s" % (cn.uuid, e))
                continue
            # Écoute passive : si des données arrivent sans qu'on ait rien envoyé,
            # une autre application pilote déjà l'adaptateur.
            await asyncio.sleep(1.0)
            if elm.en_attente() and not args.forcer:
                raise ArretScript(
                    ERR_INTROUVABLE,
                    "L'adaptateur émet des données sans qu'on lui ait rien demandé : une autre "
                    "application (Car Scanner, Pelican...) l'utilise. La fermer puis relancer "
                    "(ou --forcer pour passer outre).")
            try:
                lignes = await elm.cmd("ATI", attente=3.0)
            except DelaiDepasse:
                lignes = None
            except Exception as e:
                elm._journal.note("écriture impossible sur %s : %s" % (ce.uuid, e))
                lignes = None
            if lignes is not None:
                dire("Caractéristiques retenues : notification %s, écriture %s" % (cn.uuid, ce.uuid))
                elm._journal.note("notification %s, écriture %s" % (cn.uuid, ce.uuid))
                return client
            try:
                await client.stop_notify(cn)
            except Exception:
                pass
        raise ArretScript(ERR_CONNEXION, "L'adaptateur est connecté mais ne répond à aucune commande "
                          "ELM (%d paire(s) de caractéristiques essayée(s))." % len(candidates))
    except BaseException:
        await client.disconnect()
        raise


# --------------------------------------------------------------------------
# Simulateur (essai sans voiture ni Bluetooth)
# --------------------------------------------------------------------------

class Simulateur:
    """Imite un ELM327 et quelques calculateurs, pour vérifier le script."""

    def __init__(self, elm):
        self.elm = elm
        self.sh, self.cra = 0x7DF, None
        vin = b"VF1SIMULATION0001"
        self.ecus = {
            0x745: [(0x765, {"F011": b"RCONTBCM", "F18A": b"Continental", "F187": b"284B12345R",
                             "F1A0": b"\x0c", "F190": vin, "F18C": b"SERIE00012345"}, None)],
            0x7CA: [(0x7DA, {"F18A": b"Valeo", "F190": vin}, "attente")],
            0x73F: [(0x761, {"F18A": b"U2F"}, None), (0x7BF, {"F18A": b"DOUBLE"}, None)],
            0x7C5: [(0x7C4, {"F18A": b"NOUVEAU", "F197": b"e-shifter"}, "refus3E")],
            0x752: [(0x772, {"F18A": b"255414", "F1A0": b"\x04"}, "muet3E")],
        }

    async def envoyer(self, donnees):
        c = donnees.decode("ascii").strip().upper().replace(" ", "")
        lignes = self.traiter(c)
        texte = ("\r".join(lignes) + "\r\r>").encode("ascii")
        boucle = asyncio.get_running_loop()
        for i in range(0, len(texte), 20):
            boucle.call_soon(self.elm.recevoir, texte[i:i + 20])

    def traiter(self, c):
        if c == "ATZ":
            return ["", "ELM327 v2.3"]
        if c == "ATI":
            return ["ELM327 v2.3 (simulateur)"]
        if c == "ATRV":
            return ["12.4V"]
        if c.startswith("ATSH"):
            self.sh = int(c[4:], 16)
            return ["OK"]
        if c.startswith("ATCRA"):
            self.cra = int(c[5:], 16) if len(c) > 5 else None
            return ["OK"]
        if c in ("ATSP6", "ATSP7"):
            self.proto = int(c[-1])
            return ["OK"]
        if c.startswith("AT"):
            return ["OK"]
        if c.startswith("01"):
            if getattr(self, "proto", 6) != 7 or self.sh != 0xDB33F1:
                return ["NO DATA"]
            pid, res = int(c[2:4], 16), []
            obd = {"18 DA F1 DA": {0x0D: b"\x00", 0x42: b"\x35\x2A", 0xA6: b"\x00\x01\x86\xA0"},
                   "18 DA F1 DB": {0x5B: b"\xFF", 0x42: b"\x35\x10"}}
            for ident, pids in sorted(obd.items()):
                if pid % 0x20 == 0:
                    connus = set(pids) | set(b for b in range(0x20, max(pids) + 1, 0x20))
                    masque = 0
                    for q in connus:
                        if pid < q <= pid + 0x20:
                            masque |= 1 << (pid + 0x20 - q)
                    if pid == 0 or pid in connus:
                        res.append("%s 06 41 %02X %s" % (ident, pid, hexa(masque.to_bytes(4, "big"))))
                elif pid in pids:
                    res.append("%s %02X 41 %02X %s" % (ident, len(pids[pid]) + 2, pid, hexa(pids[pid])))
            return res or ["NO DATA"]
        res = []
        for rep, dids, mode in self.ecus.get(self.sh, []):
            if self.cra is not None and rep != self.cra:
                continue
            if c == "3E00" and mode == "muet3E":
                continue
            if c == "3E00":
                res.append("%03X 03 7F 3E 11" % rep if mode == "refus3E" else "%03X 02 7E 00" % rep)
            elif c.startswith("22"):
                did = c[2:6]
                if mode == "attente":
                    res.append("%03X 03 7F 22 78" % rep)
                if did not in dids:
                    res.append("%03X 03 7F 22 31" % rep)
                    continue
                m = bytes([0x62]) + bytes.fromhex(did) + dids[did]
                if len(m) <= 7:
                    res.append("%03X %02X %s" % (rep, len(m), hexa(m)))
                else:
                    res.append("%03X 1%X %02X %s" % (rep, len(m) >> 8, len(m) & 0xFF, hexa(m[:6])))
                    reste, n = m[6:], 1
                    while reste:
                        res.append("%03X 2%X %s" % (rep, n & 0xF, hexa(reste[:7].ljust(7, b"\xAA"))))
                        reste, n = reste[7:], n + 1
        return res or ["NO DATA"]


# --------------------------------------------------------------------------
# Programme principal
# --------------------------------------------------------------------------

def arguments():
    p = argparse.ArgumentParser(
        add_help=False,
        description="Découverte et identification des calculateurs 11 bits (lecture seule : 3E 00, 22 et Mode 01).")
    p.add_argument("--aide", "-h", action="help", help="affiche cette aide")
    p.add_argument("--nom", action="append", default=None, metavar="TEXTE",
                   help="fragment du nom Bluetooth de l'adaptateur (défaut : vlink ; répétable)")
    p.add_argument("--adresse", metavar="UUID", help="identifiant Bluetooth exact de l'adaptateur")
    p.add_argument("--duree-scan", type=int, default=10, metavar="S",
                   help="durée de la recherche Bluetooth en secondes (défaut : 10)")
    p.add_argument("--debut", type=lambda s: int(s, 16), default=0x700, metavar="HEX",
                   help="première adresse de requête (défaut : 700)")
    p.add_argument("--fin", type=lambda s: int(s, 16), default=0x7FF, metavar="HEX",
                   help="dernière adresse de requête (défaut : 7FF)")
    p.add_argument("--passes", type=int, default=1, help="nombre de passes de sondage (défaut : 1)")
    p.add_argument("--sortie", type=Path, default=Path(__file__).resolve().parent / "resultats",
                   metavar="DOSSIER", help="dossier des fichiers produits (défaut : ./resultats)")
    p.add_argument("--sans-mode01", action="store_true",
                   help="saute l'étape 3 (PIDs normalisés du Mode 01)")
    p.add_argument("--montrer-prives", action="store_true",
                   help="écrit le VIN et les numéros de série en clair (masqués par défaut)")
    p.add_argument("--forcer", action="store_true",
                   help="continue même si l'adaptateur semble utilisé par une autre application")
    p.add_argument("--simulation", action="store_true", help="essai sans voiture ni Bluetooth")
    a = p.parse_args()
    if a.nom is None:
        a.nom = ["vlink"]
    if not (0x700 <= a.debut <= a.fin <= 0x7FF):
        p.error("la plage doit rester entre 700 et 7FF")
    return a


async def principal(args):
    journal = Journal()
    elm = Elm(journal)
    maintenant = dt.datetime.now()
    etat = {"debut": maintenant.strftime("%d/%m/%Y %H:%M:%S"), "plage": (args.debut, args.fin),
            "passes": args.passes, "sondage": {}, "identification": [], "autres_trames": [],
            "erreurs": [], "mode01": {"lignes": [], "notes": [], "termine": False}}
    client = None
    code = OK
    message = None
    try:
        if args.simulation:
            elm.envoyer = Simulateur(elm).envoyer
            etat["adaptateur"] = "simulateur"
            dire("Mode simulation : aucun accès Bluetooth, calculateurs fictifs.")
        else:
            client = await ouvrir_ble(args, elm, etat)
        await initialiser(elm, etat)
        await sonder(elm, etat, args.debut, args.fin, args.passes)
        await identifier(elm, etat, args.montrer_prives)
        if not args.sans_mode01:
            await mode01(elm, etat)
    except ArretScript as e:
        code, message = e.code, str(e)
    except DelaiDepasse as e:
        code, message = ERR_CONNEXION, "L'adaptateur n'a pas répondu à la commande %s." % e
    except asyncio.CancelledError:
        code, message = ERR_INTERROMPU, "Arrêt demandé."
    except Exception as e:  # erreurs bleak, Bluetooth coupé, autorisation refusée...
        code = ERR_CONNEXION
        message = ("Erreur Bluetooth : %s: %s\nVérifier que le Bluetooth du Mac est activé et que "
                   "l'application qui lance le script (Terminal, iTerm...) est autorisée dans "
                   "Réglages Système > Confidentialité et sécurité > Bluetooth."
                   % (type(e).__name__, e))
    finally:
        if elm.envoyer is not None and code != ERR_INTROUVABLE:
            try:
                await asyncio.wait_for(remettre_en_etat(elm), 8.0)
            except BaseException:
                pass
        if client is not None:
            try:
                await asyncio.wait_for(client.disconnect(), 8.0)
            except BaseException:
                pass
    if message:
        dire("")
        dire("ARRÊT : " + message)
    if journal.lignes:
        fichiers = ecrire_sorties(etat, journal, args.sortie,
                                  maintenant.strftime("%Y%m%d-%H%M%S"), args.montrer_prives)
        dire("")
        dire(fichiers[1])
        dire("")
        dire("Fichiers écrits :")
        for f in fichiers[0]:
            dire("  " + str(f))
    return code


def main():
    args = arguments()
    try:
        code = asyncio.run(principal(args))
    except KeyboardInterrupt:
        code = ERR_INTERROMPU
    sys.exit(code)


if __name__ == "__main__":
    main()
