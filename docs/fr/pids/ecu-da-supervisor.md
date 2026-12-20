# ECU 0xDA : Superviseur VE (HEVC, Bosch)

Requête `18DADAF1`, réponse `18DAF1DA`, service UDS `22`. Nom réseau (`F011`) : `RBOSCHEVC3`.

1040 DIDs répondent : 97 identifiés, 139 probables, 804 inconnus.

Généré depuis [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) par `tools/build_sheets.py`. Ne pas modifier à la main. Aucune valeur relevée sur la voiture n'est publiée : la colonne *Exemple* contient des valeurs brutes inventées, qui illustrent seulement la formule.

Version anglaise : [ecu-da-supervisor.md](../../en/pids/ecu-da-supervisor.md)

## Identifiés (97)

| DID | Octets | Indice | Signification | Décodage | Exemple | Preuves et remarques |
|---|---|---|---|---|---|---|
| 015A | 4 | 5/5 | Temps absolu depuis la 1re mise sous tension (min) | raw-0xFF800000 [min] |  | même DID sur l'onduleur, décalé du temps écoulé entre les deux scans ; cohérent avec DADB 229261 ; +1 par minute en suivi direct |
| 015B | 4 | 5/5 | Temps absolu depuis la 1re mise sous tension (s) | raw-0x80000000 [s] |  | +1 par seconde entre deux lectures ; même DID sur l'onduleur avec l'écart de temps attendu ; varie entre deux lectures ; +1 par seconde sur 30 min de relevé |
| 01B9 | 1 | 5/5 | État de charge utilisateur (% entier) | raw |  | égal à l'état de charge du tableau de bord pendant une charge rapide et sur un trajet ; pas une température ; c'est l'état de charge utilisateur du BMS (DADB 229002) arrondi à l'unité ; sur huit relevés du tableau de bord la valeur affichée s'en écarte jusqu'à un point, en dessous à faible charge et au-dessus à forte charge : le nom « état de charge affiché » est retiré |
| 01F0 | 2 | 5/5 | Vitesse véhicule (km/h) | raw/100 |  | concorde avec la vitesse du calculateur de frein (pente à moins de 1 % de l'unité) ; égale à la vitesse du calculateur de frein (DA2D 224B04) à sa résolution près sur les tronçons stables d'un relevé sur route, sans retard mesurable |
| 01F3 | 1 | 5/5 | Pédale de frein enfoncée | 0 relâchée, 1 enfoncée |  | tous les appuis annoncés retrouvés sur quatre relevés ; lit 1 sans appui quand le superviseur est en veille (état d'éveil 22012C à 0), vu pendant une charge alternative |
| 020D | 1 | 5/5 | Position du sélecteur | 2 = R, 3 = N, 4 = D |  | toutes les manœuvres annoncées retrouvées sur quatre relevés |
| 020F | 1 | 5/5 | Position du sélecteur | 1 = R, 2 = N, 3 = D |  | mêmes instants que 22020D |
| 0215 | 1 | 5/5 | Marche arrière sélectionnée | 1 en R, 3 sinon |  | en R seulement, sur deux relevés |
| 026A | 1 | 5/5 | Pédale de frein enfoncée | 1 relâchée, 4 enfoncée |  | mêmes instants que 2201F3 (accord supérieur à 96 %) |
| 026B | 1 | 5/5 | Pédale de frein enfoncée | 0 relâchée, 1 enfoncée |  | tous les appuis annoncés retrouvés sur quatre relevés |
| 0296 | 1 | 5/5 | Frein de parking serré | 1 serré, 0 desserré |  | serrages et desserrages annoncés retrouvés sur quatre relevés |
| 02BE | 2 | 5/5 | Tension cellule mini (V) | raw/100 [V] | 0x0186 -> 3.9 V | varie entre deux lectures ; égales à la tension du pack divisée par 92, à quelques mV près |
| 02BF | 2 | 5/5 | Tension cellule maxi (V) | raw/100 [V] | 0x0186 -> 3.9 V | égales à la tension du pack divisée par 92, à quelques mV près |
| 02C1 | 2 | 5/5 | Tension HT batterie (V) | raw/10 [V] | 0x0E10 -> 360 V | dans la plage de la tension du pack lue sur le BMS pendant le scan ; concorde avec la tension du Mode 01 à une fraction de volt près, en roulage et en charge ; égale à la tension du pack lue sur le BMS (DADB 229005) à 0,1 V près sur les tronçons stables d'un relevé sur route, sans retard mesurable |
| 0390 | 2 | 5/5 | Pédale de frein enfoncée | 0 relâchée, 36864 enfoncée (32768 et 45056 transitoires) |  | mêmes instants que 2201F3 ; autre valeur en charge contact coupé |
| 03F5 | 1 | 5/5 | Pédale de frein enfoncée | 1 relâchée, 4 enfoncée |  | mêmes instants que 2201F3 (accord supérieur à 96 %) |
| 03F7 | 1 | 5/5 | Pédale de frein enfoncée | 1 relâchée, 2 enfoncée |  | mêmes instants que 2201F3 |
| 11C8 | 2 | 5/5 | Vitesse véhicule (km/h) | raw/10 |  | concorde avec la vitesse du calculateur de frein (pente à moins de 1 % de l'unité) |
| 309B | 1 | 5/5 | Rapport engagé (R ou D) | 1 engagé, 0 en N |  | bascule à chaque manœuvre du sélecteur |
| 309C | 1 | 5/5 | Rapport engagé (R ou D), inversé | 0 engagé, 1 en N |  | bascule à chaque manœuvre du sélecteur |
| 30CE | 2 | 5/5 | Vitesse véhicule (km/h) | raw/100 |  | concorde avec la vitesse du calculateur de frein (pente à moins de 1 % de l'unité) |
| 5001 | 2 | 5/5 | Rapport engagé (R ou D) | 1000 engagé, 0 en N |  | bascule à chaque manœuvre du sélecteur |
| E10B | 1 | 5/5 | Pédale de frein enfoncée | 0 relâchée, 1 enfoncée |  | tous les appuis annoncés retrouvés sur quatre relevés |
| E175 | 2 | 5/5 | Marche arrière sélectionnée | 8192 en R, 0 sinon |  | en R seulement, sur deux relevés |
| F0D0 | 3 | 5/5 | Kilométrage véhicule (km entiers) | raw |  | suit l'odomètre 22F4A6 sur trois trajets |
| F182 | 10 | 5/5 | applicationDataIdentification |  |  | DID normalisé ISO 14229 |
| F187 | 10 | 5/5 | vehicleManufacturerSparePartNumber (référence pièce) | 237D40976R |  | DID normalisé ISO 14229 |
| F188 | 10 | 5/5 | vehicleManufacturerECUSoftwareNumber | 237D52288R |  | DID normalisé ISO 14229 |
| F18A | 10 | 5/5 | systemSupplierIdentifier (fournisseur) | BOSCH |  | DID normalisé ISO 14229 |
| F18C | 20 | 5/5 | ECUSerialNumber |  |  | DID normalisé ISO 14229 |
| F18E | 10 | 5/5 | vehicleManufacturerKitAssemblyPartNumber |  |  | DID normalisé ISO 14229 |
| F190 | 17 | 5/5 | VIN |  |  | DID normalisé ISO 14229 |
| F191 | 10 | 5/5 | vehicleManufacturerECUHardwareNumber | 237D40975R |  | DID normalisé ISO 14229 |
| F194 | 10 | 5/5 | systemSupplierECUSoftwareNumber | A211 |  | DID normalisé ISO 14229 |
| F195 | 32 | 5/5 | systemSupplierECUSoftwareVersionNumber | 9811 |  | DID normalisé ISO 14229 |
| F196 | 10 | 5/5 | exhaustRegulationOrTypeApprovalNumber | HMLGT7028R |  | DID normalisé ISO 14229 |
| F197 | 32 | 5/5 | systemNameOrEngineType | HPCM-HybridPtCtrl |  | DID normalisé ISO 14229 |
| F40D | 1 | 5/5 | PID OBD $0D : Vitesse véhicule (km/h) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; valeur cohérente avec les autres calculateurs ; confirmé en roulage face à la vitesse du calculateur de frein (pente à moins de 1 % de l'unité) |
| F442 | 2 | 5/5 | PID OBD $42 : Tension du calculateur (V, raw/1000) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; valeur cohérente avec les autres calculateurs ; suit la tension mesurée par l'adaptateur au repos, en charge rapide et en charge alternative |
| F446 | 1 | 5/5 | PID OBD $46 : Température d'air ambiant (°C, raw-40) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; valeur cohérente avec les autres calculateurs ; plausible en roulage, pas encore comparé au tableau de bord |
| F449 | 1 | 5/5 | PID OBD $49 : Position pédale d'accélérateur D (%, raw/2.55) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; suit le PID normalisé de position de pédale en roulage |
| F44A | 1 | 5/5 | PID OBD $4A : Position pédale d'accélérateur E (%, raw/2.55) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; suit le PID normalisé de position de pédale en roulage |
| F45B | 1 | 5/5 | PID OBD $5B : Charge restante batterie hybride/VE (%, raw/2.55) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; valeur cohérente avec les autres calculateurs ; concorde avec l'état de charge du Mode 01 à un point près en roulage |
| F49A | 6 | 5/5 | PID OBD $9A : Données système hybride/VE (tension HT = octets 3-4 / 64) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; valeur cohérente avec les autres calculateurs ; les octets 5-6, signés, / 10 donnent le courant du pack en A, positif en décharge : concorde avec le courant du BMS (DADB 229284) sur les tronçons stables d'un relevé sur route ; tension et courant retardent tous deux d'environ une demi-seconde sur les lectures du BMS |
| F4A6 | 4 | 5/5 | PID OBD $A6 : Odomètre (km, raw/10) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; valeur cohérente avec les autres calculateurs ; confirmé sur trois trajets |
| 0106 | 1 | 4/5 | Contact coupé | 7 coupé, 0 mis |  | inverse de 22E16A, mêmes instants |
| 0129 | 2 | 4/5 | Tension réseau 12 V (V) | raw/100 [V] | 0x0546 -> 13.5 V | identique au miroir du PID OBD F442 ; même DID sur l'onduleur ; suit 22F442 et la tension mesurée par l'adaptateur au repos, en charge rapide et en charge alternative |
| 012C | 1 | 4/5 | État d'éveil du véhicule | 0 veille (y compris en charge contact coupé), 1 éveillé, 3 prêt à rouler |  | le passage à 3 ne dépend pas de la position D |
| 0159 | 2 | 4/5 | Tension réseau 12 V, 2e mesure (V) | raw/100 [V] | 0x0546 -> 13.5 V | même valeur que 0129 ; même DID sur l'onduleur ; suit 22F442 et la tension mesurée par l'adaptateur au repos, en charge rapide et en charge alternative |
| 017D | 4 | 4/5 | Compteur de distance par pas de 10 m | raw, grand décalage |  | le nombre de pas correspond à la distance parcourue sur deux trajets (10 m par pas) |
| 0193 | 1 | 4/5 | Prêt à rouler | 4 prêt, 0 sinon |  | bascule avec 22012C sur trois relevés |
| 019D | 2 | 4/5 | Régime moteur (tr/min) | raw-32768 |  | proportionnel à la vitesse (environ 84 tr/min par km/h, r > 0,999), négatif en marche arrière |
| 01BA | 1 | 4/5 | Prêt à rouler | 1 prêt, 0 sinon |  | bascule avec 22012C ; 220319 vaut aussi 1 en charge |
| 01C2 | 1 | 4/5 | État d'alimentation | 1 prête à rouler, 2 éteinte, 0 contact mis sans être prête |  | suit 22E16A et 220193 sur des cycles répétés éteinte, contact, prête dans deux relevés ; concorde avec l'état d'éveil (22012C) et l'état du contact (22E16A) à chaque lecture d'un relevé sur route, d'un relevé de charge rapide et d'un relevé de charge alternative, y compris une phase contact mis sans prête |
| 01E8 | 1 | 4/5 | Contact mis | 1 mis, 0 coupé |  | mise et coupure du contact retrouvées sur deux relevés |
| 01EB | 2 | 4/5 | Pédale d'accélérateur, piste 1 (brut, mV ?) | raw |  | suit 22F449 ; non nulle au repos, environ trois fois plus à la plus grande course relevée |
| 01EC | 2 | 4/5 | Pédale d'accélérateur, piste 2 (brut, mV ?) | raw |  | vaut la moitié de la piste 1 (r > 0,999) |
| 0219 | 1 | 4/5 | Prêt à rouler | 1 prêt, 0 sinon |  | bascule avec 22012C ; 220319 vaut aussi 1 en charge |
| 0256 | 1 | 4/5 | État combiné : prêt à rouler ou charge | 170 prêt à rouler, 85 charge alternative, 43 charge rapide, 0 sinon |  | bascule avec 22012C et dans les deux types de charge |
| 026F | 2 | 4/5 | État de charge (%) | raw x 100 / 65535 |  | concorde avec l'état de charge du Mode 01 à un point près, comme 22F45B ; égal à l'état de charge utilisateur du BMS (DADB 229002) au centième de point près sur un relevé sur route |
| 02C5 | 1 | 4/5 | Contact mis | 1 mis, 0 coupé |  | mise et coupure du contact retrouvées sur deux relevés |
| 02D3 | 1 | 4/5 | État d'alimentation, autre codage | 6 prête à rouler, 3 contact mis sans prête, 2 éteinte et éveillée, 0 superviseur en veille, 5 vu autour de l'endormissement et du réveil en charge |  | suit 22E16A et 220193 sur des cycles répétés éteinte, contact, prête dans deux relevés ; concorde avec l'état d'éveil (22012C) et l'état du contact (22E16A) dans un relevé sur route et deux relevés de charge ; les valeurs 0 et 5 n'apparaissent qu'en charge |
| 0319 | 1 | 4/5 | Prêt à rouler | 1 prêt, 0 sinon |  | bascule avec 22012C ; 220319 vaut aussi 1 en charge |
| 033E | 1 | 4/5 | Contact coupé | 1 coupé, 0 mis ; 3 en charge contact coupé |  | inverse de 22E16A, mêmes instants |
| 0349 | 1 | 4/5 | Prêt à rouler | 2 prêt, 0 sinon |  | bascule avec 22012C |
| 0430 | 4 | 4/5 | Compteur de temps (s) | raw, grand décalage |  | +1 par seconde en suivi direct |
| 3048 | 2 | 4/5 | Puissance de charge (kW entiers) | raw |  | correspond à la puissance de charge en charge rapide et en charge alternative (kW entiers), nul hors charge ; égale tension fois courant du BMS au kW près pendant toute une seconde charge rapide ; la borne affiche quelques kW de plus ; tronqué, non arrondi, au kW entier en charge alternative |
| 30C7 | 2 | 4/5 | Régime de roue (tr/min) | raw |  | proportionnel à la vitesse, avec un rapport qui correspond à la circonférence du pneu |
| 30C8 | 2 | 4/5 | Régime de roue (tr/min) | raw |  | proportionnel à la vitesse, avec un rapport qui correspond à la circonférence du pneu |
| 30DC | 2 | 4/5 | Régime moteur (tr/min), signé | signé 16 bits |  | se superpose à 22019D |
| 30DF | 4 | 4/5 | Compteur de temps (s) | raw, grand décalage |  | +1 par seconde en suivi direct |
| 30E2 | 4 | 4/5 | Compteur de temps (s) | raw, grand décalage |  | +1 par seconde en suivi direct |
| 318A | 4 | 4/5 | Compteur de temps (s) | raw, grand décalage |  | +1 par seconde en suivi direct |
| 318B | 4 | 4/5 | Compteur de temps (s) | raw, grand décalage |  | +1 par seconde en suivi direct |
| 31A7 | 1 | 4/5 | Contact mis | 1 mis, 0 coupé |  | mise et coupure du contact retrouvées sur deux relevés |
| E16A | 1 | 4/5 | Contact mis | 1 mis, 0 coupé |  | mise et coupure du contact retrouvées sur deux relevés |
| F0D3 | 3 | 4/5 | Compteur de temps (min) | raw |  | +1 par minute en suivi direct ; le nom « Display_Temperature », repris d'une autre base, ne s'applique pas |
| F400 | 4 | 4/5 | PID OBD $00 : PIDs supportés 01-20 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F403 | 2 | 4/5 | PID OBD $03 : État du système carburant |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F41F | 2 | 4/5 | PID OBD $1F : Temps depuis le démarrage (s) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F420 | 4 | 4/5 | PID OBD $20 : PIDs supportés 21-40 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F440 | 4 | 4/5 | PID OBD $40 : PIDs supportés 41-60 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F451 | 1 | 4/5 | PID OBD $51 : Type d'énergie (8 = électrique) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F460 | 4 | 4/5 | PID OBD $60 : PIDs supportés 61-80 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F461 | 1 | 4/5 | PID OBD $61 : Couple demandé par le conducteur (%, raw-125) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; constant en roulage et dans toutes les positions du sélecteur : présent mais non alimenté |
| F465 | 2 | 4/5 | PID OBD $65 : Entrées/sorties auxiliaires |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F480 | 4 | 4/5 | PID OBD $80 : PIDs supportés 81-A0 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F4A0 | 4 | 4/5 | PID OBD $A0 : PIDs supportés A1-C0 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F4A4 | 4 | 4/5 | PID OBD $A4 : Rapport de transmission engagé |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; constant en roulage et dans toutes les positions du sélecteur : présent mais non alimenté |
| F4C0 | 4 | 4/5 | PID OBD $C0 : PIDs supportés C1-E0 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F4E0 | 4 | 4/5 | PID OBD $E0 : PIDs supportés E1-FF |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F802 | 17 | 4/5 | InfoType OBD $02 : VIN |  |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) |
| F804 | 144 | 4/5 | InfoType OBD $04 : Identifiants de calibration (CALID) | 237D32290R |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) |
| F806 | 36 | 4/5 | InfoType OBD $06 : Numéros de vérification de calibration (CVN) |  |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) |
| F80A | 20 | 4/5 | InfoType OBD $0A : Nom du calculateur | PCM.-PowertrainCtrl |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) |
| F80F | 17 | 4/5 | InfoType OBD $0F : Numéro d'homologation |  |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) |
| F810 | 1 | 4/5 | InfoType OBD $10 : Identification du protocole |  |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) |

