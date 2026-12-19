# Inventaire des calculateurs

English version: [../en/02-ecus.md](../en/02-ecus.md)

Véhicule : Renault 5 E-Tech électrique, année-modèle 2026, finition techno, autonomie confort 52 kWh - 150 ch (110 kW), plateforme AmpR Small, architecture électronique SWEET400. Version lisible par une machine : [`data/ecus.csv`](../../data/ecus.csv).

Les numéros de série et le VIN sont volontairement absents : ils identifient la voiture.

## Sources

| Repère | Source | Ce qu'elle apporte |
|---|---|---|
| CS | Scan de calculateurs de Car Scanner (iOS) et son journal ELM | Liste interne de 105 adresses essayées (37 en 29 bits, 68 en 11 bits), DIDs d'identification |
| P29 | PID Detector de Pelican, scan 29 bits complet | `3E 00` sur les 256 adresses `18DAxxF1`, puis `21 00-FF` et `22 0000-FFFF` sur chaque calculateur qui répond |
| P11 | PID Detector de Pelican, scan de test 11 bits | `22 F180-F1A0` sur les 13 calculateurs connus à ce moment-là |
| S11 | Sondage 11 bits par script (ELM327), contact mis | `3E 00` sur les 256 adresses de requête `700`-`7FF`, en écoutant toute réponse `7xx`, puis DIDs d'identification sur chaque paire trouvée |
| DDT | Table d'adressage Renault de ddt4all et pyren | Adresse fonctionnelle Renault, identifiants CAN, sigle Renault |

## Indice de certitude sur la fonction

| Indice | Signification |
|---|---|
| 5 | Le calculateur se nomme lui-même (nom OBD, `F197`, `F011` ou `F80A`) et tout concorde |
| 4 | Fournisseur, logiciel et table DDT concordent, sans nom explicite |
| 3 | Deux indices concordants, mais une autre lecture reste possible |
| 2 | Hypothèse reposant sur un seul indice |

## Ce que les scans établissent

- Le bus 29 bits porte exactement 8 calculateurs de diagnostic. P29 a essayé les 256 adresses cibles avec la source `F1` : seuls `2D`, `98`, `D4`, `DA`, `DB`, `DC`, `DD`, `DF` répondent. CS trouve les mêmes 8.
- L'adresse cible 29 bits est l'adresse fonctionnelle Renault de la table DDT.
- Trois calculateurs répondent à l'OBD-II légal (requête fonctionnelle `18DB33F1`) : `DA`, `DB`, `DD`.
- Le bus 11 bits porte au moins 15 calculateurs : les 13 trouvés par CS, plus `714` et `7D8` trouvés par S11. S11 lui-même en a vu 14, parce que le calculateur d'airbag `752` n'a pas répondu à `3E 00`. Un calculateur qui ignore `3E 00` échappe à ce sondage, donc la liste n'est pas close.
- Aucun calculateur n'accepte le service `21` (`7F 21 11` partout). Tout passe par l'UDS `22`.
- Les 13 calculateurs connus de CS refusent la session KWP `10 C0` et le service `17`. Ces requêtes n'ont pas été envoyées aux calculateurs 29 bits.
- `F1A0` est la version de diagnostic Renault (VDIAG).
- `F011` donne un nom réseau de la forme `R` + fournisseur + fonction + génération (`RBOSCHEVC3`, `RVITESPEB2`). C'est le meilleur indice de la fonction. `70C` suit une autre forme.
- `F197` n'existe sur aucun calculateur 11 bits.
- Les premiers scans (CS, P11, P29) ont été faits voiture branchée (AC), charge terminée, à l'arrêt ; S11 contact mis, à l'arrêt. Un calculateur peut être muet dans un état et répondre dans un autre.

## Bus 29 bits (requête `18DAxxF1`, réponse `18DAF1xx`)

