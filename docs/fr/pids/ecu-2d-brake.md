# ECU 0x2D : Freinage intégré, ABS/ESC (Continental MK C2)

Requête `18DA2DF1`, réponse `18DAF12D`, service UDS `22`. Nom réseau (`F011`) : `RCONTIEBA2`.

204 DIDs répondent : 20 identifiés, 144 probables, 40 inconnus. Preuve des deux premiers : 28 mesurés, 121 connus par une source ou une norme seule, 15 hypothèses.

Généré depuis [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) par `tools/build_sheets.py`. Ne pas modifier à la main. Aucune valeur relevée sur la voiture n'est publiée : la colonne *Exemple* contient des valeurs brutes inventées, qui illustrent seulement la formule.

Version anglaise : [ecu-2d-brake.md](../../en/pids/ecu-2d-brake.md)

## Identifiés (20)

| DID | Octets | Indice | Preuve | Signification | Décodage | Exemple | Remarques |
|---|---|---|---|---|---|---|---|
| 4B00 | 2 | 5/5 | mesuré | Vitesse de la roue avant gauche (km/h) | raw x 0,01 [km/h] | 0x1388 -> 50 km/h | OBDb Nissan-Ariya, CanZE Zoe Ph2 (ABS-VDC), longueur identique ; même vitesse que 224B04 ; côté confirmé par le sens des virages sur un relevé de route, essieu par l'écart entre essieux en virage et par le glissement en traction |
| 4B01 | 2 | 5/5 | mesuré | Vitesse de la roue avant droite (km/h) | raw x 0,01 [km/h] | 0x1388 -> 50 km/h | OBDb Nissan-Ariya, CanZE Zoe Ph2 (ABS-VDC), longueur identique ; même vitesse que 224B04 ; côté confirmé par le sens des virages sur un relevé de route, essieu par l'écart entre essieux en virage et par le glissement en traction |
| 4B02 | 2 | 5/5 | mesuré | Vitesse de la roue arrière gauche (km/h) | raw x 0,01 [km/h] | 0x1388 -> 50 km/h | OBDb Nissan-Ariya, CanZE Zoe Ph2 (ABS-VDC), longueur identique ; même vitesse que 224B04 ; côté confirmé par le sens des virages sur un relevé de route, essieu par l'écart entre essieux en virage et par le glissement en traction |
| 4B03 | 2 | 5/5 | mesuré | Vitesse de la roue arrière droite (km/h) | raw x 0,01 [km/h] | 0x1388 -> 50 km/h | OBDb Nissan-Ariya, CanZE Zoe Ph2 (ABS-VDC), longueur identique ; même vitesse que 224B04 ; côté confirmé par le sens des virages sur un relevé de route, essieu par l'écart entre essieux en virage et par le glissement en traction |
| 4B04 | 2 | 5/5 | mesuré | Vitesse du véhicule vue par le frein (km/h) | raw x 0,01 [km/h] | 0x1388 -> 50 km/h | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; le PID $0D du Mode 01 et son miroir sur le superviseur (DADA 22F40D) en sont la partie entière, dans quatre relevés ; égale à la roue avant gauche à vitesse stable |
| 4D11 | 1 | 5/5 | mesuré | État du frein de parking, côté gauche selon la source | 2 serré, 3 desserré |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique, dont la liste dit la même chose ; d'accord avec le frein de parking du superviseur (DADA 220296) sur deux relevés de route ; les autres valeurs de la liste n'ont pas été vues |
| 4D12 | 1 | 5/5 | mesuré | État du frein de parking, côté droit selon la source | 2 serré, 3 desserré |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique, dont la liste dit la même chose ; d'accord avec le frein de parking du superviseur (DADA 220296) sur deux relevés de route ; les autres valeurs de la liste n'ont pas été vues |
| 4D1E | 2 | 5/5 | mesuré | Vitesse de référence du frein de parking (km/h) | raw x 0,01 [km/h] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; même échelle que la vitesse de roue 224B00 sur deux relevés de route : les km/h entiers de la source sont retirés ; le rôle vient de la source |
| 4D1F | 1 | 5/5 | mesuré | Témoin du frein de parking | 1 serré, 0 desserré ; 3 vu de passage (« Re-emission Request » dans la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; d'accord avec le frein de parking du superviseur (DADA 220296) sur deux relevés de route |
| F182 | 10 | 5/5 | source | applicationDataIdentification |  |  | DID normalisé ISO 14229 |
| F186 | 1 | 5/5 | source | activeDiagnosticSession |  |  | DID normalisé ISO 14229 |
| F187 | 10 | 5/5 | source | vehicleManufacturerSparePartNumber (référence pièce) | 476609701R |  | DID normalisé ISO 14229 |
| F188 | 10 | 5/5 | source | vehicleManufacturerECUSoftwareNumber | 476609701R |  | DID normalisé ISO 14229 |
| F18A | 10 | 5/5 | source | systemSupplierIdentifier (fournisseur) | CAS |  | DID normalisé ISO 14229 |
| F18C | 20 | 5/5 | source | ECUSerialNumber |  |  | DID normalisé ISO 14229 ; numéro de série : ne pas le publier |
| F190 | 17 | 5/5 | source | VIN |  |  | DID normalisé ISO 14229 ; identifie la voiture : ne jamais publier son contenu |
| F191 | 10 | 5/5 | source | vehicleManufacturerECUHardwareNumber | 285J95274R |  | DID normalisé ISO 14229 |
| F194 | 10 | 5/5 | source | systemSupplierECUSoftwareNumber | MKC2E |  | DID normalisé ISO 14229 |
| F195 | 32 | 5/5 | source | systemSupplierECUSoftwareVersionNumber | NC2CG002261  -  MLC7015 |  | DID normalisé ISO 14229 |
| 4C21 | 2 | 4/5 | mesuré | Distance depuis le dernier étalonnage de la surveillance des pneus (km) (CanZE : TPMS KmFromLastCalibration) | raw [km] | 0x3039 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; plus 224C08, donne l'odomètre 224B06 à 3 km près dans deux sondages, moins que le pas de 5 km de 224C08 ; repart de zéro quand l'étalonnage est réinitialisé depuis l'écran de la voiture : action confirmée, et la distance s'accorde avec l'odomètre |

## Probables (144)

| DID | Octets | Indice | Preuve | Signification | Décodage | Exemple | Remarques |
|---|---|---|---|---|---|---|---|
| 4B06 | 4 | 5/5 | mesuré | Internal odometer (odomètre interne) | raw [bits 4-31] x 0,01 [km] |  | CanZE Zoe Ph2 (ABS-VDC) ; même valeur brute que l'odomètre recopié par le BMS (DADB 22925F) et que les octets 7 à 10 de DA98 22FE09 dans le balayage complet ; toujours égal à DADB 22925F dans un second sondage, plusieurs jours et trajets plus tard ; deux sondages seulement |
| 0100 | 2 | 4/5 | source | Steering Wheel Angle ; Steering angle | (raw - 32767) x 0.1 [°] |  | OBDb Nissan-Qashqai, CanZE Zoe Ph2 (ABS-VDC), longueur identique ; plausible à l'arrêt dans le balayage complet ; source seule, non mesuré |
| 4B07 | 1 | 4/5 | mesuré | Accélération longitudinale (m/s²) | (raw - 127) x 0,1 [m/s²], zéro à contrôler |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; échelle contrôlée contre la dérivée de la vitesse 224B04 dans sept relevés ; le zéro se lit quelques unités sous le 127 de la source, pour une raison non établie ; un accéléromètre : il voit la pente du sol à l'arrêt |
| 4B0B | 1 | 4/5 | source | Lateral acceleration | (raw - 127) x 0.02 [g] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B0D | 1 | 4/5 | source | Activation switch state | 0 relâché, 1 appuyé (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B0E | 1 | 4/5 | mesuré | Pression de freinage, maître-cylindre selon la source (bar) | int8, signé ; 1 bar par unité selon la source |  | OBDb Nissan-Qashqai, CanZE Zoe Ph2 (ABS-VDC), longueur identique ; monte avec la pédale de frein (DADA 2201F3) dans neuf relevés ; lit -1 ou 0 pédale relâchée, donc un octet signé ; échelle non contrôlée contre une pression |
| 4B11 | 1 | 4/5 | mesuré | Pédale de frein enfoncée | 0 relâchée, 1 enfoncée |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; lit enfoncée pendant deux ralentissements dans un relevé, le superviseur (DADA 2201F3) ne confirmant que le second ; lit relâchée quand le superviseur dort, là où 2201F3 lit enfoncée ; peu de lectures |
| 4B12 | 2 | 4/5 | source | Hydraulic valves and pump.outlet EV RR ; Hydraulic valves and pump.inlet EV RR ; Hydraulic valves and pump.outlet EV RL (+10 signaux) |  |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B14 | 1 | 4/5 | source | Hazard lights activation state | 0 éteints, 1 allumés (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B15 | 1 | 4/5 | source | Brake lights activation state | 0 éteints, 1 allumés (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B1A | 1 | 4/5 | source | Vehicle Status | 0 endormi, 2 coupure en attente, 3 AutoACC, 5 contact mis, 6 démarrage en cours, 7 chaîne de traction en marche, 8 AutoStart, 9 moteur arrêté par le système, 1 et 4 non utilisés, 255 indisponible (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; lit 5 contact mis et 3 contact coupé, voiture éveillée : d'accord avec la source, deux lectures, trop peu pour le dire mesuré |
| 4B20 | 1 | 4/5 | source | AEB Ped function inhibtion state | 0 fonction active, 170 fonction désactivée, 255 non configurée (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B23 | 1 | 4/5 | source | Vehicule_Hybridation_level | 0 thermique, 17 et 34 micro-hybride, 51 hybride complet, 68 électrique, 85, 102, 119, 136 et 153 configurations sans nom, 255 non configuré (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B24 | 2 | 4/5 | source | Real Tires Circumference | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; la valeur lue ressemble au code « non disponible » d'un champ plus court que 16 bits, mais conviendrait aussi à une circonférence de roulement en millimètres : non tranché ; source seule, non mesuré |
| 4B26 | 1 | 4/5 | source | GearBox Type.GearBoxType | 1 manuelle, 2 automatique, 3 CVT, 4 DCT, 255 non configurée (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B27 | 1 | 4/5 | source | Parking Brake Type | 1 manuel, 2 assisté, 3 tambour électrique, 4 étrier électrique, 255 non configuré (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B2A | 1 | 4/5 | source | MULTIEXP function inhibition state | 0 mode 1, 85 mode 2, 170 non activée, 255 non configurée (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B2B | 1 | 4/5 | source | HBA function inhibition state | 0 fonction active, 170 fonction désactivée, 255 non configurée (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B2C | 1 | 4/5 | source | EBP function inhibition state | 0 fonction active, 170 fonction désactivée, 255 non configurée (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B30 | 1 | 4/5 | source | AEBS function inhibition state | 0 fonction active, 170 fonction désactivée, 255 non configurée (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B31 | 1 | 4/5 | source | HSA function inhibition state | 0 fonction active, 170 fonction désactivée, 255 non configurée (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B33 | 1 | 4/5 | source | Calibration variant | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B34 | 1 | 4/5 | source | Filling status | 0 rempli, 176 ou 192 échec, 255 vide (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B35 | 8 | 4/5 | source | Function status.EBD function.failure status ; Function status.EBD function.activation status ; Function status.ABS function.failure status (+57 signaux) |  |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B36 | 1 | 4/5 | source | Steering wheel angle offset | (raw - 127) x 0.2 [°] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B3C | 1 | 4/5 | source | ESC Orientation | 1 volant à gauche, 2 volant à droite, 3 à 8 configurations sans nom, 255 non configurée (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B3E | 1 | 4/5 | source | ASR function inhibition state | 0 fonction active, 170 fonction désactivée, 255 non configurée (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B3F | 1 | 4/5 | source | AEB Type | 1 ADAS, 2 radar, 255 non configuré (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B40 | 1 | 4/5 | source | AYC function inhibition state | 0 fonction active, 170 fonction désactivée, 255 non configurée (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B42 | 2 | 4/5 | source | Steering Wheel Speed | (raw - 32767) x 0.1 [°/s] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; varie entre deux lectures ; bruit autour de zéro à l'arrêt ; source seule, non mesuré |
| 4B43 | 1 | 4/5 | source | BLA function inhibition state | 0 fonction active, 170 fonction désactivée, 255 non configurée (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B45 | 1 | 4/5 | source | Integrated sensors gateway activation deactivation | 0 désactivée, 170 activée, 255 non configurée (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B49 | 1 | 4/5 | source | HLA function inhibition state | 0 fonction active, 170 fonction désactivée, 255 non configurée (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B52 | 1 | 4/5 | source | GCC function inhibition state | 0 fonction active, 170 fonction désactivée, 255 non configurée (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B54 | 1 | 4/5 | source | SSF function inhibition state | 0 fonction active, 170 fonction désactivée, 255 non configurée (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B57 | 1 | 4/5 | source | Roller Bench Mode function inhibition state | 0 fonction active, 170 fonction désactivée, 255 non configurée (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B5C | 1 | 4/5 | source | OBD function inhibition state | 0 fonction active, 170 fonction désactivée, 255 non configurée (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B5E | 1 | 4/5 | source | BCR function inhibition state | 0 fonction active, 170 fonction désactivée, 255 non configurée (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4B61 | 1 | 4/5 | source | DTV Function | 0 active, 170 désactivée, 255 non configurée (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4BA0 | 88 | 4/5 | source | ECU Activities.GeneralData.Calibration file reference ; ECU Activities.GeneralData.ECU ON time ; ECU Activities.GeneralData.IgnitionCyclesDuration.C1 (+32 signaux) |  |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; historique d'usage de la voiture : ne pas publier son contenu ; source seule, non mesuré |
| 4BA1 | 28 | 4/5 | source | ECU Activities.ActivationCounters.EBD Activations ; ECU Activities.ActivationCounters.ABS ActivationsByDeceleration.C1 ; ECU Activities.ActivationCounters.ABS ActivationsByDeceleration.C2 (+11 signaux) |  |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; historique d'usage de la voiture : ne pas publier son contenu ; source seule, non mesuré |
| 4BA3 | 233 | 4/5 | source | ECU Activities.PhysicalData.AxDurationbyLongitudinalAcceleraion.C1 ; ECU Activities.PhysicalData.AxDurationbyLongitudinalAcceleraion.C2 ; ECU Activities.PhysicalData.AxDurationbyLongitudinalAcceleraion.C3 (+91 signaux) |  |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; historique d'usage de la voiture : ne pas publier son contenu ; source seule, non mesuré |
| 4BBA | 1 | 4/5 | source | Malfunction flags inhibition in development | 0 inhibés, 170 non inhibés (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4BBB | 1 | 4/5 | source | Signed Wheel Speed Sensors Configuration | 1 aucun, 2 avant, 3 arrière, 4 tous, 255 non configuré (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4BBD | 1 | 4/5 | source | Ax monitoring inhibition state | 0 surveillée, 170 inhibée (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4BD5 | 1 | 4/5 | source | AEBS evolved diagnostic activation deactivation | 0 actif, 170 désactivé, 255 non configuré (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4BD6 | 8 | 4/5 | source | AEBS Braking Levels : MaxPedThreshold.ADAS ; MaxCityThreshold.ADAS ; MaxStrongThreshold.ADAS ; MaxModerateThreshold.ADAS | 4 x 2 octets, raw [N·m] : piéton, ville, fort, modéré |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; les seuils ville et fort lisent une valeur de remplissage dans le balayage complet ; source seule, non mesuré |
| 4BD9 | 1 | 4/5 | source | SWA parameter configuration | 1 EPS, 2 SWA, 255 non configuré (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4BDB | 1 | 4/5 | source | ConfigModeSSF2 | 0 Renault, 170 Nissan, 255 non configuré (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4BF0 | 1 | 4/5 | source | TPMS Indirect function inhibition state | 0 fonction active, 170 fonction désactivée, 255 non configurée (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4BFE | 1 | 4/5 | source | TPMS KmForAutomaticCalibDemand | raw x 50 [km] | 0xF7 -> 12350 km | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4BFF | 1 | 4/5 | source | TPMS DaysForAutomaticCalibDemand | raw x 2 [d] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4C08 | 2 | 4/5 | mesuré | TPMS CalibrationKmHistory0 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; plus 224C21, donne l'odomètre 224B06 à 3 km près dans deux sondages, moins que son propre pas de 5 km ; après un étalonnage, reçoit une nouvelle entrée, et l'ancienne descend d'un DID ; deux sondages seulement |
| 4C09 | 2 | 4/5 | mesuré | TPMS CalibrationKmHistory1 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; après un étalonnage, reprend l'ancienne valeur du DID précédent ; deux sondages seulement |
| 4C0A | 2 | 4/5 | mesuré | TPMS CalibrationKmHistory2 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; après un étalonnage, reprend l'ancienne valeur du DID précédent ; deux sondages seulement |
| 4C0B | 2 | 4/5 | mesuré | TPMS CalibrationKmHistory3 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; après un étalonnage, reprend l'ancienne valeur du DID précédent ; deux sondages seulement |
| 4C0C | 2 | 4/5 | source | TPMS WarningKmHistory0 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; lit une valeur de remplissage dans le balayage complet, pas une distance ; source seule, non mesuré |
| 4C0D | 2 | 4/5 | source | TPMS WarningKmHistory1 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; lit une valeur de remplissage dans le balayage complet, pas une distance ; source seule, non mesuré |
| 4C0E | 2 | 4/5 | source | TPMS WarningKmHistory2 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; lit une valeur de remplissage dans le balayage complet, pas une distance ; source seule, non mesuré |
| 4C0F | 2 | 4/5 | source | TPMS WarningKmHistory3 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; lit une valeur de remplissage dans le balayage complet, pas une distance ; source seule, non mesuré |
| 4C10 | 1 | 4/5 | mesuré | TPMS CalibrationTemperatureHistory0 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; après un étalonnage, reçoit une nouvelle entrée, et l'ancienne descend d'un DID ; deux sondages seulement |
| 4C11 | 1 | 4/5 | mesuré | TPMS CalibrationTemperatureHistory1 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; après un étalonnage, reprend l'ancienne valeur du DID précédent ; deux sondages seulement |
| 4C12 | 1 | 4/5 | mesuré | TPMS CalibrationTemperatureHistory2 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; après un étalonnage, reprend l'ancienne valeur du DID précédent ; deux sondages seulement |
| 4C13 | 1 | 4/5 | mesuré | TPMS CalibrationTemperatureHistory3 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; après un étalonnage, reprend l'ancienne valeur du DID précédent ; deux sondages seulement |
| 4C14 | 1 | 4/5 | source | TPMS WarningTemperatureHistory0 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; les quatre bits sont tous à un dans le balayage complet, comme 224C0C et 224C1C : une valeur de remplissage, pas une température ; source seule, non mesuré |
| 4C15 | 1 | 4/5 | source | TPMS WarningTemperatureHistory1 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; les quatre bits sont tous à un dans le balayage complet, comme 224C0C et 224C1C : une valeur de remplissage, pas une température ; source seule, non mesuré |
| 4C16 | 1 | 4/5 | source | TPMS WarningTemperatureHistory2 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; les quatre bits sont tous à un dans le balayage complet, comme 224C0C et 224C1C : une valeur de remplissage, pas une température ; source seule, non mesuré |
| 4C17 | 1 | 4/5 | source | TPMS WarningTemperatureHistory3 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; les quatre bits sont tous à un dans le balayage complet, comme 224C0C et 224C1C : une valeur de remplissage, pas une température ; source seule, non mesuré |
| 4C18 | 2 | 4/5 | mesuré | TPMS DaysSince1stIgnitionAtCalibrationHistory0 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; plus 224C20, concorde avec le temps absolu de l'onduleur (DADF 22015A) à quelques jours près dans deux sondages ; après un étalonnage, reçoit une nouvelle entrée, et l'ancienne descend d'un DID ; deux sondages seulement |
| 4C19 | 2 | 4/5 | mesuré | TPMS DaysSince1stIgnitionAtCalibrationHistory1 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; après un étalonnage, reprend l'ancienne valeur du DID précédent ; deux sondages seulement |
| 4C1A | 2 | 4/5 | mesuré | TPMS DaysSince1stIgnitionAtCalibrationHistory2 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; après un étalonnage, reprend l'ancienne valeur du DID précédent ; deux sondages seulement |
| 4C1C | 2 | 4/5 | source | TPMS DaysSince1stIgnitionAtWarningHistory0 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; lit une valeur de remplissage dans le balayage complet, pas une durée ; source seule, non mesuré |
| 4C1D | 2 | 4/5 | source | TPMS DaysSince1stIgnitionAtWarningHistory1 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; lit une valeur de remplissage dans le balayage complet, pas une durée ; source seule, non mesuré |
| 4C1E | 2 | 4/5 | source | TPMS DaysSince1stIgnitionAtWarningHistory2 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; lit une valeur de remplissage dans le balayage complet, pas une durée ; source seule, non mesuré |
| 4C1F | 2 | 4/5 | source | TPMS DaysSince1stIgnitionAtWarningHistory3 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; lit une valeur de remplissage dans le balayage complet, pas une durée ; source seule, non mesuré |
| 4C20 | 1 | 4/5 | mesuré | TPMS TimeFromLastCalibration | raw x 2 [d] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; plus 224C18, concorde avec le temps absolu de l'onduleur (DADF 22015A) à quelques jours près dans deux sondages ; repart de zéro après un étalonnage, comme 224C21 ; deux sondages seulement |
| 4C22 | 2 | 4/5 | source | TPMS CalibStatusRollRadius.7 ; TPMS CalibStatusRollRadius.6 ; TPMS CalibStatusRollRadius.5 (+4 signaux) | 7 champs de 2 bits, raw : .7 [bits 2-3], .6 [bits 4-5], et ainsi de suite jusqu'à .1 [bits 14-15] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4C23 | 2 | 4/5 | source | TPMS CalibStatusRollSpectrum_FL.8 ; TPMS CalibStatusRollSpectrum_FL.7 ; TPMS CalibStatusRollSpectrum_FL.6 (+5 signaux) | 8 champs de 2 bits, raw : .8 [bits 0-1], .7 [bits 2-3], et ainsi de suite jusqu'à .1 [bits 14-15] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4C24 | 2 | 4/5 | source | TPMS CalibStatusRollSpectrum_FR.8 ; TPMS CalibStatusRollSpectrum_FR.7 ; TPMS CalibStatusRollSpectrum_FR.6 (+5 signaux) | 8 champs de 2 bits, raw : .8 [bits 0-1], .7 [bits 2-3], et ainsi de suite jusqu'à .1 [bits 14-15] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4C25 | 2 | 4/5 | source | TPMS CalibStatusRollSpectrum_RL.8 ; TPMS CalibStatusRollSpectrum_RL.7 ; TPMS CalibStatusRollSpectrum_RL.6 (+5 signaux) | 8 champs de 2 bits, raw : .8 [bits 0-1], .7 [bits 2-3], et ainsi de suite jusqu'à .1 [bits 14-15] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4C26 | 2 | 4/5 | source | TPMS CalibStatusRollSpectrum_RR.8 ; TPMS CalibStatusRollSpectrum_RR.7 ; TPMS CalibStatusRollSpectrum_RR.6 (+5 signaux) | 8 champs de 2 bits, raw : .8 [bits 0-1], .7 [bits 2-3], et ainsi de suite jusqu'à .1 [bits 14-15] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4C2D | 1 | 4/5 | source | TPMS WRAModuleOntime | raw [%] | 0x32 -> 50 % | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4C2E | 1 | 4/5 | source | TPMS AutomaticAlertByKm | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4C2F | 1 | 4/5 | source | TPMS AutomaticAlertByDays | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D01 | 2 | 4/5 | source | EPB.VehicleConfiguration ; EPB.VehicleConfiguration.AutoApplyInhibitionMode ; EPB.VehicleConfiguration.StopAndStartMode (+4 signaux) | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D02 | 1 | 4/5 | source | EPB.Studies_CAN_Frames | 0 à 3 enregistreur actif, 255 coupé (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D03 | 1 | 4/5 | source | EPB.FactoryMode | 0 client, 255 usine (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D05 | 27 | 4/5 | source | EPB.Software_Name |  |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; le texte est la référence de pièce de 22F187 ; source seule, non mesuré |
| 4D06 | 1 | 4/5 | source | EPB.ActuatorBatteryVoltageRR | raw x 0.1 [V] | 0x78 -> 12 V | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D07 | 1 | 4/5 | source | EPB.ActuatorBatteryVoltageRL | raw x 0.1 [V] | 0x78 -> 12 V | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D08 | 1 | 4/5 | source | EPB.ActuatorCurrentnominalValueRR | raw x 0.2 [A] | 0x32 -> 10 A | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D09 | 1 | 4/5 | source | EPB.ActuatorCurrentnominalValueRL | raw x 0.2 [A] | 0x32 -> 10 A | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D0A | 1 | 4/5 | source | EPB.VehicleForwardSlope | int8, signé [%g] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D0E | 1 | 4/5 | source | EPB.SwitchState | 0 neutre, 1 serrer, 2 desserrer, 3 indisponible (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D0F | 1 | 4/5 | source | EPB.FailureLevel | 0 aucune, 1 voyant orange, 2 voyant rouge STOP (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D10 | 1 | 4/5 | source | EPB.DynamicBrakingCounter | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D14 | 2 | 4/5 | source | EPB.Highest BrakeDiscTemperature | raw [°C] | 0x0014 -> 20 °C | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; inchangé entre deux sondages éloignés : un maximum mémorisé ou une constante ; source seule, non mesuré |
| 4D15 | 3 | 4/5 | source | EPB.MileageAtHighestBrakeDiscTemperature | raw [km] | 0x003039 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D16 | 3 | 4/5 | source | EPB.ManualApplyCounter | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D17 | 3 | 4/5 | source | EPB.ApplyCounterLess5 | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D18 | 3 | 4/5 | source | EPB.ApplyCounterLess10 | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D19 | 3 | 4/5 | source | EPB.ApplyCounterLess20 | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D1A | 3 | 4/5 | source | EPB.ApplyCounterLess25 | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D1B | 3 | 4/5 | source | EPB.ApplyCounterMore25 | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D1C | 3 | 4/5 | source | EPB.ReclampCounterOnWheelTop | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; lit la plus grande valeur d'un décompte de 16 bits dans le balayage complet : une valeur de remplissage, ou un décompte saturé ? ; source seule, non mesuré |
| 4D1D | 3 | 4/5 | source | EPB.ReclampCounterHTR | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; lit la plus grande valeur d'un décompte de 16 bits dans le balayage complet : une valeur de remplissage, ou un décompte saturé ? ; source seule, non mesuré |
| 4D20 | 1 | 4/5 | source | EPB.ParkingBrakeMalfunctionDisplay | 0 aucun, 1 mineur, 2 majeur (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D21 | 1 | 4/5 | source | EPB.NotImmobilizedVehicleWarning | 0 non, 1 oui (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D22 | 1 | 4/5 | source | EPB.NotTightenedWarning | 0 non, 1 oui (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D23 | 1 | 4/5 | source | EPBTightenRequestUnavailable | 0 non, 1 oui, 3 réémission (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D24 | 1 | 4/5 | source | EPB.BrakePedalRequestDisplay | 0 non, 1 oui, 3 réémission (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D25 | 1 | 4/5 | source | EPB.DynamicBrakingDisplay | 0 non, 1 oui (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D26 | 1 | 4/5 | source | EPB.TakeOffInhibitionWarning | 0 non, 1 oui, 2 indisponible, 3 réémission (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D27 | 1 | 4/5 | source | EPB.LED_State | 0 éteinte, 1 allumée, 3 clignotante (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| 4D28 | 1 | 4/5 | source | EPB.MalfunctionDisplay | 0 aucun, 1 mineur, 2 majeur, 3 indisponible (états de la source) |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; source seule, non mesuré |
| F011 | 10 | 4/5 | source | IndexSrvData (nom de la base diag du calculateur) | RCONTIEBA2 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F012 | 10 | 4/5 | source | Numéro de logiciel constructeur (Ref C) | 478551391V |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A0 | 1 | 4/5 | source | diagnosticVersion (version de diagnostic) | 07 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A1 | 10 | 4/5 | source | Référence pièce (variante Nissan) | 476609701R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A2 | 10 | 4/5 | source | Référence du fichier de configuration | 478578180R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| 4D0B | 2 | 3/5 | mesuré | Force de serrage du frein de parking, côté droit selon la source (N ?) | raw [N] ? |  | CanZE Zoe Ph2 ; longueur différente (2 octets au lieu de 1) : la formule de la source, un octet x 0,1 kN, ne s'applique pas ; zéro desserré, une valeur haute serré, la même des deux côtés, d'accord avec 224D11 ; la même valeur à chaque lecture frein serré : peut-être une consigne plutôt qu'une mesure ; unité supposée |
| 4D0C | 2 | 3/5 | mesuré | Force de serrage du frein de parking, côté gauche selon la source (N ?) | raw [N] ? |  | CanZE Zoe Ph2 ; longueur différente (2 octets au lieu de 1) : la formule de la source, un octet x 0,1 kN, ne s'applique pas ; zéro desserré, une valeur haute serré, la même des deux côtés, d'accord avec 224D11 ; la même valeur à chaque lecture frein serré : peut-être une consigne plutôt qu'une mesure ; unité supposée |
| 012F | 1 | 2/5 | source | Supply voltage (tension d'alimentation) | formule Zoe raw x 0.1 [V] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique, mais l'échelle Zoe donne plus que le 12 V lu ailleurs : échelle douteuse ; source seule, non mesuré |
| 4B0C | 2 | 2/5 | hypothèse | Yaw speed (vitesse de lacet) | raw, échelle inconnue |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; la formule de la Zoe, (raw - 32767) x 0,2 °/s, donne une valeur impossible à l'arrêt : retirée ; nom non vérifié |
| 4B37 | 1 | 2/5 | source | Lateral acceleration offset | (raw - 127) x 0.01 [g] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; la formule de la source donne un décalage invraisemblable : valeur non apprise, ou autre formule ; source seule, non mesuré |
| 4B38 | 1 | 2/5 | source | Longitudinal acceleration offset | (raw - 127) x 0.0981 [m/s²] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; la formule de la source donne un décalage invraisemblable : une autre formule ? ; source seule, non mesuré |
| 4B3A | 20 | 2/5 | hypothèse | Steering Wheel Angle Traceability.Serial Number ; Steering Wheel Angle Traceability.Year ; Steering Wheel Angle Traceability.Month (+3 signaux) |  |  | CanZE Zoe Ph2 ; longueur différente (20 octets au lieu de 16) : seul le nom est repris ; traçabilité d'un capteur : ne jamais publier son contenu |
| 4BA2 | 78 | 2/5 | hypothèse | ECU Activities.ActivationTimers.EBD duration ; ECU Activities.ActivationTimers.ABSdurationbypressure level.C1.K1 ; ECU Activities.ActivationTimers.ABSdurationbypressure level.C1.K2 (+38 signaux) |  |  | CanZE Zoe Ph2 ; longueur différente (78 octets au lieu de 77) : seul le nom est repris ; historique d'usage de la voiture : ne pas publier son contenu |
| 4C00 | 1 | 2/5 | source | Alerte de crevaison, avant gauche, selon la source, non décodée (CanZE : TPMS WarningIndicatorPunctureFrontLeft) | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; ne lit ni 0 ni 1 dans deux sondages : valeur non décodée (« non disponible » ?), à ne pas prendre pour une alerte ; source seule, non mesuré |
| 4C01 | 1 | 2/5 | source | Alerte de crevaison, avant droit, selon la source, non décodée (CanZE : TPMS WarningIndicatorPunctureFrontRight) | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; ne lit ni 0 ni 1 dans deux sondages : valeur non décodée (« non disponible » ?), à ne pas prendre pour une alerte ; source seule, non mesuré |
| 4C02 | 1 | 2/5 | source | Alerte de crevaison, arrière gauche, selon la source, non décodée (CanZE : TPMS WarningIndicatorPunctureRearLeft) | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; ne lit ni 0 ni 1 dans deux sondages : valeur non décodée (« non disponible » ?), à ne pas prendre pour une alerte ; source seule, non mesuré |
| 4C03 | 1 | 2/5 | source | Alerte de crevaison, arrière droit, selon la source, non décodée (CanZE : TPMS WarningIndicatorPunctureRearRight) | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; ne lit ni 0 ni 1 dans deux sondages : valeur non décodée (« non disponible » ?), à ne pas prendre pour une alerte ; source seule, non mesuré |
| 4C04 | 1 | 2/5 | hypothèse | Valeur de surveillance du pneu, avant gauche selon la source, sens non établi (CanZE : TPMS WarningIndicatorDiffusionFrontLeft) | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique, en fait une alerte de fuite lente ; ne lit ni 0 ni 1 et change entre deux sondages : ce n'est pas un indicateur d'alerte |
| 4C05 | 1 | 2/5 | hypothèse | Valeur de surveillance du pneu, avant droit selon la source, sens non établi (CanZE : TPMS WarningIndicatorDiffusionFrontRight) | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique, en fait une alerte de fuite lente ; ne lit ni 0 ni 1 et change entre deux sondages : ce n'est pas un indicateur d'alerte |
| 4C06 | 1 | 2/5 | hypothèse | Valeur de surveillance du pneu, arrière gauche selon la source, sens non établi (CanZE : TPMS WarningIndicatorDiffusionRearLeft) | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique, en fait une alerte de fuite lente ; ne lit ni 0 ni 1 et change entre deux sondages : ce n'est pas un indicateur d'alerte |
| 4C07 | 1 | 2/5 | hypothèse | Valeur de surveillance du pneu, arrière droit selon la source, sens non établi (CanZE : TPMS WarningIndicatorDiffusionRearRight) | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique, en fait une alerte de fuite lente ; ne lit ni 0 ni 1 et change entre deux sondages : ce n'est pas un indicateur d'alerte |
| 4C1B | 2 | 2/5 | hypothèse | TPMS-DaysSince1stIgn.AtCalib.History3 |  |  | CanZE Zoe Ph2, qui lui donne 1 octet ; 2 octets ici, comme ses voisins 224C18 à 224C1A, donc sans doute le même format (hypothèse) |
| 4C2C | 1 | 2/5 | hypothèse | TPMS WSAModuleOntime | raw, échelle non établie |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; l'échelle de la Zoe, raw x 2,55 %, donne plus de 100 % : retirée ; pour cent entiers, comme 224C2D ? ; nom non vérifié |
| 4D04 | 6 | 2/5 | hypothèse | EPB.PBC_version |  |  | CanZE Zoe Ph2 ; longueur différente (6 octets au lieu de 27) : seul le nom est repris |
| 4D13 | 4 | 2/5 | hypothèse | EPB_BrakeDiscTemperature | deux mots de 16 bits, raw [°C] ? |  | CanZE Zoe Ph2 ; longueur différente (4 octets au lieu de 2) ; peut-être une température par disque (hypothèse) ; les deux mots montent de quelques unités, pas de la même quantité, entre une lecture en roulant et une lecture une fois garé ; deux lectures seulement |
| 4D29 | 3 | 2/5 | hypothèse | EPB.RequestBrakeControl |  |  | CanZE Zoe Ph2 ; longueur différente (3 octets au lieu de 1) : seul le nom est repris |
| F0A0 | 1 | 2/5 | hypothèse | FOTA Status |  |  | même DID nommé dans CanZE (LBC2), avec une autre longueur ; non vérifiable |
| F0A1 | 10 | 2/5 | hypothèse | FOTA_Resume flag and Address |  |  | même DID nommé dans CanZE (S-GW3), avec une autre longueur ; non vérifiable |
| F0A5 | 1 | 2/5 | hypothèse | FOTA cancel counter |  |  | même DID nommé dans CanZE (LBC2) ; non vérifiable |

## Inconnus (40)

| DID | Octets | Remarques |
|---|---|---|
| 4A05 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 4A06 | 1 | jamais suivi en direct |
| 4A07 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 4A08 | 1 | jamais suivi en direct |
| 4A09 | 2 | jamais suivi en direct |
| 4A0A | 3 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 4B1F | 1 | jamais suivi en direct |
| 4B22 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 4B44 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 4B56 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 4B58 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 4B59 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 4B62 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 4B63 | 1 | jamais suivi en direct |
| 4B66 | 1 | jamais suivi en direct |
| 4B6B | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 4B6C | 1 | jamais suivi en direct |
| 4B6E | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 4BA4 | 37 | table ou structure ; jamais suivi en direct |
| 4BA5 | 34 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 4BA6 | 24 | table ou structure ; jamais suivi en direct |
| 4BA7 | 40 | table ou structure ; jamais suivi en direct |
| 4BAA | 18 | table ou structure ; jamais suivi en direct |
| 4BAC | 12 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 4BB1 | 1 | jamais suivi en direct |
| 4BB2 | 1 | jamais suivi en direct |
| 4D36 | 1 | jamais suivi en direct |
| 4D37 | 1 | jamais suivi en direct |
| 4D38 | 1 | jamais suivi en direct |
| 4D3F | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| F062 | 1 | tout à 0xFF ; jamais suivi en direct |
| F080 | 40 | table ou structure ; jamais suivi en direct |
| F0A8 | 28 | table ou structure ; jamais suivi en direct |
| F0A9 | 1 | jamais suivi en direct |
| F0AA | 6 | jamais suivi en direct |
| F0AB | 6 | jamais suivi en direct |
| F0B0 | 40 | table ou structure ; jamais suivi en direct |
| FD01 | 256 | bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu ; jamais suivi en direct |
| FD02 | 256 | bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu ; jamais suivi en direct |
| FD04 | 256 | bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu ; jamais suivi en direct |