## Probables (139)

| DID | Octets | Indice | Signification | Décodage | Exemple | Preuves et remarques |
|---|---|---|---|---|---|---|
| 01EF | 1 | 4/5 | Contact mis sans être prête | 3 dans cet état, 0 sinon |  | suit 22E16A et 220193 dans deux relevés ; reprend sa valeur pendant une phase contact mis sans prête après une charge rapide, comme le montrent 22E16A et 22012C |
| 0295 | 1 | 4/5 | Accélérateur relâché | 1 pied levé, 0 sinon |  | opposé de la pédale lue sur 22F449 dans trois relevés |
| 029F | 1 | 4/5 | Demande du conducteur à l'accélérateur (%) | brut, 0 au repos à 100 en fin de course |  | monte plus vite que la course de la pédale à mi-course, donc sans doute pris après la loi de pédale ; suit les actions annoncées dans deux relevés ; sur trois relevés sur route il monte avec la position de pédale normalisée (22F449) plus vite que proportionnellement et revient à zéro avec elle |
| 02A8 | 1 | 4/5 | Course de la pédale d'accélérateur | brut, 0 au repos à environ 250 en fin de course |  | proportionnel à la course de la pédale ; suit les actions annoncées dans deux relevés ; sur un relevé sur route, corrélation de 0,9 avec la position de pédale normalisée (22F449), nul chaque fois que la pédale est au repos |
| 02A9 | 1 | 4/5 | Course de la pédale d'accélérateur, seconde piste | brut, 0 au repos à 255 en fin de course |  | proportionnel à la course de la pédale ; suit les actions annoncées dans deux relevés ; sur un relevé sur route, corrélation de 0,95 avec la position de pédale normalisée (22F449), nul chaque fois que la pédale est au repos |
| 02D2 | 1 | 4/5 | Feux de détresse allumés | 1 allumés, 0 éteints |  | suit les feux de détresse annoncés dans trois relevés |
| 032F | 1 | 4/5 | Champ de bits : neutre, pédale de frein, régulateur ou limiteur | bit 4 = sélecteur en N, bit 2 = pédale de frein enfoncée, bit 0 = régulateur ou limiteur de vitesse armé |  | remplace la lecture antérieure « frein et sélecteur » ; suit les actions annoncées dans deux relevés ; le bit 4 concorde avec le sélecteur (22020D) à chaque lecture de trois relevés ultérieurs ; le bit 2 concorde avec la pédale de frein (2201F3) sur un relevé sur route, à la période de lecture près ; le bit 0 est levé dès que l'état du régulateur (220338) n'est pas « coupé », voiture allumée |
| 0330 | 1 | 4/5 | Champ de bits : frein de parking et marche arrière | valeur 16 = frein de parking serré, valeur 2 = R |  | suit 220296 et 220215 |
| 0338 | 1 | 4/5 | État du régulateur de vitesse | 0 coupé, 3 armé, 6 en régulation, 4 suspendu avec une vitesse mémorisée |  | une autre valeur apparaît brièvement quand la voiture devient prête ; armé et coupé suivent les actions annoncées dans deux relevés à l'arrêt ; 6 pendant toute la phase de régulation annoncée et 4 ensuite dans deux relevés sur route |
| 3049 | 2 | 4/5 | Courant de charge rapide (A) | raw |  | proche du courant batterie pendant une charge rapide ; nul en charge alternative ; égal à la valeur absolue du courant du BMS (DADB 229284) pendant toute une seconde charge rapide |
| 3050 | 1 | 4/5 | Charge en cours | 1 tant que le courant de charge circule, 0 sinon |  | 1 pendant une charge rapide et une charge alternative, 0 sur tous les autres relevés ; dans une seconde charge rapide, 1 du début à la fin du courant, à la période de lecture de 20 s près ; dans une seconde charge alternative, 0 câble branché en attente du départ programmé, 1 du début du courant à son arrêt : suit le courant du BMS en alternatif et en continu |
| 3061 | 4 | 4/5 | Énergie chargée cumulée (kWh) ? | raw-0x80000000 |  | à quelques kWh du compteur du BMS (DADB 229243) ; augmente par kWh entiers pendant une charge rapide et pendant une charge alternative ; recoupe DADB 229243 |
| 3063 | 40 | 4/5 | Historique des 10 dernières charges : heure de début (min, temps absolu) | 10 x 4 octets |  | suite de temps absolus décroissants ; fin - début = durée lue en 3064 |
| 3064 | 20 | 4/5 | Historique des 10 dernières charges : durée (min) | 10 x 2 octets |  | égal à 3070 - 3063 pour chaque entrée vérifiée |
| 306E | 40 | 4/5 | Historique des 10 dernières charges : kilométrage (km) | 10 x 4 octets, raw-0x80000000 |  | première entrée égale à l'odomètre actuel |
| 3070 | 40 | 4/5 | Historique des 10 dernières charges : heure de fin (min, temps absolu) | 10 x 4 octets |  | fin - début = durée lue en 3064 |
| 5023 | 2 | 4/5 | Courant de charge rapide (A) | (raw-20000)/10 |  | suit 223049 pendant une charge rapide ; nul en charge alternative ; égal à la valeur absolue du courant du BMS (DADB 229284) pendant toute une seconde charge rapide |
| 502E | 1 | 4/5 | Consigne de SOC de fin de charge (%) | raw [%] | 0x32 -> 50 % | égal à la limite de charge réglée par le propriétaire et au SOC de fin des dernières charges ; inchangé sur tous les relevés en direct, le tableau de bord annonçant la même limite |
| F010 | 16 | 4/5 | Fingerprint (empreinte de programmation) |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F011 | 10 | 4/5 | IndexSrvData (nom de la base diag du calculateur) | RBOSCHEVC3 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F012 | 10 | 4/5 | Numéro de logiciel constructeur (Ref C) | 237D32290R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F0D1 | 1 | 4/5 | Nombre de cycles (compteur lié aux défauts) |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A0 | 1 | 4/5 | diagnosticVersion (version de diagnostic) | 21 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A1 | 10 | 4/5 | Référence pièce (variante Nissan) | 237D40976R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A2 | 10 | 4/5 | Référence du fichier de configuration | 237D32101R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F817 | 16 | 4/5 | InfoType $17 : distances récente et cumulée (0,1 km) | deux mots de 16 bits, 0,1 km chacun : distance récente, distance cumulée |  | mot de cumul à environ 1 km de l'odomètre ; le premier mot (0,1 km) avance comme l'odomètre sur deux trajets |
| 0116 | 2 | 3/5 | État de la chaîne de traction | 0 à 28 selon la phase de démarrage et de roulage, 256 ou 257 en charge |  | séquence 1, 0, 4, 8, 12, 26 au démarrage ; 257 dans les deux types de charge ; le bit 2 suit la pédale de frein et le bit 3 un rapport engagé dans un relevé, c'est donc un champ de bits |
| 012B | 2 | 3/5 | Tension ou consigne du convertisseur 14 V (V) | raw/100 |  | valeurs rondes, plus élevées en charge, identiques à la sortie lue sur DADD 223004 |
| 012D | 2 | 3/5 | Tension ou consigne du convertisseur 14 V (V) | raw/100 |  | valeurs rondes, plus élevées en charge, identiques à la sortie lue sur DADD 223004 |
| 012E | 2 | 3/5 | Tension ou consigne du convertisseur 14 V (V) | raw/100 |  | valeurs rondes, plus élevées en charge, identiques à la sortie lue sur DADD 223004 ; baisse légèrement dès que la voiture n'est plus prête, dans un relevé |
| 0138 | 2 | 3/5 | Tension ou consigne du convertisseur 14 V (V) | raw/100 |  | valeurs rondes, plus élevées en charge, identiques à la sortie lue sur DADD 223004 |
| 01FA | 1 | 3/5 | Pédale d'accélérateur en fin de course | 1 en fin de course, 0 sinon |  | suit les actions annoncées dans deux relevés ; non sollicité dans les relevés ultérieurs sur route et en charge : inchangé |
| 0272 | 1 | 3/5 | Pas prête à rouler | 1 prête, 3 sinon |  | suit 220193 dans deux relevés ; une troisième valeur apparaît pendant environ deux minutes au début d'une charge alternative |
| 0299 | 1 | 3/5 | Réglage de réponse du groupe motopropulseur | 0 normale, 1 éco, 2 sport |  | suit la réponse moteur choisie dans le mode de conduite personnalisé, pas le mode lui-même ; suit les actions annoncées dans deux relevés ; reste à sa valeur normale en mode confort sur trois relevés ultérieurs ; éco et sport non relus |
| 02C6 | 1 | 3/5 | Limiteur de vitesse armé | 1 armé, 0 coupé |  | change en même temps que 22032C ; suit les actions annoncées dans deux relevés ; non sollicité dans les relevés ultérieurs sur route et en charge : inchangé |
| 031E | 1 | 3/5 | Ceinture du conducteur détachée | 1 détachée, 0 bouclée |  | ne réagit pas à la porte seule ; une autre valeur vue une fois porte ouverte, état de la ceinture non noté ; suit les actions annoncées dans deux relevés |
| 032C | 1 | 3/5 | Limiteur de vitesse armé, autre codage | 2 armé, 0 coupé |  | change en même temps que 2202C6 ; suit les actions annoncées dans deux relevés ; non sollicité dans les relevés ultérieurs sur route et en charge : inchangé |
| 034C | 1 | 3/5 | Porte conducteur ouverte | 1 ouverte, 0 fermée |  | suit les actions annoncées dans deux relevés ; change plusieurs fois pendant une charge alternative à des moments compatibles avec les entrées et sorties du conducteur, non annoncées |
| 0393 | 2 | 3/5 | Champ de bits : fin de course de l'accélérateur, limiteur de vitesse | bit 10 = pédale en fin de course, bit 11 = limiteur de vitesse armé |  | les autres bits n'ont pas changé ; suit les actions annoncées dans deux relevés ; non sollicité dans les relevés ultérieurs sur route et en charge : inchangé |
| 0442 | 1 | 3/5 | Réglage de réponse du groupe motopropulseur, autre codage | 1 normale, 3 éco, 2 sport |  | change en même temps que 220299 ; suit les actions annoncées dans deux relevés ; reste à sa valeur normale en mode confort sur trois relevés ultérieurs ; éco et sport non relus |
| 1086 | 1 | 3/5 | Pas prête à rouler, autre codage | 1 prête, 2 sinon, 0 brièvement pendant une transition |  | suit 220193 dans deux relevés |
| 3011 | 1 | 3/5 | État de charge réel (%) | raw/2 |  | égal au SOC réel du BMS (DADB 229001), quelques points au-dessus du SOC affiché ; suit le SOC réel du BMS à un demi-point près sur un relevé sur route |
| 304B | 1 | 3/5 | Charge demandée ou en cours | 1 du branchement (y compris en attente d'un départ programmé) jusqu'à la fin de la charge, 0 sinon |  | 1 pendant une charge rapide et une charge alternative, 0 sur tous les autres relevés ; dans une seconde charge rapide, 1 du début à la fin du courant, à la période de lecture de 20 s près ; dans une seconde charge alternative, déjà 1 câble branché en attente du départ programmé, sans courant, et de nouveau 1 au rebranchement en attente : la lecture « 1 tant que le courant circule » est retirée |
| 304E | 2 | 3/5 | Tension du secteur (V) | raw |  | valeur de l'ordre du secteur en charge alternative, nulle en charge rapide et hors charge ; le chargeur lit la même tension du secteur (DADD 225000) |
| 3058 | 1 | 3/5 | Trappe de charge ouverte ou système de charge éveillé | 1 de l'ouverture de la trappe de charge jusque peu après le débranchement, 0 sinon |  | 1 pendant une charge rapide et une charge alternative, 0 sur tous les autres relevés ; dans une seconde charge rapide, passe à 1 avant les autres états de charge et revient à 0 en dernier, après le débranchement ; dans une seconde charge alternative, monte après l'ouverture annoncée de la trappe de charge et avant le branchement du câble ; reste à 1 entre un débranchement et un rebranchement |
| 305A | 1 | 3/5 | Type de charge | 0 non branché, 1 alternatif, 2 continu |  | une charge de chaque type observée ; seconde charge rapide : 2 du début de la charge jusqu'au débranchement ; seconde charge alternative : 1 dès le câble branché, en attente du départ programmé et avant tout courant |
| 3065 | 10 | 3/5 | Historique des 10 dernières charges : SOC au début (%) | 10 x 1 octet |  | valeurs inférieures à celles de 306D pour la même charge |
| 306B | 20 | 3/5 | Historique des 10 dernières charges : puissance maximale (kW) | 10 x 2 octets |  | les charges alternatives donnent des valeurs faibles, les charges rapides atteignent à peu près le maximum annoncé de la voiture (100 kW) |
| 306C | 20 | 3/5 | Historique des 10 dernières charges : puissance moyenne (kW) | 10 x 2 octets |  | égale à 306B en charge alternative, inférieure sur les charges rapides |
| 306D | 10 | 3/5 | Historique des 10 dernières charges : SOC à la fin (%) | 10 x 1 octet |  | valeurs plausibles pour un SOC de fin de charge ; les dernières charges s'arrêtent à la limite de charge |
| 3076 | 1 | 3/5 | Charge demandée ou en cours | 1 du branchement (y compris en attente d'un départ programmé) jusqu'à la fin de la charge, 0 sinon |  | 1 pendant une charge rapide et une charge alternative, 0 sur tous les autres relevés ; dans une seconde charge rapide, 1 du début à la fin du courant, à la période de lecture de 20 s près ; dans une seconde charge alternative, déjà 1 câble branché en attente du départ programmé, sans courant, et de nouveau 1 au rebranchement en attente : la lecture « 1 tant que le courant circule » est retirée |
| 3083 | 1 | 3/5 | Session de charge ouverte | 1 du branchement au débranchement, y compris en attente d'un départ programmé, 0 sinon |  | 1 pendant une charge rapide et une charge alternative, 0 sur tous les autres relevés ; dans une seconde charge rapide, reste à 1 après l'arrêt du courant, jusqu'au retrait du connecteur ; seconde charge alternative : 1 câble branché en attente, sans courant |
| 3089 | 1 | 3/5 | Session de charge ouverte | 1 du branchement au débranchement, y compris en attente d'un départ programmé, 0 sinon |  | 1 pendant une charge rapide et une charge alternative, 0 sur tous les autres relevés ; dans une seconde charge rapide, reste à 1 après l'arrêt du courant, jusqu'au retrait du connecteur ; seconde charge alternative : 1 câble branché en attente, sans courant |
| 3093 | 1 | 3/5 | Température batterie, moyenne (°C) | raw-40 |  | égale la moyenne des températures batterie du BMS (DADB 229012) au degré entier sur un relevé sur route |
| 30A4 | 1 | 3/5 | Verrouillage centralisé | 1 verrouillé, 0 déverrouillé |  | suit le verrouillage annoncé dans deux relevés ; vaut aussi 1 un instant à l'ouverture de la porte conducteur |
| 30B3 | 1 | 3/5 | Température batterie, maximum (°C) | raw-40 [°C] | 0x3C -> 20 °C | égale le maximum des températures batterie du BMS (DADB 229014) au degré entier sur un relevé sur route |
| 30B4 | 1 | 3/5 | Température batterie, minimum (°C) | raw-40 [°C] | 0x3C -> 20 °C | égale le minimum des températures batterie du BMS (DADB 229013) au degré entier sur un relevé sur route |
| 30B6 | 1 | 3/5 | Température du liquide de la batterie (°C) | raw-40 [°C] | 0x3C -> 20 °C | égale la température du liquide en entrée de batterie du BMS (DADB 2291CD) au degré entier sur un relevé sur route |
| 3145 | 1 | 3/5 | Température du liquide de la batterie (°C) | raw-40 |  | égale la température du liquide en entrée de batterie du BMS (DADB 2291CD) au degré entier sur un relevé sur route |
| 3185 | 1 | 3/5 | Charge en cours, avec le type de charge | 2 charge alternative, 1 charge continue, 0 ou 4 sinon |  | une charge de chaque type observée ; seconde charge rapide : 1 seulement tant que le courant circule ; seconde charge alternative : 0 en attente du départ programmé, 2 seulement tant que le courant circule |
| 5003 | 40 | 3/5 | Historique (10 entrées) : temps absolu (min), évènement de charge ou de préconditionnement | 10 x 4 octets |  | valeurs proches du temps absolu courant |
| 5004 | 40 | 3/5 | Historique (10 entrées) : temps absolu (min) | 10 x 4 octets |  | première entrée identique à 5003 |
| E10F | 2 | 3/5 | État lié au contact | une valeur au repos, une autre contact mis |  | change environ 30 s après la coupure du contact et revient à la remise du contact, dans trois relevés |
| E138 | 1 | 3/5 | État lié au contact | une valeur au repos, une autre contact mis |  | change environ 30 s après la coupure du contact et revient à la remise du contact, dans trois relevés |
| E177 | 1 | 3/5 | Trappe de charge ouverte ou système de charge éveillé | 1 de l'ouverture de la trappe de charge jusque peu après le débranchement, 0 sinon |  | 1 pendant une charge rapide et une charge alternative, 0 sur tous les autres relevés ; dans une seconde charge rapide, passe à 1 avant les autres états de charge et revient à 0 en dernier, après le débranchement ; dans une seconde charge alternative, monte après l'ouverture annoncée de la trappe de charge et avant le branchement du câble ; reste à 1 entre un débranchement et un rebranchement |
| F013 | 10 | 3/5 | Secondary Operational Reference |  |  | même DID nommé dans CanZE (ABS-VDC) |
| F0A5 | 1 | 3/5 | FOTA cancel counter |  |  | même DID nommé dans CanZE (LBC2) |
| F4B2 | 1 | 3/5 | PID OBD $B2 (SAE J1979DA, contenu non décodé) |  |  | plage F4xx = miroir des PIDs OBD ; PID absent de la table de référence utilisée |
| F4B3 | 19 | 3/5 | PID OBD $B3 (SAE J1979DA, contenu non décodé) |  |  | plage F4xx = miroir des PIDs OBD ; PID absent de la table de référence utilisée |
| F4BE | 10 | 3/5 | PID OBD $BE (SAE J1979DA, contenu non décodé) |  |  | plage F4xx = miroir des PIDs OBD ; PID absent de la table de référence utilisée |
| F816 | 32 | 3/5 | InfoType OBD $16 (compteurs d'usage SAE J1979-2, non décodé) |  |  | plage F8xx = miroir des InfoTypes OBD |
| F819 | 24 | 3/5 | InfoType OBD $19 (compteurs d'usage SAE J1979-2, non décodé) |  |  | plage F8xx = miroir des InfoTypes OBD |
| F81C | 24 | 3/5 | InfoType OBD $1C (compteurs d'usage SAE J1979-2, non décodé) |  |  | plage F8xx = miroir des InfoTypes OBD |
| F81D | 32 | 3/5 | InfoType OBD $1D (compteurs d'usage SAE J1979-2, non décodé) |  |  | plage F8xx = miroir des InfoTypes OBD |
| F88B | 8 | 3/5 | InfoType OBD $8B (compteurs d'usage SAE J1979-2, non décodé) |  |  | plage F8xx = miroir des InfoTypes OBD |
| F896 | 8 | 3/5 | InfoType OBD $96 (compteurs d'usage SAE J1979-2, non décodé) |  |  | plage F8xx = miroir des InfoTypes OBD |
| F8A2 | 8 | 3/5 | InfoType OBD $A2 (compteurs d'usage SAE J1979-2, non décodé) |  |  | plage F8xx = miroir des InfoTypes OBD |
| F8A5 | 1 | 3/5 | InfoType OBD $A5 (compteurs d'usage SAE J1979-2, non décodé) |  |  | plage F8xx = miroir des InfoTypes OBD |
| F8A6 | 2 | 3/5 | InfoType OBD $A6 (compteurs d'usage SAE J1979-2, non décodé) |  |  | plage F8xx = miroir des InfoTypes OBD |
| F8A7 | 2 | 3/5 | InfoType OBD $A7 (compteurs d'usage SAE J1979-2, non décodé) |  |  | plage F8xx = miroir des InfoTypes OBD |
| 012F | 1 | 2/5 | État propre à la charge alternative | raw |  | ne change qu'en charge alternative ; constant sur des cycles répétés éteinte, contact, prête dans deux relevés, ce qui écarte la lecture « contact coupé » ; n'a pas changé pendant une charge rapide avec le superviseur en veille ; dans une seconde charge alternative, change pendant deux des périodes de veille du superviseur et revient ensuite |
| 013C | 1 | 2/5 | Charge du réseau 12 V | brut |  | monte avec la pédale de frein, la direction, la ventilation et le dégivrage arrière, baisse voiture éteinte, dans un relevé ; unité inconnue |
| 0186 | 1 | 2/5 | Conditionnement d'air en marche (froid ou chaud) ? | 6 active, 1 coupée |  | mêmes valeurs en air froid et en air chaud ; change en même temps que 220186, 22018F, 220401, 223072 et 22E157 dans trois relevés ; l'organe concerné n'est pas établi ; prend aussi la valeur de marche voiture éteinte dans un relevé, inexpliqué |
| 018F | 1 | 2/5 | Conditionnement d'air en marche (froid ou chaud) ? | 6 active, 1 coupée |  | mêmes valeurs en air froid et en air chaud ; change en même temps que 220186, 22018F, 220401, 223072 et 22E157 dans trois relevés ; l'organe concerné n'est pas établi ; prend aussi la valeur de marche voiture éteinte dans un relevé, inexpliqué |
| 019F | 2 | 2/5 | Accélération longitudinale ? | raw, centré vers 10240 |  | corrélation de 0,86 avec l'accélération du calculateur de frein |
| 01D3 | 40 | 2/5 | Table de kilométrages (km) | 10 x 4 octets, raw-0xFF800000 |  | égal à l'odomètre à 1 km près |
| 0265 | 1 | 2/5 | État qui suit la veille du superviseur | raw |  | change quand l'état d'éveil (22012C) passe à 0 et revient quand il quitte 0, pendant une charge rapide voiture éteinte ; vu d'abord en charge alternative, d'où la lecture antérieure « propre à la charge alternative », retirée ; constant sur des cycles répétés éteinte, contact, prête, pendant lesquels le superviseur ne se met pas en veille ; dans une charge alternative pendant laquelle le superviseur s'est endormi et réveillé plusieurs fois, actif seulement dans les périodes de veille, à la période de lecture près |
| 02AA | 1 | 2/5 | Pédale d'accélérateur, autre échelle | brut, 0 au repos à 255 en fin de course |  | suit la pédale mais pas proportionnellement à 2202A8 ; suit les actions annoncées dans deux relevés |
| 032D | 1 | 2/5 | État qui suit la veille du superviseur | raw |  | change quand l'état d'éveil (22012C) passe à 0 et revient quand il quitte 0, pendant une charge rapide voiture éteinte ; vu d'abord en charge alternative, d'où la lecture antérieure « propre à la charge alternative », retirée ; constant sur des cycles répétés éteinte, contact, prête, pendant lesquels le superviseur ne se met pas en veille ; dans une charge alternative pendant laquelle le superviseur s'est endormi et réveillé plusieurs fois, actif seulement dans les périodes de veille, à la période de lecture près |
| 032E | 1 | 2/5 | État qui suit la veille du superviseur | raw |  | change quand l'état d'éveil (22012C) passe à 0 et revient quand il quitte 0, pendant une charge rapide voiture éteinte ; vu d'abord en charge alternative, d'où la lecture antérieure « propre à la charge alternative », retirée ; constant sur des cycles répétés éteinte, contact, prête, pendant lesquels le superviseur ne se met pas en veille ; dans une charge alternative pendant laquelle le superviseur s'est endormi et réveillé plusieurs fois, actif seulement dans les périodes de veille, à la période de lecture près |
| 03E2 | 1 | 2/5 | État qui suit la veille du superviseur | raw |  | change quand l'état d'éveil (22012C) passe à 0 et revient quand il quitte 0, pendant une charge rapide voiture éteinte ; vu d'abord en charge alternative, d'où la lecture antérieure « propre à la charge alternative », retirée ; constant sur des cycles répétés éteinte, contact, prête, pendant lesquels le superviseur ne se met pas en veille ; dans une charge alternative pendant laquelle le superviseur s'est endormi et réveillé plusieurs fois, actif seulement dans les périodes de veille, à la période de lecture près |
| 03E3 | 1 | 2/5 | État qui suit la veille du superviseur | raw |  | change quand l'état d'éveil (22012C) passe à 0 et revient quand il quitte 0, pendant une charge rapide voiture éteinte ; vu d'abord en charge alternative, d'où la lecture antérieure « propre à la charge alternative », retirée ; constant sur des cycles répétés éteinte, contact, prête, pendant lesquels le superviseur ne se met pas en veille ; dans une charge alternative pendant laquelle le superviseur s'est endormi et réveillé plusieurs fois, actif seulement dans les périodes de veille, à la période de lecture près |
| 03E4 | 1 | 2/5 | État qui suit la veille du superviseur | raw |  | change quand l'état d'éveil (22012C) passe à 0 et revient quand il quitte 0, pendant une charge rapide voiture éteinte ; vu d'abord en charge alternative, d'où la lecture antérieure « propre à la charge alternative », retirée ; constant sur des cycles répétés éteinte, contact, prête, pendant lesquels le superviseur ne se met pas en veille ; dans une charge alternative pendant laquelle le superviseur s'est endormi et réveillé plusieurs fois, actif seulement dans les périodes de veille, à la période de lecture près |
| 03E7 | 1 | 2/5 | État qui suit la veille du superviseur | raw |  | change quand l'état d'éveil (22012C) passe à 0 et revient quand il quitte 0, pendant une charge rapide voiture éteinte ; vu d'abord en charge alternative, d'où la lecture antérieure « propre à la charge alternative », retirée ; constant sur des cycles répétés éteinte, contact, prête, pendant lesquels le superviseur ne se met pas en veille ; dans une charge alternative pendant laquelle le superviseur s'est endormi et réveillé plusieurs fois, actif seulement dans les périodes de veille, à la période de lecture près |
| 03FA | 1 | 2/5 | État qui suit la veille du superviseur | raw |  | change quand l'état d'éveil (22012C) passe à 0 et revient quand il quitte 0, pendant une charge rapide voiture éteinte ; vu d'abord en charge alternative, d'où la lecture antérieure « propre à la charge alternative », retirée ; constant sur des cycles répétés éteinte, contact, prête, pendant lesquels le superviseur ne se met pas en veille ; dans une charge alternative pendant laquelle le superviseur s'est endormi et réveillé plusieurs fois, actif seulement dans les périodes de veille, à la période de lecture près |
| 0401 | 1 | 2/5 | Conditionnement d'air en marche (froid ou chaud) ? | 40 active, 10 coupée |  | mêmes valeurs en air froid et en air chaud ; change en même temps que 220186, 22018F, 220401, 223072 et 22E157 dans trois relevés ; l'organe concerné n'est pas établi |
| 0408 | 1 | 2/5 | État qui suit la veille du superviseur | raw |  | change quand l'état d'éveil (22012C) passe à 0 et revient quand il quitte 0, pendant une charge rapide voiture éteinte ; vu d'abord en charge alternative, d'où la lecture antérieure « propre à la charge alternative », retirée ; constant sur des cycles répétés éteinte, contact, prête, pendant lesquels le superviseur ne se met pas en veille ; dans une charge alternative pendant laquelle le superviseur s'est endormi et réveillé plusieurs fois, actif seulement dans les périodes de veille, à la période de lecture près |
| 3068 | 10 | 2/5 | Historique des 10 dernières charges : température (°C), début ou batterie | 10 x 1 octet, raw-40 |  | plage de température plausible après retrait de 40 |
| 3069 | 10 | 2/5 | Historique des 10 dernières charges : température (°C), fin ou prise | 10 x 1 octet, raw-40 |  | plage de température plausible ; 0x28 (0 °C) sur les entrées vides |
| 3072 | 1 | 2/5 | Conditionnement d'air en marche (froid ou chaud) ? | 245 active, 25 coupée |  | mêmes valeurs en air froid et en air chaud ; change en même temps que 220186, 22018F, 220401, 223072 et 22E157 dans trois relevés ; l'organe concerné n'est pas établi ; prend une valeur proche de celle de marche pendant quelques minutes au début d'une charge rapide, voiture éteinte, alors que la température du liquide de la batterie monte et que 220401 reste coupé : reflète peut-être une demande thermique pour la batterie autant que le conditionnement d'air de l'habitacle |
| 3087 | 1 | 2/5 | État propre à la charge alternative | raw |  | ne change qu'en charge alternative ; constant sur des cycles répétés éteinte, contact, prête dans deux relevés, ce qui écarte la lecture « contact coupé » ; n'a pas changé pendant une charge rapide avec le superviseur en veille ; dans une seconde charge alternative, 1 de peu après le début du courant à peu après le débranchement, 0 en attente du départ programmé |
| 3088 | 1 | 2/5 | Charge en cours (charge rapide) ? | 1 en charge, 0 sinon |  | 1 du début à la fin du courant dans une charge rapide ; nul sur tous les autres relevés lus à ce jour ; nul pendant toute une charge alternative |
| 31D2 | 1 | 2/5 | État lié à la ceinture du conducteur | 2 au repos, 1 autour des actions sur la ceinture |  | a changé une fois sans que 22031E change |
| 5029 | 2 | 2/5 | Consigne ou limite de courant de charge rapide (A) | raw/10 |  | part haut puis descend par paliers pendant une charge rapide ; nul en charge alternative ; dans une seconde charge rapide le courant réel reste au-dessus pendant l'essentiel de la charge : ce n'est pas la consigne suivie |
| 502D | 2 | 2/5 | Grandeur de courant de charge | raw/10 ? |  | suit le niveau de courant dans les deux types de charge, échelle non comprise |
| E157 | 2 | 2/5 | Conditionnement d'air en marche (froid ou chaud) ? | 9599 active, 999 coupée |  | mêmes valeurs en air froid et en air chaud ; change en même temps que 220186, 22018F, 220401, 223072 et 22E157 dans trois relevés ; l'organe concerné n'est pas établi ; prend une valeur proche de celle de marche pendant quelques minutes au début d'une charge rapide, voiture éteinte, alors que la température du liquide de la batterie monte et que 220401 reste coupé : reflète peut-être une demande thermique pour la batterie autant que le conditionnement d'air de l'habitacle |
| F4B7 | 7 | 2/5 | PID OBD $B7 : températures (°C) ? | raw-40 par octet |  | octets dans une plage de température plausible après retrait de 40 |
| 01A1 | 2 | 1/5 | Suit la tension du pack | raw |  | corrélation de 0,975 avec 2202C1, échelle non comprise |
| 0259 | 1 | 1/5 | Tension du réseau 12 V ? | brut / 4 ? |  | baisse d'un pas sous forte charge 12 V, dans un relevé |
| 0324 | 1 | 1/5 | Température (°C) | raw-40 |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve |
| 0386 | 1 | 1/5 | Évènement fugitif de la commande des aides à la conduite | 0, non nul pendant un cycle de lecture |  | non nul pendant un cycle quand le régulateur ou le limiteur est manœuvré, dans deux relevés |
| 03F2 | 1 | 1/5 | Évènement fugitif de la commande des aides à la conduite | 0, non nul pendant un cycle de lecture |  | non nul pendant un cycle quand le régulateur ou le limiteur est manœuvré, dans deux relevés |
| 10D4 | 2 | 1/5 | Seuil ou consigne lié au roulage | raw |  | un niveau à l'arrêt, un plus haut en roulage, un intermédiaire en charge |
| 1153 | 2 | 1/5 | Suit la tension du pack | raw |  | corrélation de 0,975 avec 2202C1, échelle non comprise |
| 123F | 1 | 1/5 | Demande de chauffage ? | brut |  | non nul chauffage au maximum dans un relevé, et une fois sans action annoncée |
| 304C | 1 | 1/5 | Température (°C) | raw-40 |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve |
| 3052 | 1 | 1/5 | Grandeur du côté alternatif de la charge | raw |  | non nul en charge alternative seulement ; 223052 ne vaut pas la limite de courant alternatif lue sur le chargeur |
| 3053 | 1 | 1/5 | Grandeur du côté alternatif de la charge | raw |  | non nul en charge alternative seulement ; 223052 ne vaut pas la limite de courant alternatif lue sur le chargeur |
| 3055 | 1 | 1/5 | Grandeur du côté alternatif de la charge | raw |  | non nul en charge alternative seulement ; 223052 ne vaut pas la limite de courant alternatif lue sur le chargeur |
| 3056 | 1 | 1/5 | Grandeur liée à la charge | raw |  | valeur non nulle pendant les deux charges, non interprétée |
| 306A | 10 | 1/5 | Historique des 10 dernières charges : température (°C), autre capteur | 10 x 1 octet, raw-40 |  | tout à 0x28, valeur de repos des tables voisines |
| 3075 | 2 | 1/5 | Grandeur liée à la charge | raw |  | valeur non nulle pendant les deux charges, non interprétée |
| 308C | 1 | 1/5 | Seuil ou consigne lié au roulage | raw |  | un niveau à l'arrêt, un plus haut en roulage, un intermédiaire en charge |
| 30A2 | 1 | 1/5 | Grandeur liée à la charge | raw |  | valeur non nulle pendant les deux charges, non interprétée |
| 30A3 | 1 | 1/5 | Grandeur du côté alternatif de la charge | raw |  | non nul en charge alternative seulement ; 223052 ne vaut pas la limite de courant alternatif lue sur le chargeur |
| 30BA | 1 | 1/5 | Tension du réseau 12 V ? | brut / 4 ? |  | même comportement que 220259 |
| 30BC | 1 | 1/5 | Seuil ou consigne lié au roulage | raw |  | un niveau à l'arrêt, un plus haut en roulage, un intermédiaire en charge |
| 31D6 | 4 | 1/5 | Compteur lié à la charge ? | raw |  | avance pendant une charge rapide seulement |
| 501E | 1 | 1/5 | Température (°C) | raw-40 |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve |
| 501F | 1 | 1/5 | Température (°C) | raw-40 |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve |
| 5025 | 1 | 1/5 | Température (°C) | raw-40 |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve |
| 5026 | 1 | 1/5 | Température (°C) | raw-40 |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve |
| 5027 | 1 | 1/5 | Température (°C) | raw-40 |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve |
| 5028 | 2 | 1/5 | Grandeur liée à la charge | raw |  | non nulle en charge seulement, non interprétée |
| 502C | 2 | 1/5 | Grandeur liée à la charge | raw |  | non nulle en charge seulement, non interprétée |
| E10D | 2 | 1/5 | Seuil ou consigne lié au roulage | raw |  | un niveau à l'arrêt, un plus haut en roulage, un intermédiaire en charge |
| E141 | 4 | 1/5 | Grandeur liée à la charge | raw |  | valeur non nulle pendant les deux charges, non interprétée |
| E149 | 2 | 1/5 | Grandeur liée à la charge | raw |  | valeur non nulle pendant les deux charges, non interprétée |
| E187 | 2 | 1/5 | Grandeur liée à la charge | raw |  | valeur non nulle pendant les deux charges, non interprétée |

## Inconnus (804)

| DID | Octets | Remarques |
|---|---|---|
| 0107 | 1 |  |
| 0108 | 1 |  |
| 0117 | 1 | tout à zéro au scan à l'arrêt |
| 0118 | 4 |  |
| 0119 | 4 |  |
| 011A | 4 |  |
| 011B | 4 |  |
| 011C | 4 |  |
| 011D | 4 |  |
| 012A | 1 | tout à zéro au scan à l'arrêt |
| 0130 | 2 |  |
| 0131 | 1 | tout à zéro au scan à l'arrêt |
| 0132 | 1 | tout à zéro au scan à l'arrêt |
| 0133 | 1 |  |
| 0134 | 1 |  |
| 0137 | 1 |  |
| 013E | 2 |  |
| 013F | 1 |  |
| 0153 | 1 | tout à zéro au scan à l'arrêt |
| 0154 | 1 | tout à zéro au scan à l'arrêt |
| 0155 | 2 | tout à zéro au scan à l'arrêt |
| 0158 | 1 |  |
| 015C | 2 |  |
| 015D | 2 | constant dans toutes les situations : pas une mesure du réseau 12 V |
| 015E | 2 |  |
| 015F | 2 |  |
| 016F | 4 |  |
| 0170 | 1 | tout à zéro au scan à l'arrêt |
| 0174 | 2 |  |
| 0178 | 1 | tout à zéro au scan à l'arrêt |
| 0179 | 1 | tout à zéro au scan à l'arrêt |
| 017A | 1 | tout à zéro au scan à l'arrêt |
| 017B | 1 | tout à zéro au scan à l'arrêt |
| 017C | 1 | tout à zéro au scan à l'arrêt |
| 017E | 1 |  |
| 0181 | 1 |  |
| 0182 | 1 | tout à zéro au scan à l'arrêt |
| 0183 | 1 | tout à zéro au scan à l'arrêt |
| 0184 | 1 | tout à zéro au scan à l'arrêt |
| 0185 | 1 | tout à zéro au scan à l'arrêt |
| 0187 | 1 | tout à zéro au scan à l'arrêt |
| 0189 | 2 |  |
| 018A | 4 |  |
| 018B | 1 | tout à zéro au scan à l'arrêt |
| 018C | 2 | tout à zéro au scan à l'arrêt |
| 018D | 2 |  |
| 018E | 2 | tout à 0xFF |
| 0190 | 1 | tout à zéro au scan à l'arrêt |
| 0191 | 1 |  |
| 0192 | 1 |  |
| 0194 | 1 | tout à zéro au scan à l'arrêt |
| 0195 | 1 |  |
| 0196 | 2 | monte bien au-delà du niveau du 12 V en roulage : pas la tension du réseau 12 V |
| 0197 | 2 |  |
| 0198 | 2 |  |
| 0199 | 2 |  |
| 019A | 2 |  |
| 019B | 2 | tout à zéro au scan à l'arrêt |
| 019C | 2 |  |
| 019E | 2 | tout à zéro au scan à l'arrêt |
| 01A2 | 4 |  |
| 01A3 | 1 | lent, plage étroite ; pas une température avec un décalage de 40 |
| 01A4 | 1 |  |
| 01A5 | 1 |  |
| 01A6 | 1 | tout à zéro au scan à l'arrêt |
| 01A7 | 1 | tout à zéro au scan à l'arrêt |
| 01A8 | 1 | tout à zéro au scan à l'arrêt |
| 01A9 | 1 | tout à zéro au scan à l'arrêt |
| 01AA | 1 | tout à zéro au scan à l'arrêt |
| 01AB | 1 | tout à zéro au scan à l'arrêt |
| 01AC | 1 | tout à zéro au scan à l'arrêt |
| 01AD | 1 | tout à zéro au scan à l'arrêt |
| 01AE | 1 | tout à zéro au scan à l'arrêt |
| 01AF | 1 | tout à zéro au scan à l'arrêt |
| 01B0 | 1 | tout à zéro au scan à l'arrêt |
| 01B1 | 1 | tout à zéro au scan à l'arrêt |
| 01B2 | 1 | tout à zéro au scan à l'arrêt |
| 01B3 | 1 | tout à zéro au scan à l'arrêt |
| 01B4 | 1 | tout à zéro au scan à l'arrêt |
| 01B5 | 1 | tout à zéro au scan à l'arrêt |
| 01B6 | 1 | tout à zéro au scan à l'arrêt |
| 01B7 | 2 | tout à zéro au scan à l'arrêt |
| 01B8 | 2 | tout à zéro au scan à l'arrêt |
| 01BE | 2 |  |
| 01BF | 2 |  |
| 01C3 | 1 |  |
| 01C4 | 4 |  |
| 01C5 | 20 | table ou structure |
| 01C6 | 120 | table ou structure |
| 01C7 | 40 | table ou structure |
| 01C8 | 2 |  |
| 01C9 | 120 | tout à zéro au scan à l'arrêt |
| 01CA | 20 | table ou structure |
| 01CB | 60 | table ou structure |
| 01CC | 20 | table ou structure |
| 01CD | 60 | table ou structure |
| 01CE | 20 | table ou structure |
| 01CF | 60 | table ou structure |
| 01D0 | 20 | table ou structure |
| 01D1 | 60 | table ou structure |
| 01D2 | 120 | table ou structure |
| 01D4 | 120 | table ou structure |
| 01D5 | 10 | table ou structure |
| 01D6 | 30 | tout à zéro au scan à l'arrêt |
| 01D7 | 10 | table ou structure |
| 01D8 | 30 | tout à zéro au scan à l'arrêt |
| 01D9 | 40 | table ou structure |
| 01DA | 120 | table ou structure |
| 01DB | 40 | table ou structure |
| 01DC | 120 | table ou structure |
| 01DD | 2 |  |
| 01DE | 2 |  |
| 01E3 | 10 | tout à zéro au scan à l'arrêt |
| 01E4 | 40 | table ou structure |
| 01E5 | 4 |  |
| 01E6 | 4 |  |
| 01E7 | 10 | tout à zéro au scan à l'arrêt |
| 01E9 | 1 | tout à zéro au scan à l'arrêt |
| 01EA | 2 |  |
| 01ED | 2 |  |
| 01EE | 1 | tout à zéro au scan à l'arrêt |
| 01F5 | 2 | tout à zéro au scan à l'arrêt |
| 01FB | 1 | tout à zéro au scan à l'arrêt |
| 0204 | 1 |  |
| 0205 | 1 | tout à zéro au scan à l'arrêt |
| 020C | 1 | tout à zéro au scan à l'arrêt |
| 0210 | 1 | tout à zéro au scan à l'arrêt |
| 0217 | 1 | tout à zéro au scan à l'arrêt |
| 021B | 1 | tout à zéro au scan à l'arrêt |
| 021C | 2 | tout à zéro au scan à l'arrêt |
| 021D | 2 | tout à zéro au scan à l'arrêt |
| 0223 | 1 | tout à zéro au scan à l'arrêt |
| 0239 | 1 | tout à zéro au scan à l'arrêt |
| 023B | 1 |  |
| 023E | 2 | tout à zéro au scan à l'arrêt |
| 023F | 2 | tout à zéro au scan à l'arrêt |
| 0241 | 2 | tout à zéro au scan à l'arrêt |
| 0242 | 2 | tout à zéro au scan à l'arrêt |
| 0243 | 2 | tout à zéro au scan à l'arrêt |
| 0244 | 2 | tout à zéro au scan à l'arrêt |
| 0245 | 2 | tout à zéro au scan à l'arrêt |
| 0246 | 2 | tout à zéro au scan à l'arrêt |
| 0247 | 2 | tout à zéro au scan à l'arrêt |
| 0249 | 2 | tout à zéro au scan à l'arrêt |
| 024A | 2 | tout à zéro au scan à l'arrêt |
| 0257 | 4 | tout à zéro au scan à l'arrêt |
| 0258 | 2 |  |
| 025D | 4 |  |
| 025E | 2 | tout à zéro au scan à l'arrêt |
| 025F | 1 |  |
| 0261 | 1 |  |
| 0262 | 4 | tout à 0xFF |
| 0264 | 1 |  |
| 0266 | 1 | tout à zéro au scan à l'arrêt |
| 0267 | 2 | tout à zéro au scan à l'arrêt |
| 0269 | 4 |  |
| 026C | 2 |  |
| 026D | 1 | bascule pendant les actions sur la climatisation sans lien net, dans trois relevés |
| 026E | 2 | tout à zéro au scan à l'arrêt |
| 0270 | 2 | tout à zéro au scan à l'arrêt |
| 0271 | 1 |  |
| 0273 | 1 | tout à zéro au scan à l'arrêt |
| 0274 | 1 | tout à zéro au scan à l'arrêt |
| 0275 | 1 | tout à zéro au scan à l'arrêt |
| 0276 | 1 | tout à zéro au scan à l'arrêt |
| 0277 | 1 | tout à zéro au scan à l'arrêt |
| 0278 | 1 | tout à zéro au scan à l'arrêt |
| 0279 | 1 | tout à zéro au scan à l'arrêt |
| 027A | 2 | tout à zéro au scan à l'arrêt |
| 0283 | 2 | tout à zéro au scan à l'arrêt |
| 0284 | 1 | tout à zéro au scan à l'arrêt |
| 0285 | 2 | tout à zéro au scan à l'arrêt |
| 0286 | 2 | tout à zéro au scan à l'arrêt |
| 0287 | 2 | tout à zéro au scan à l'arrêt |
| 0288 | 2 | tout à zéro au scan à l'arrêt |
| 0289 | 2 | tout à zéro au scan à l'arrêt |
| 028A | 2 | tout à zéro au scan à l'arrêt |
| 028B | 2 | tout à zéro au scan à l'arrêt |
| 028C | 2 | tout à zéro au scan à l'arrêt |
| 028D | 2 | tout à zéro au scan à l'arrêt |
| 0291 | 1 | tout à zéro au scan à l'arrêt |
| 0292 | 1 |  |
| 0293 | 1 |  |
| 029D | 2 |  |
| 029E | 2 |  |
| 02A1 | 2 |  |
| 02A2 | 2 | tout à zéro au scan à l'arrêt |
| 02A3 | 2 | tout à zéro au scan à l'arrêt |
| 02A6 | 1 |  |
| 02A7 | 1 | tout à zéro au scan à l'arrêt |
| 02B8 | 2 | tout à zéro au scan à l'arrêt |
| 02BD | 2 |  |
| 02C2 | 1 | tout à zéro au scan à l'arrêt |
| 02C3 | 1 |  |
| 02C4 | 1 |  |
| 02C7 | 1 |  |
| 02C8 | 1 |  |
| 02CA | 1 | tout à zéro au scan à l'arrêt |
| 02CC | 1 |  |
| 02CD | 1 | tout à zéro au scan à l'arrêt |
| 02CE | 1 |  |
| 02CF | 1 | tout à zéro au scan à l'arrêt |
| 02D4 | 1 |  |
| 02D5 | 1 | tout à zéro au scan à l'arrêt |
| 0317 | 1 |  |
| 0318 | 1 |  |
| 031A | 1 |  |
| 0323 | 2 |  |
| 0325 | 1 | tout à zéro au scan à l'arrêt |
| 0326 | 2 |  |
| 0327 | 2 | tout à zéro au scan à l'arrêt |
| 0328 | 1 |  |
| 0329 | 1 |  |
| 032A | 2 | tout à zéro au scan à l'arrêt |
| 032B | 2 | tout à zéro au scan à l'arrêt |
| 0331 | 2 | tout à zéro au scan à l'arrêt |
| 0332 | 1 | tout à zéro au scan à l'arrêt |
| 0333 | 2 | tout à zéro au scan à l'arrêt |
| 0334 | 2 | tout à zéro au scan à l'arrêt |
| 0335 | 2 | tout à zéro au scan à l'arrêt |
| 0336 | 1 | tout à zéro au scan à l'arrêt |
| 0337 | 1 | tout à zéro au scan à l'arrêt |
| 0339 | 2 |  |
| 033A | 2 | tout à zéro au scan à l'arrêt |
| 033B | 1 | tout à zéro au scan à l'arrêt |
| 033C | 1 | tout à zéro au scan à l'arrêt |
| 033D | 2 | tout à zéro au scan à l'arrêt |
| 033F | 1 | tout à zéro au scan à l'arrêt |
| 0341 | 1 | tout à zéro au scan à l'arrêt |
| 0342 | 1 | tout à zéro au scan à l'arrêt |
| 0343 | 1 |  |
| 0344 | 1 | tout à zéro au scan à l'arrêt |
| 0345 | 1 |  |
| 0346 | 1 | tout à zéro au scan à l'arrêt |
| 0347 | 1 | tout à zéro au scan à l'arrêt |
| 0348 | 2 | tout à zéro au scan à l'arrêt |
| 034D | 1 | tout à zéro au scan à l'arrêt |
| 034F | 1 | tout à zéro au scan à l'arrêt |
| 0355 | 1 | tout à zéro au scan à l'arrêt |
| 0356 | 1 | tout à zéro au scan à l'arrêt |
| 0357 | 1 | tout à zéro au scan à l'arrêt |
| 0358 | 2 | tout à zéro au scan à l'arrêt |
| 0359 | 4 |  |
| 035A | 20 | table ou structure |
| 035B | 4 |  |
| 035C | 6 |  |
| 035F | 1 | tout à zéro au scan à l'arrêt |
| 0361 | 1 | tout à zéro au scan à l'arrêt |
| 0362 | 2 | tout à zéro au scan à l'arrêt |
| 0363 | 2 | tout à zéro au scan à l'arrêt |
| 0364 | 2 | tout à zéro au scan à l'arrêt |
| 0365 | 2 | tout à zéro au scan à l'arrêt |
| 0366 | 2 | tout à zéro au scan à l'arrêt |
| 0367 | 2 | tout à zéro au scan à l'arrêt |
| 0368 | 2 | tout à zéro au scan à l'arrêt |
| 0369 | 2 | tout à zéro au scan à l'arrêt |
| 036A | 2 | tout à zéro au scan à l'arrêt |
| 036B | 2 | tout à zéro au scan à l'arrêt |
| 036C | 2 | tout à zéro au scan à l'arrêt |
| 036D | 2 | tout à zéro au scan à l'arrêt |
| 036E | 2 | tout à zéro au scan à l'arrêt |
| 036F | 2 | tout à zéro au scan à l'arrêt |
| 0370 | 2 | tout à zéro au scan à l'arrêt |
| 0371 | 2 | tout à zéro au scan à l'arrêt |
| 0372 | 2 | tout à zéro au scan à l'arrêt |
| 0373 | 2 | tout à zéro au scan à l'arrêt |
| 0374 | 2 | tout à zéro au scan à l'arrêt |
| 0375 | 2 | tout à zéro au scan à l'arrêt |
| 0376 | 2 | tout à zéro au scan à l'arrêt |
| 0377 | 2 | tout à zéro au scan à l'arrêt |
| 0378 | 2 | tout à zéro au scan à l'arrêt |
| 0379 | 2 | tout à zéro au scan à l'arrêt |
| 037A | 2 | tout à zéro au scan à l'arrêt |
| 0381 | 1 | tout à zéro au scan à l'arrêt |
| 0382 | 2 | tout à zéro au scan à l'arrêt |
| 0383 | 2 | tout à zéro au scan à l'arrêt |
| 0384 | 1 |  |
| 0385 | 2 | tout à zéro au scan à l'arrêt |
| 0387 | 1 |  |
| 0388 | 1 | tout à zéro au scan à l'arrêt |
| 0389 | 1 | tout à zéro au scan à l'arrêt |
| 038B | 4 | tout à zéro au scan à l'arrêt |
| 038C | 4 | tout à zéro au scan à l'arrêt |
| 038D | 4 | tout à zéro au scan à l'arrêt |
| 038E | 2 |  |
| 038F | 2 |  |
| 0391 | 2 |  |
| 0392 | 1 | tout à zéro au scan à l'arrêt |
| 0394 | 2 |  |
| 0395 | 2 | tout à zéro au scan à l'arrêt |
| 0396 | 2 | tout à 0xFF |
| 0397 | 4 | tout à zéro au scan à l'arrêt |
| 039C | 1 | tout à zéro au scan à l'arrêt |
| 039E | 1 |  |
| 039F | 2 |  |
| 03A1 | 2 | tout à zéro au scan à l'arrêt |
| 03A2 | 2 | tout à zéro au scan à l'arrêt |
| 03A3 | 2 | tout à zéro au scan à l'arrêt |
| 03A5 | 2 | tout à zéro au scan à l'arrêt |
| 03D3 | 1 |  |
| 03D5 | 1 | tout à zéro au scan à l'arrêt |
| 03DB | 2 |  |
| 03DC | 42 | table ou structure |
| 03DD | 42 | table ou structure |
| 03DE | 84 | table ou structure |
| 03DF | 84 | table ou structure |
| 03E1 | 1 | tout à zéro au scan à l'arrêt |
| 03E5 | 1 | tout à zéro au scan à l'arrêt |
| 03E6 | 1 | tout à zéro au scan à l'arrêt |
| 03E8 | 1 | tout à zéro au scan à l'arrêt |
| 03E9 | 1 | tout à zéro au scan à l'arrêt |
| 03EA | 1 | tout à zéro au scan à l'arrêt |
| 03EB | 1 | tout à zéro au scan à l'arrêt |
| 03EC | 1 | tout à zéro au scan à l'arrêt |
| 03ED | 1 | tout à zéro au scan à l'arrêt |
| 03EE | 1 | tout à zéro au scan à l'arrêt |
| 03EF | 1 | tout à zéro au scan à l'arrêt |
| 03F0 | 1 | tout à zéro au scan à l'arrêt |
| 03F1 | 1 | tout à zéro au scan à l'arrêt |
| 03F3 | 1 | tout à zéro au scan à l'arrêt |
| 03F4 | 2 | tout à zéro au scan à l'arrêt |
| 03F6 | 1 | tout à zéro au scan à l'arrêt |
| 03F8 | 1 | tout à zéro au scan à l'arrêt |
| 03F9 | 1 | tout à zéro au scan à l'arrêt |
| 03FB | 1 | tout à zéro au scan à l'arrêt |
| 03FC | 1 | tout à zéro au scan à l'arrêt |
| 03FD | 1 | tout à zéro au scan à l'arrêt |
| 03FE | 1 | tout à zéro au scan à l'arrêt |
| 03FF | 1 | tout à zéro au scan à l'arrêt |
| 0402 | 1 | tout à zéro au scan à l'arrêt |
| 0403 | 1 | tout à zéro au scan à l'arrêt |
| 0404 | 1 | tout à zéro au scan à l'arrêt |
| 0405 | 1 | tout à zéro au scan à l'arrêt |
| 0406 | 1 | tout à zéro au scan à l'arrêt |
| 0407 | 1 | tout à zéro au scan à l'arrêt |
| 0409 | 46 | table ou structure |
| 040A | 1 | tout à zéro au scan à l'arrêt |
| 040B | 1 |  |
| 040C | 24 | table ou structure |
| 040D | 8 |  |
| 040E | 1 |  |
| 040F | 1 | tout à zéro au scan à l'arrêt |
| 0410 | 1 | tout à zéro au scan à l'arrêt |
| 0419 | 28 | table ou structure |
| 041B | 8 |  |
| 041C | 2 | tout à zéro au scan à l'arrêt |
| 0431 | 2 | tout à zéro au scan à l'arrêt |
| 0432 | 4 |  |
| 0433 | 4 |  |
| 0434 | 4 |  |
| 0435 | 4 | tout à zéro au scan à l'arrêt |
| 0436 | 4 |  |
| 0437 | 4 | tout à zéro au scan à l'arrêt |
| 0438 | 4 |  |
| 0439 | 4 | tout à zéro au scan à l'arrêt |
| 043B | 4 |  |
| 043C | 4 | tout à zéro au scan à l'arrêt |
| 043D | 4 |  |
| 043E | 4 | tout à zéro au scan à l'arrêt |
| 043F | 4 |  |
| 0441 | 2 | tout à zéro au scan à l'arrêt |
| 0445 | 1 | tout à zéro au scan à l'arrêt |
| 0447 | 1 | tout à zéro au scan à l'arrêt |
| 045F | 2 |  |
| 1087 | 2 | tout à 0xFF |
| 11CD | 1 | tout à zéro au scan à l'arrêt |
| 11F4 | 1 | tout à zéro au scan à l'arrêt |
| 1243 | 4 |  |
| 1244 | 4 |  |
| 1245 | 4 |  |
| 1246 | 4 |  |
| 3006 | 1 | tout à zéro au scan à l'arrêt |
| 3007 | 1 | tout à zéro au scan à l'arrêt |
| 3031 | 1 | tout à zéro au scan à l'arrêt |
| 303B | 1 |  |
| 303C | 1 | tout à zéro au scan à l'arrêt |
| 3041 | 1 | tout à zéro au scan à l'arrêt |
| 3042 | 2 | constant sur un relevé sur route |
| 3043 | 1 |  |
| 3044 | 1 | tout à zéro au scan à l'arrêt |
| 3045 | 1 | tout à zéro au scan à l'arrêt |
| 3046 | 1 |  |
| 3047 | 1 | tout à zéro au scan à l'arrêt |
| 304A | 1 | tout à zéro au scan à l'arrêt |
| 304D | 1 |  |
| 304F | 1 | tout à zéro au scan à l'arrêt |
| 3051 | 1 | tout à zéro au scan à l'arrêt |
| 3054 | 1 |  |
| 3057 | 1 |  |
| 3059 | 1 | tout à zéro au scan à l'arrêt |
| 305B | 1 | tout à zéro au scan à l'arrêt |
| 305C | 1 |  |
| 305D | 1 |  |
| 305E | 1 |  |
| 305F | 2 |  |
| 3066 | 2 | tout à zéro au scan à l'arrêt |
| 306F | 10 | tout à zéro au scan à l'arrêt |
| 3071 | 1 |  |
| 3073 | 1 | tout à zéro au scan à l'arrêt |
| 3074 | 1 |  |
| 3077 | 1 | tout à zéro au scan à l'arrêt |
| 3078 | 1 | tout à zéro au scan à l'arrêt |
| 3079 | 1 | tout à zéro au scan à l'arrêt |
| 307A | 1 | tout à zéro au scan à l'arrêt |
| 307B | 1 | tout à zéro au scan à l'arrêt |
| 307C | 1 | tout à zéro au scan à l'arrêt |
| 307D | 1 | tout à zéro au scan à l'arrêt |
| 307E | 1 | tout à zéro au scan à l'arrêt |
| 307F | 1 | tout à zéro au scan à l'arrêt |
| 3081 | 1 | tout à zéro au scan à l'arrêt |
| 3082 | 1 | tout à zéro au scan à l'arrêt |
| 3084 | 1 | tout à zéro au scan à l'arrêt |
| 3085 | 1 | tout à zéro au scan à l'arrêt |
| 3086 | 1 | tout à zéro au scan à l'arrêt |
| 308A | 1 | tout à zéro au scan à l'arrêt |
| 308B | 1 | était lu comme « propre à la charge alternative » ; retiré : il change aussi autour de l'extinction et au début d'une charge rapide |
| 308D | 10 | table ou structure |
| 308E | 1 | tout à zéro au scan à l'arrêt |
| 308F | 2 | tout à zéro au scan à l'arrêt |
| 3091 | 1 |  |
| 3092 | 1 |  |
| 3094 | 1 | tout à zéro au scan à l'arrêt |
| 3095 | 1 | tout à zéro au scan à l'arrêt |
| 3096 | 1 | tout à zéro au scan à l'arrêt |
| 3097 | 1 |  |
| 3098 | 1 |  |
| 3099 | 1 | tout à zéro au scan à l'arrêt |
| 309A | 2 | tout à zéro au scan à l'arrêt |
| 309D | 1 |  |
| 309E | 1 | tout à zéro au scan à l'arrêt |
| 309F | 1 |  |
| 30A5 | 2 |  |
| 30AE | 1 | tout à zéro au scan à l'arrêt |
| 30AF | 4 |  |
| 30B0 | 4 |  |
| 30B1 | 4 |  |
| 30B2 | 1 | lent, plage étroite ; pas une température avec un décalage de 40 |
| 30B5 | 1 |  |
| 30B7 | 2 | tout à zéro au scan à l'arrêt |
| 30B8 | 1 |  |
| 30B9 | 1 |  |
| 30BB | 2 | tout à zéro au scan à l'arrêt |
| 30BD | 16 | table ou structure |
| 30BE | 1 |  |
| 30C4 | 10 | table ou structure |
| 30CB | 1 |  |
| 30CC | 1 |  |
| 30CF | 2 |  |
| 30D0 | 2 |  |
| 30D1 | 1 | tout à zéro au scan à l'arrêt |
| 30D3 | 2 | évolue lentement d'un jour à l'autre : pas un nombre de cellules |
| 30D4 | 2 | tout à zéro au scan à l'arrêt |
| 30D5 | 1 | tout à zéro au scan à l'arrêt |
| 30D6 | 1 | tout à zéro au scan à l'arrêt |
| 30DA | 2 | tout à zéro au scan à l'arrêt |
| 30E1 | 1 |  |
| 30E3 | 1 | tout à zéro au scan à l'arrêt |
| 30E4 | 1 | tout à zéro au scan à l'arrêt |
| 30E5 | 1 | tout à zéro au scan à l'arrêt |
| 30EE | 1 | était lu comme « pas prête à rouler » (une valeur prête, une autre sinon) ; retiré : sur deux relevés sur route il prend aussi la valeur « pas prête » pendant des minutes en roulant |
| 30EF | 1 |  |
| 30F0 | 1 | tout à zéro au scan à l'arrêt |
| 30F1 | 1 |  |
| 30F2 | 20 | tout à zéro au scan à l'arrêt |
| 30F3 | 80 | tout à zéro au scan à l'arrêt |
| 30F4 | 20 | tout à zéro au scan à l'arrêt |
| 30F5 | 20 | tout à zéro au scan à l'arrêt |
| 30F6 | 20 | table ou structure |
| 30F7 | 20 | tout à zéro au scan à l'arrêt |
| 30FB | 40 | tout à zéro au scan à l'arrêt |
| 30FC | 20 | tout à zéro au scan à l'arrêt |
| 30FD | 20 | tout à zéro au scan à l'arrêt |
| 30FE | 20 | tout à zéro au scan à l'arrêt |
| 30FF | 20 | table ou structure |
| 3101 | 20 | table ou structure |
| 3102 | 20 | tout à zéro au scan à l'arrêt |
| 3103 | 20 | table ou structure |
| 3104 | 20 | table ou structure |
| 3105 | 20 | tout à zéro au scan à l'arrêt |
| 3106 | 20 | table ou structure |
| 3107 | 20 | table ou structure |
| 3108 | 40 | table ou structure |
| 3109 | 20 | table ou structure |
| 310A | 40 | table ou structure |
| 310B | 40 | tout à zéro au scan à l'arrêt |
| 310C | 40 | tout à zéro au scan à l'arrêt |
| 310D | 40 | tout à zéro au scan à l'arrêt |
| 310E | 40 | table ou structure |
| 310F | 40 | table ou structure |
| 3110 | 40 | tout à zéro au scan à l'arrêt |
| 3111 | 40 | table ou structure |
| 3112 | 40 | table ou structure |
| 3113 | 40 | table ou structure |
| 3114 | 40 | table ou structure |
| 3115 | 20 | table ou structure |
| 3116 | 40 | table ou structure |
| 3117 | 40 | table ou structure |
| 3118 | 40 | table ou structure |
| 3119 | 40 | table ou structure |
| 311A | 40 | table ou structure |
| 311B | 40 | table ou structure |
| 311C | 40 | table ou structure |
| 311D | 20 | table ou structure |
| 311E | 40 | tout à zéro au scan à l'arrêt |
| 311F | 40 | tout à zéro au scan à l'arrêt |
| 3121 | 80 | table ou structure |
| 3122 | 40 | tout à zéro au scan à l'arrêt |
| 3123 | 40 | tout à zéro au scan à l'arrêt |
| 3124 | 40 | tout à zéro au scan à l'arrêt |
| 3125 | 160 | table ou structure |
| 3126 | 20 | table ou structure |
| 3127 | 40 | tout à zéro au scan à l'arrêt |
| 3128 | 40 | tout à zéro au scan à l'arrêt |
| 3129 | 40 | tout à zéro au scan à l'arrêt |
| 312A | 80 | tout à zéro au scan à l'arrêt |
| 312B | 160 | table ou structure |
| 312C | 160 | table ou structure |
| 312D | 80 | table ou structure |
| 312E | 80 | tout à zéro au scan à l'arrêt |
| 312F | 80 | table ou structure |
| 3130 | 80 | tout à zéro au scan à l'arrêt |
| 3131 | 80 | tout à zéro au scan à l'arrêt |
| 3132 | 80 | table ou structure |
| 3133 | 40 | tout à zéro au scan à l'arrêt |
| 3134 | 80 | tout à zéro au scan à l'arrêt |
| 3135 | 80 | tout à zéro au scan à l'arrêt |
| 3136 | 80 | tout à zéro au scan à l'arrêt |
| 3137 | 80 | tout à zéro au scan à l'arrêt |
| 3138 | 80 | tout à zéro au scan à l'arrêt |
| 3139 | 80 | tout à zéro au scan à l'arrêt |
| 313A | 80 | tout à zéro au scan à l'arrêt |
| 313B | 80 | tout à zéro au scan à l'arrêt |
| 313C | 40 | tout à zéro au scan à l'arrêt |
| 313D | 80 | tout à zéro au scan à l'arrêt |
| 313E | 80 | tout à zéro au scan à l'arrêt |
| 313F | 160 | table ou structure |
| 3141 | 1 | tout à zéro au scan à l'arrêt |
| 3142 | 2 | tout à zéro au scan à l'arrêt |
| 3144 | 1 | tout à zéro au scan à l'arrêt |
| 3146 | 3 | réponse tronquée, à relire |
| 3147 | 80 | table ou structure |
| 3148 | 80 | table ou structure |
| 314A | 1 |  |
| 314B | 2 | tout à zéro au scan à l'arrêt |
| 314D | 80 | table ou structure |
| 314E | 1 |  |
| 314F | 1 | tout à zéro au scan à l'arrêt |
| 3150 | 4 |  |
| 3151 | 2 |  |
| 3152 | 1 |  |
| 3153 | 1 |  |
| 3154 | 2 | tout à zéro au scan à l'arrêt |
| 3155 | 4 |  |
| 3156 | 2 |  |
| 3157 | 1 |  |
| 3158 | 1 |  |
| 3159 | 1 |  |
| 315A | 1 | tout à zéro au scan à l'arrêt |
| 315B | 1 | tout à zéro au scan à l'arrêt |
| 315C | 1 | tout à zéro au scan à l'arrêt |
| 315D | 1 |  |
| 315E | 1 | tout à zéro au scan à l'arrêt |
| 315F | 1 | tout à zéro au scan à l'arrêt |
| 3161 | 1 | tout à zéro au scan à l'arrêt |
| 3162 | 1 | tout à zéro au scan à l'arrêt |
| 3163 | 1 | tout à zéro au scan à l'arrêt |
| 3164 | 1 | tout à zéro au scan à l'arrêt |
| 3165 | 1 | tout à zéro au scan à l'arrêt |
| 3166 | 1 | tout à zéro au scan à l'arrêt |
| 3167 | 1 | tout à zéro au scan à l'arrêt |
| 3168 | 1 | tout à zéro au scan à l'arrêt |
| 3169 | 1 | tout à zéro au scan à l'arrêt |
| 316A | 1 | tout à zéro au scan à l'arrêt |
| 316B | 1 |  |
| 316C | 1 |  |
| 316D | 1 | tout à zéro au scan à l'arrêt |
| 316F | 1 |  |
| 3170 | 1 |  |
| 3171 | 4 | tout à zéro au scan à l'arrêt |
| 3172 | 4 | tout à zéro au scan à l'arrêt |
| 3173 | 4 |  |
| 3174 | 4 |  |
| 3177 | 1 | tout à zéro au scan à l'arrêt |
| 3178 | 1 | tout à zéro au scan à l'arrêt |
| 3179 | 80 | tout à zéro au scan à l'arrêt |
| 317A | 10 | tout à zéro au scan à l'arrêt |
| 317B | 10 | tout à zéro au scan à l'arrêt |
| 317C | 10 | tout à zéro au scan à l'arrêt |
| 317D | 10 | tout à zéro au scan à l'arrêt |
| 317E | 10 | table ou structure |
| 317F | 10 | table ou structure |
| 3181 | 10 | table ou structure |
| 3182 | 20 | tout à zéro au scan à l'arrêt |
| 3183 | 5 | tout à zéro au scan à l'arrêt |
| 3184 | 5 | tout à zéro au scan à l'arrêt |
| 3186 | 1 |  |
| 3190 | 2 | tout à zéro au scan à l'arrêt |
| 3191 | 2 | tout à zéro au scan à l'arrêt |
| 3192 | 2 | tout à zéro au scan à l'arrêt |
| 3193 | 4 | tout à zéro au scan à l'arrêt |
| 3194 | 4 | tout à zéro au scan à l'arrêt |
| 3195 | 2 | tout à zéro au scan à l'arrêt |
| 3196 | 4 | tout à zéro au scan à l'arrêt |
| 3197 | 1 | tout à zéro au scan à l'arrêt |
| 3198 | 1 |  |
| 3199 | 1 | tout à zéro au scan à l'arrêt |
| 319A | 1 | tout à zéro au scan à l'arrêt |
| 319B | 1 | tout à zéro au scan à l'arrêt |
| 319C | 1 | tout à zéro au scan à l'arrêt |
| 319D | 1 | tout à zéro au scan à l'arrêt |
| 319E | 1 | tout à zéro au scan à l'arrêt |
| 319F | 1 | tout à zéro au scan à l'arrêt |
| 31A1 | 1 | tout à zéro au scan à l'arrêt |
| 31A2 | 4 |  |
| 31A3 | 4 |  |
| 31A4 | 4 |  |
| 31A5 | 4 | tout à zéro au scan à l'arrêt |
| 31A8 | 20 | table ou structure |
| 31A9 | 20 | table ou structure |
| 31AA | 5 | tout à zéro au scan à l'arrêt |
| 31AB | 10 | tout à zéro au scan à l'arrêt |
| 31B3 | 2 | tout à zéro au scan à l'arrêt |
| 31C2 | 1 | tout à zéro au scan à l'arrêt |
| 31C4 | 1 | tout à zéro au scan à l'arrêt |
| 31CB | 1 |  |
| 31CE | 2 |  |
| 31D0 | 1 | tout à zéro au scan à l'arrêt |
| 31D3 | 4 |  |
| 31D4 | 4 |  |
| 31D5 | 4 |  |
| 31D7 | 2 | tout à zéro au scan à l'arrêt |
| 31D8 | 2 |  |
| 31D9 | 4 |  |
| 31E9 | 4 |  |
| 31EA | 4 |  |
| 31EB | 4 | tout à zéro au scan à l'arrêt |
| 31EC | 1 | tout à zéro au scan à l'arrêt |
| 31ED | 2 | tout à zéro au scan à l'arrêt |
| 31F9 | 2 | tout à zéro au scan à l'arrêt |
| 3236 | 1 |  |
| 3481 | 2 |  |
| 5002 | 10 | table ou structure |
| 5005 | 20 | table ou structure |
| 5006 | 20 | table ou structure |
| 5007 | 20 | table ou structure |
| 5008 | 10 | table ou structure |
| 5009 | 20 | table ou structure |
| 500A | 20 | table ou structure |
| 500B | 1 | tout à zéro au scan à l'arrêt |
| 500C | 1 | tout à zéro au scan à l'arrêt |
| 500D | 1 | tout à zéro au scan à l'arrêt |
| 500E | 1 | tout à zéro au scan à l'arrêt |
| 500F | 1 | tout à zéro au scan à l'arrêt |
| 5010 | 1 | tout à zéro au scan à l'arrêt |
| 5011 | 1 | tout à zéro au scan à l'arrêt |
| 5013 | 1 | tout à zéro au scan à l'arrêt |
| 5014 | 1 | tout à zéro au scan à l'arrêt |
| 5015 | 1 | tout à zéro au scan à l'arrêt |
| 5016 | 1 | tout à zéro au scan à l'arrêt |
| 5017 | 1 | tout à zéro au scan à l'arrêt |
| 5018 | 1 | tout à zéro au scan à l'arrêt |
| 5019 | 1 | tout à zéro au scan à l'arrêt |
| 501A | 1 | tout à zéro au scan à l'arrêt |
| 501B | 1 |  |
| 501D | 1 | tout à zéro au scan à l'arrêt |
| 5021 | 2 |  |
| 5022 | 2 |  |
| 5024 | 2 | tout à zéro au scan à l'arrêt |
| 502A | 2 | tout à zéro au scan à l'arrêt |
| 502B | 2 | tout à zéro au scan à l'arrêt |
| 5038 | 1 |  |
| 506F | 1 |  |
| 7028 | 1 |  |
| 7029 | 1 | tout à zéro au scan à l'arrêt |
| A147 | 3 | réponse tronquée, à relire |
| A148 | 3 | réponse tronquée, à relire |
| A149 | 3 | réponse tronquée, à relire |
| A14A | 3 | réponse tronquée, à relire |
| A152 | 3 | réponse tronquée, à relire |
| A159 | 3 | réponse tronquée, à relire |
| A163 | 3 | réponse tronquée, à relire |
| A165 | 3 | réponse tronquée, à relire |
| A167 | 3 | réponse tronquée, à relire |
| A168 | 3 | réponse tronquée, à relire |
| A16A | 3 | réponse tronquée, à relire |
| A16B | 3 | réponse tronquée, à relire |
| E107 | 4 |  |
| E108 | 2 |  |
| E109 | 2 |  |
| E10A | 2 |  |
| E10E | 2 | tout à zéro au scan à l'arrêt |
| E110 | 1 | tout à zéro au scan à l'arrêt |
| E111 | 2 |  |
| E112 | 1 |  |
| E113 | 1 |  |
| E114 | 1 |  |
| E115 | 1 |  |
| E116 | 1 |  |
| E117 | 1 |  |
| E118 | 1 |  |
| E119 | 1 |  |
| E11A | 1 |  |
| E11B | 2 | varie entre deux lectures |
| E11D | 2 | tout à zéro au scan à l'arrêt |
| E11E | 2 |  |
| E11F | 2 |  |
| E125 | 2 |  |
| E126 | 2 |  |
| E127 | 2 |  |
| E12B | 2 |  |
| E12C | 2 |  |
| E12D | 2 |  |
| E131 | 2 |  |
| E132 | 2 |  |
| E133 | 2 |  |
| E137 | 3 | réponse tronquée, à relire |
| E139 | 2 | tout à zéro au scan à l'arrêt |
| E13A | 1 |  |
| E13B | 4 | varie entre deux lectures |
| E13C | 4 |  |
| E13D | 2 |  |
| E13E | 2 |  |
| E13F | 2 | varie entre deux lectures |
| E140 | 2 | varie entre deux lectures |
| E142 | 2 | varie entre deux lectures |
| E143 | 2 |  |
| E144 | 2 | varie entre deux lectures |
| E145 | 2 | varie entre deux lectures |
| E146 | 2 |  |
| E147 | 2 |  |
| E148 | 2 | tout à zéro au scan à l'arrêt |
| E14A | 1 | tout à zéro au scan à l'arrêt |
| E14B | 2 | tout à zéro au scan à l'arrêt |
| E14C | 2 | tout à zéro au scan à l'arrêt |
| E14D | 1 | 1 à l'arrêt et 0 en roulage sur un relevé, mais 85 % d'accord seulement avec la vitesse nulle : lecture « véhicule immobile » écartée |
| E14E | 2 | tout à zéro au scan à l'arrêt |
| E14F | 2 | tout à zéro au scan à l'arrêt |
| E150 | 1 | 1 à l'arrêt et 0 en roulage sur un relevé, mais 85 % d'accord seulement avec la vitesse nulle : lecture « véhicule immobile » écartée |
| E151 | 2 | tout à zéro au scan à l'arrêt |
| E152 | 2 | tout à zéro au scan à l'arrêt |
| E153 | 2 | tout à zéro au scan à l'arrêt |
| E154 | 2 | tout à zéro au scan à l'arrêt |
| E155 | 2 | tout à zéro au scan à l'arrêt |
| E156 | 2 | tout à zéro au scan à l'arrêt |
| E158 | 2 | tout à zéro au scan à l'arrêt |
| E159 | 2 | tout à zéro au scan à l'arrêt |
| E15A | 4 | tout à zéro au scan à l'arrêt |
| E15B | 2 | tout à zéro au scan à l'arrêt |
| E15C | 2 | tout à zéro au scan à l'arrêt |
| E15D | 2 | tout à zéro au scan à l'arrêt |
| E15E | 1 |  |
| E15F | 1 |  |
| E160 | 1 |  |
| E161 | 1 |  |
| E162 | 1 | tout à zéro au scan à l'arrêt |
| E163 | 1 | tout à zéro au scan à l'arrêt |
| E164 | 1 | tout à zéro au scan à l'arrêt |
| E166 | 1 | tout à zéro au scan à l'arrêt |
| E168 | 1 | tout à zéro au scan à l'arrêt |
| E169 | 1 | tout à zéro au scan à l'arrêt |
| E16B | 1 |  |
| E16C | 1 | tout à zéro au scan à l'arrêt |
| E16D | 2 | tout à zéro au scan à l'arrêt |
| E16E | 2 |  |
| E16F | 1 | tout à zéro au scan à l'arrêt |
| E170 | 1 | tout à zéro au scan à l'arrêt |
| E171 | 2 | tout à zéro au scan à l'arrêt |
| E172 | 2 | tout à zéro au scan à l'arrêt |
| E173 | 2 | tout à zéro au scan à l'arrêt |
| E174 | 2 | tout à zéro au scan à l'arrêt |
| E176 | 2 |  |
| E178 | 1 | tout à zéro au scan à l'arrêt |
| E179 | 2 | baisse en charge alternative alors que la tension du réseau 12 V monte : pas cette tension |
| E17A | 2 | varie entre deux lectures |
| E17B | 2 | varie entre deux lectures |
| E17C | 2 | baisse en charge alternative alors que la tension du réseau 12 V monte : pas cette tension |
| E17D | 2 | varie entre deux lectures |
| E17E | 2 | baisse en charge alternative alors que la tension du réseau 12 V monte : pas cette tension |
| E180 | 2 | tout à zéro au scan à l'arrêt |
| E181 | 1 |  |
| E182 | 1 | tout à zéro au scan à l'arrêt |
| E183 | 2 | tout à zéro au scan à l'arrêt |
| E184 | 1 | tout à zéro au scan à l'arrêt |
| E185 | 2 | varie entre deux lectures |
| E186 | 2 | tout à zéro au scan à l'arrêt |
| E18C | 36 | tout à zéro au scan à l'arrêt |
| E18D | 3 | réponse tronquée, à relire |
| E18E | 192 | tout à zéro au scan à l'arrêt |
| E18F | 104 | tout à zéro au scan à l'arrêt |
| E190 | 36 | tout à zéro au scan à l'arrêt |
| E191 | 3 | réponse tronquée, à relire |
| E192 | 192 | tout à zéro au scan à l'arrêt |
| E193 | 104 | tout à zéro au scan à l'arrêt |
| F054 | 6 | tout à zéro au scan à l'arrêt |
| F062 | 1 | tout à 0xFF |
| F075 | 20 | chaîne ASCII |
| F080 | 75 | table ou structure |
| F0AA | 6 |  |
| F0AB | 6 |  |
| FD00 | 3 | réponse tronquée, à relire |
| FD01 | 256 | bloc opaque (signature ou certificat ?) |
| FD02 | 3 | réponse tronquée, à relire |
| FD03 | 3 | réponse tronquée, à relire |
| FD04 | 3 | réponse tronquée, à relire |