| Adr. | Nom Car Scanner | Fonction | Fournisseur | Nom réseau `F011` | DIDs lisibles | Indice |
|---|---|---|---|---|---|---|
| `2D` | ABS control unit | Système de freinage intégré : ABS, ESC et amplificateur (Continental MK C2) | Continental (`CAS`) | `RCONTIEBA2` | 204 | 5 |
| `98` | HVAC 2 | Second calculateur thermique (HVAC2) : pompe à chaleur ou gestion thermique de la batterie | `A427` (probablement Denso) | `RDENSHVAC2` | 82 | 3 |
| `D4` | S-GW4 | Passerelle sécurisée | Bosch (`B408`) | `RBOSCSGW02` | 118 | 5 |
| `DA` | EVC-HCM-VCM | Superviseur du véhicule électrique (HEVC), module de contrôle du groupe motopropulseur | Bosch | `RBOSCHEVC3` | 1 040 | 5 |
| `DB` | LBC (HEV) | BMS de la batterie de traction, module de contrôle de l'énergie | `e2cad` | `RE2CADBMS3` | 428 | 5 |
| `DC` | LBC2 | Seconde entité du BMS (LBC2) : mesure d'isolement, même boîtier que `DB` | `E2CAD` | `RE2CADBMS3` | 93 | 4 |
| `DD` | Supervisor-DCDC | Chargeur embarqué et convertisseur DC/DC | `EVTECH` | `RZJEVDCDC2` | 133 | 4 |
| `DF` | INV-ME | Onduleur du moteur de traction (PEB) | Vitesco | `RVITESPEB2` | 663 | 5 |

Identification lue sur chaque calculateur :

| ECU | Nom OBD ou nom du système | Pièce `F187` | Logiciel `F188` | Matériel `F191` | Version du logiciel `F194` / `F195` | Calibration `F012` | VDIAG |
|---|---|---|---|---|---|---|---|
| `2D` | | `476609701R` | `476609701R` | `285J95274R` | `MKC2E` / `NC2CG002261 - MLC7015` | `478551391V` | `07` |
| `98` | | `285259091R` | | `285J94992R` | `275315893R` / `81` | `285259091R` | `04` |
| `D4` | | `284Z10857R` | `284Z10857R` | `285J94784R` | | `284Z38733R` | `0C` |
| `DA` | `PCM -PowertrainCtrl`, `HPCM-HybridPtCtrl`, `HEVC` | `237D40976R` | `237D52288R` | `237D40975R` | `A211` / `9811` | `237D32290R` | `21` |
| `DB` | `BECM-B+EnergyCtrl` | `293A00375R` | `293867558R` | `293A03395R` | `CL01` / `9130` | `293867558R` | `06` |
| `DC` | | `293A08154R` | `293868428R` | `293A04450R` | `CL01` / `9010` | `293868428R` | `06` |
| `DD` | `BCCM-B+ChargerCtrl` | `296054290R` | `296E27502R` | `296052212R` | `D200` / `3077` | `296E27502R` | `11` |
| `DF` | `DMCM-DriveMotorCtrl`, `INV-ECHO` | `291A51801R` | `291D71598R` | `291A53019R` | `E001` / `7500` | `291D71598R` | `20` |

Notes :

- `2D` : le MK C2 est le système de freinage découplé de Continental (ABS, ESC et amplificateur électrique dans un seul bloc). Les DIDs se regroupent de `4Axx` à `4Dxx`. À regarder : vitesses de roue, pression de freinage, partage entre freinage régénératif et freinage par friction. Le frein de parking électrique et l'auto hold sont probablement gérés ici.
- `98` : la voiture a déjà un calculateur de climatisation de l'habitacle sur le bus 11 bits (`744`, BHTC), c'est donc un second calculateur thermique. Hypothèse : pompe à chaleur et circuit de refroidissement de la batterie. Son rôle exact est ouvert.
- `D4` : la passerelle sépare la prise OBD des réseaux internes. La lecture par `22` passe sans authentification. 66 de ses 118 réponses ont été tronquées et sont à relire.
- `DA` : l'équivalent de l'EVC de la Zoe, le chef d'orchestre de la traction, de la charge et de la gestion de l'énergie. Première cible pour les planificateurs de trajet. Le signalset OBDb avait trois commandes pour ce calculateur (`2003`, `20FE`, `21CC`) ; aucune ne répond sur la voiture 2026.
- `DB` : le calculateur déjà couvert par le signalset OBDb (environ 150 commandes en `22 9xxx`), même famille que le LBC de la Zoe Ph2. Le pack 52 kWh compte 92 cellules en série ; le BMS expose 96 emplacements de tension, les quatre derniers lisent zéro. Le fournisseur `e2cad` n'est pas identifié.
- `DC` : même boîtier que `DB` vu sous une seconde adresse, avec un logiciel distinct. Proche du LBC2 de la Zoe Ph2, avec l'impédance d'isolement haute tension.
- `DD` : le nom OBD dit chargeur, le nom réseau dit DC/DC : le boîtier réunit très probablement le chargeur AC embarqué et le convertisseur haute tension vers 12 V.
- `DF` : PEB signifie Power Electronics Box. DIDs en `70xx`, `E1xx`, `FDxx`. Pas encore relevé en roulant.

## Bus 11 bits

| Requête | Réponse | Adr. Renault | Nom Car Scanner | Fonction | Sigle DDT | Fournisseur | Nom réseau `F011` | Indice |
|---|---|---|---|---|---|---|---|---|
| `70C` | `700` | `25` | Chassis | Module de dynamique du châssis | IDM-CDM | `A701` | `N1PANA0540` | 2 |
| `714` | `734` | non lue | absent de sa liste | Unité multimédia (OpenR Link) | MIU | Visteon | `RVISTEMIU2` | 5 |
| `723` | `735` | `2B` | Intelligent brake assist | Radar avant (régulateur adaptatif, freinage d'urgence) | FRRAD | Bosch | `RBOSCHFRD3` | 4 |
| `73F` | `761` | `81` | Vehicle stability control | Bruiteur pour piétons (AVAS) | VSP | `U2F` | `RAPTIVSP02` | 5 |
| `742` | `762` | `04` | Active steering (DAST3) | Direction assistée électrique | EPS | NSK | `RNSKEPS001` | 5 |
| `743` | `763` | `51` | Dashboard/Instrument cluster | Combiné d'instruments | TDB | Visteon | `RVISTECLU3` | 5 |
| `744` | `764` | `29` | Heater & air conditioning | Climatisation (calculateur et façade) | HVAC | BHTC | `RBHTCCLIM2` | 5 |
| `745` | `765` | `26` | BCM | Calculateur d'habitacle | UCH/BCM | Continental | `RCONTIBCM3` | 5 |
| `74D` | `76D` | `27` | IPDM | Boîtier de distribution et de commutation 12 V | USM/UPC | `D807` | `RLEARUSM01` | 5 |
| `74E` | `76E` | `0E` | Sonar | Aide au stationnement à ultrasons | UPA | Valeo | `RVALESONA1` | 5 |
| `752` | `772` | `2C` | SRS/Airbags | Airbags et prétensionneurs | Airbag-SRS | `255414` | non lu | 5 |
| `799` | `7B9` | `C0` | Hands free | Accès et démarrage mains libres | HFM | Continental | `RCONTIHFM4` | 5 |
| `7CA` | `7DA` | `77` | Inter-vehicle communication module | Boîtier télématique (IVC, eCall, services connectés) | TCU/IVC | Valeo | `RVALEOIVC2` | 5 |
| `7D8` | `7C8` | non lue | absent de sa liste | Modem CPL de charge (communication avec la borne) | PLC-PLGW | LG Innotek | `RLGINCPLC2` | 5 |
| `7DC` | `7DD` | `62` | Side magic bumper | Caméra frontale d'aide à la conduite | FCAM | ZF | `RZFFRCAMA2` | 5 |

Le nom Car Scanner est faux ou trompeur pour `73F`, `7DC`, `723`, `742` et `7CA`.

| ECU | Pièce `F187` | Logiciel `F188` | Matériel `F191` | Fournisseur `F18A` | Logiciel `F194` | Version `F195` | VDIAG |
|---|---|---|---|---|---|---|---|
| `70C` | `285T35415R` | `285T35415R` | `285J95694R` | `A701` | `CDB1411071` | `5000` | `44` |
| `714` | `681035259R` | `253F81984R` | `285J94793R` | `VISTEON` | non lu | non lu | `22` |
| `723` | `284470820R` | `285479683R` | `285J96712R` | `BOSCH` | `SW3.4` | `SW410_SW3.4_SERIES` | `60` |
| `73F` | `285N70366R` | `285R72665R` | `285J90296R` | `U2F` | `RE60VS_ST400_P03_02` | non conservé | `08` |
| `742` | `488107381R` | `285042242R` | `285007121R` | `NSKCEPS231` | `RN_SWEET400_D_040` | `REA3A00MR024Y08A` | `21` |
| `743` | `248099127R` | `248B34985R` | `285J94146R` | `Visteon` | `4.33.32.4181` | `2606` | `3C` |
| `744` | `285258982R` | `275313375R` | `285J95047R` | `BHTC` | `SW 17.13V3 Fota` | `2523700` | `14` |
| `745` | `284B21329R` | `284B38580R` | `284B26951R` | `CONTINENTAL AUTOMOTIVE` | `143312` | `09B4` | `95` |
| `74D` | `284B76050R` | `284M10143R` | `285J91374R` | `D807` | `S904` | `v19.07.03_rev27672` | `64` |
| `74E` | `284L04153R` | `284S99645R` | `285J94509R` | `VALEO` | `SW_04.06.01` | `UPA_SNP_SWEET400_REG_LL_021` | `09` |
| `752` | `285557552R` | `285A41416R` | `285J94908R` | `255414` | `S3021PHP68` | `P68` | `04` |
| `799` | `285E21393R` | `285J76316R` | `285E21161R` | `CONTINENTA` | `142A327B30` | `7B30` | `0B` |
| `7CA` | `2591A3544R` | `282774091R` | `282A77851R` | `VALEO` | `SW22.04.45` | `22445.1009.02` | `34` |
| `7D8` | `283G04733R` | `283G88389R` | `285J99194R` | `LG_Innotek` | non lu | non lu | `05` |
| `7DC` | `284625188R` | `284A69314R` | `285J90186R` | `ZF` | `MB06.02.01` | `OF000.0.0.22.06.17.7.4` | `06` |

Notes :

- `70C` : le sigle DDT désigne le châssis, mais rien ne dit ce qu'il pilote. Son `F011` a une autre forme (pas de `R` initial, pas de sigle de fonction). « PANA » pourrait vouloir dire Panasonic : une supposition.
- `714` : trouvé par S11, absent de la liste de Car Scanner (qui cherchait le multimédia sur `747`/`767`).
- `752` : le seul calculateur connu resté muet pendant S11. Il n'a rien renvoyé à `3E 00` alors qu'il répond aux lectures `22`. Cause non établie : service `3E` ignoré, ou état du véhicule. À réessayer avec une lecture `22 F1A0`.
- `723` : « Intelligent brake assist » est le nom Nissan du freinage d'urgence par radar.
- `73F` : Car Scanner annonce le contrôle de stabilité, mais l'ESC vit dans le bloc de freinage `2D`. La table DDT donne VSP (bruiteur piétons) pour cette paire.
- `742` : `NSKCEPS` se lit NSK, EPS sur colonne : une direction assistée classique, pas une direction active.
- `745` : la chaîne `F18A` complète mentionne un récepteur 433 MHz, donc le BCM héberge le récepteur radio (clé, probablement pression des pneus).
- `7D8` : trouvé par S11. Modem à courants porteurs pour la borne de charge (CCS). Il répond `7F 3E 21` (occupé) à `3E 00` mais sert normalement les lectures `22`.
- `7CA` : répond d'abord `7F 22 78` (réponse en attente), d'où le délai de 125 ms qu'il lui faut dans Pelican.
- `743` : le seul calculateur 11 bits du signalset OBDb, avec des signaux hérités de modèles thermiques. Les commandes en service `21` sont refusées sur la voiture 2026.

## Attendus et non trouvés

Aucun calculateur n'a encore été identifié pour : caméra de recul, caméra de surveillance du conducteur, radars d'angle arrière, sélecteur de marche et commodos au volant, frein de parking électrique (probablement dans `2D`), surveillance de la pression des pneus (probablement dans `745`). Ils sont soit intégrés à un calculateur listé, soit sur une adresse qui ignore `3E 00`, soit hors d'atteinte derrière la passerelle.
