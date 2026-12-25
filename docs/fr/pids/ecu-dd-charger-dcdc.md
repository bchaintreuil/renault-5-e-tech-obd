# ECU 0xDD : Chargeur embarqué et DC/DC

Requête `18DADDF1`, réponse `18DAF1DD`, service UDS `22`. Nom réseau (`F011`) : `RZJEVDCDC2`.

133 DIDs répondent : 39 identifiés, 52 probables, 42 inconnus. Preuve des deux premiers : 36 mesurés, 32 connus par une source ou une norme seule, 23 hypothèses.

Généré depuis [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) par `tools/build_sheets.py`. Ne pas modifier à la main. Aucune valeur relevée sur la voiture n'est publiée : la colonne *Exemple* contient des valeurs brutes inventées, qui illustrent seulement la formule.

Version anglaise : [ecu-dd-charger-dcdc.md](../../en/pids/ecu-dd-charger-dcdc.md)

## Identifiés (39)

| DID | Octets | Indice | Preuve | Signification | Décodage | Exemple | Remarques |
|---|---|---|---|---|---|---|---|
| 3002 | 2 | 5/5 | mesuré | Tension du réseau haute tension, en aval des contacteurs (V) | raw/10 [V] | 0x0E10 -> 360 V | à 2 V près de la tension du pack lue par le BMS (DADB 229005) dans trois relevés, contacteurs fermés ; tombe près de zéro quand ils s'ouvrent, contrairement à 223032 et 225036 : ce n'est alors plus la tension du pack |
| 3004 | 2 | 5/5 | mesuré | Tension de sortie du convertisseur 14 V (V) | raw/1000 [V] | 0x34BC -> 13.5 V | à 0,4 V près de la tension 12 V du superviseur (DADA 22F442) dans quatre relevés : même réseau, autre point de mesure ; régulée, plus haute en charge |
| 3005 | 2 | 5/5 | mesuré | Courant de sortie du convertisseur 14 V (A) | raw/20 [A] | 0x00C8 -> 10 A | fois 223004, donne la puissance 223013 ; égal au courant 14 V du superviseur (DADA 22013C) dans trois relevés ; l'ancienne échelle raw/10 est retirée |
| 3010 | 2 | 5/5 | mesuré | Tension du réseau 12 V, deuxième mesure (V) | raw/1000 [V] | 0x34BC -> 13.5 V | suit 223004 environ 0,1 V en dessous, presque quel que soit le courant ; un autre point du réseau ou une autre voie de mesure |
| 3013 | 2 | 5/5 | mesuré | Puissance qui traverse le convertisseur 14 V (W) | raw [W] |  | égale à sa tension de sortie fois son courant de sortie (223004, 223005) dans trois relevés et, à l'arrêt hors charge et compresseur de climatisation arrêté, à ce que la batterie fournit d'après le BMS |
| 3022 | 2 | 5/5 | mesuré | Température d'un étage de l'électronique de puissance (°C) | raw/10-52 [°C] |  | suivie par le superviseur (DADA 220259) à 1 °C près environ ; le décalage de cet octet a été contrôlé contre la batterie et les sondes de prise, le tout à froid ; décalage connu à 1 °C près ; l'étage mesuré n'est pas établi ; l'ancien décalage de 40 donnait 12 °C de trop |
| 3023 | 2 | 5/5 | mesuré | Tension du réseau 12 V, troisième mesure (V) | raw/1000 [V] | 0x34BC -> 13.5 V | suit 223004 environ 0,3 V en dessous, presque quel que soit le courant ; un autre point du réseau, ou une voie au gain un peu plus faible |
| 3032 | 2 | 5/5 | mesuré | Tension haute tension, côté batterie des contacteurs (V) | raw/10 [V] | 0x0E10 -> 360 V | à 2 V près de la tension du pack lue par le BMS (DADB 229005) dans deux relevés ; la garde quand les contacteurs s'ouvrent, contrairement à 223002 et 225008 |
| 3036 | 2 | 5/5 | mesuré | Température d'un étage de l'électronique de puissance, seconde mesure (°C) | raw/10-52 [°C] |  | environ 1 °C au-dessus de 223022, même décalage : le même étage ou son voisin ; suivie par le superviseur (DADA 220259) à 1 °C près environ : on ne sait pas laquelle des deux il recopie |
| 5000 | 2 | 5/5 | mesuré | Tension secteur AC (V) | raw/10 [V] | 0x0E10 -> 360 V | nulle sans secteur ; égale à la tension du secteur lue par le superviseur (DADA 22304E) dans deux relevés |
| 5002 | 2 | 5/5 | mesuré | Tension secteur AC, 2e mesure (V) | raw/10 [V] | 0x0E10 -> 360 V | nulle sans secteur, prise branchée ou non ; à 1,5 V près de 225000 dans deux relevés |
| 5005 | 2 | 5/5 | mesuré | Courant tiré du secteur, première mesure (A) | (raw-32768)/50 [A] |  | fois la tension du secteur 225000, donne la puissance 225011, dans deux relevés ; sa partie entière est le courant du secteur du superviseur (DADA 223052) ; nul hors charge alternative |
| 5008 | 2 | 5/5 | mesuré | Tension du réseau haute tension, en aval des contacteurs, seconde lecture (V) | raw/10 [V] | 0x0E10 -> 360 V | à 2 V près de la tension du pack lue par le BMS (DADB 229005) dans trois relevés, contacteurs fermés ; tombe près de zéro quand ils s'ouvrent, comme 223002 |
| 5009 | 2 | 5/5 | mesuré | Courant de sortie haute tension du chargeur (A) | raw/100 [A] |  | en charge alternative, égal au courant qui entre dans la batterie plus celui que prend le convertisseur 14 V ; hors charge alternative il n'est pas nul quand le compresseur de climatisation tourne, lit trop haut à faible puissance et sature vers 2 A : ne pas s'en servir pour mesurer le compresseur |
| 5011 | 2 | 5/5 | mesuré | Puissance tirée du secteur par le chargeur embarqué (W) | raw-30000 [W] |  | égale à la tension fois le courant du secteur (225000, 225005) dans deux relevés, et à la puissance du superviseur (DADA 22502C) ; plus que ce qui entre dans la batterie : l'écart est fait des pertes du chargeur et de ce que prend le réseau 14 V ; nulle hors charge alternative, charge rapide comprise |
| 5036 | 2 | 5/5 | mesuré | Tension haute tension, côté batterie des contacteurs, seconde lecture (V) | raw/10 [V] | 0x0E10 -> 360 V | à 2 V près de la tension du pack lue par le BMS (DADB 229005) dans deux relevés ; la garde quand les contacteurs s'ouvrent, contrairement à 223002 et 225008 |
| DF01 | 32 | 5/5 | source | Bitmap des DIDs lisibles du bloc 0x01xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DF03 | 32 | 5/5 | source | Bitmap des DIDs lisibles du bloc 0x03xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DF30 | 32 | 5/5 | source | Bitmap des DIDs lisibles du bloc 0x30xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DF50 | 32 | 5/5 | source | Bitmap des DIDs lisibles du bloc 0x50xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DFDF | 32 | 5/5 | source | Bitmap des DIDs lisibles du bloc 0xDFxx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DFEC | 32 | 5/5 | source | Bitmap des DIDs lisibles du bloc 0xECxx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DFEE | 32 | 5/5 | source | Bitmap des DIDs lisibles du bloc 0xEExx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DFF0 | 32 | 5/5 | source | Bitmap des DIDs lisibles du bloc 0xF0xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DFF1 | 32 | 5/5 | source | Bitmap des DIDs lisibles du bloc 0xF1xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DFFD | 32 | 5/5 | source | Bitmap des DIDs lisibles du bloc 0xFDxx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| F182 | 10 | 5/5 | source | applicationDataIdentification |  |  | DID normalisé ISO 14229 |
| F187 | 10 | 5/5 | source | vehicleManufacturerSparePartNumber (référence pièce) | 296054290R |  | DID normalisé ISO 14229 |
| F188 | 10 | 5/5 | source | vehicleManufacturerECUSoftwareNumber | 296E27502R |  | DID normalisé ISO 14229 |
| F18A | 10 | 5/5 | source | systemSupplierIdentifier (fournisseur) | EVTECH |  | DID normalisé ISO 14229 |
| F18C | 20 | 5/5 | source | ECUSerialNumber |  |  | DID normalisé ISO 14229 ; numéro de série : ne pas le publier |
| F18E | 10 | 5/5 | source | vehicleManufacturerKitAssemblyPartNumber |  |  | DID normalisé ISO 14229 |
| F190 | 17 | 5/5 | source | VIN |  |  | DID normalisé ISO 14229 ; identifie la voiture : ne jamais publier son contenu |
| F191 | 10 | 5/5 | source | vehicleManufacturerECUHardwareNumber | 296052212R |  | DID normalisé ISO 14229 |
| F194 | 10 | 5/5 | source | systemSupplierECUSoftwareNumber | D200 |  | DID normalisé ISO 14229 |
| F195 | 32 | 5/5 | source | systemSupplierECUSoftwareVersionNumber | 3077 |  | DID normalisé ISO 14229 |
| F196 | 10 | 5/5 | source | exhaustRegulationOrTypeApprovalNumber | HMLGTXXXXX |  | DID normalisé ISO 14229 |
| F197 | 32 | 5/5 | source | systemNameOrEngineType | 296054290R |  | DID normalisé ISO 14229 |
| 5024 | 2 | 4/5 | mesuré | Fréquence secteur (Hz) | raw/10 [Hz] ; 0 sans secteur | 0x01F4 -> 50 Hz | proche de 50 Hz dès que le secteur est présent, dans trois relevés ; aucune autre lecture de la fréquence dans la voiture |

## Probables (52)

| DID | Octets | Indice | Preuve | Signification | Décodage | Exemple | Remarques |
|---|---|---|---|---|---|---|---|
| 3020 | 1 | 4/5 | mesuré | Charge active, état interne | 132 pendant une charge active, alternative ou rapide ; 52 sinon ; 0, 92 ou 100 dans les transitions |  | d'accord avec l'état de charge active du superviseur (DADA 223050) dans deux relevés ; ce n'est pas une température |
| 3021 | 1 | 4/5 | mesuré | Charge active, second état interne | 133 pendant une charge active, alternative ou rapide ; 116 sinon ; 100 dans les transitions |  | d'accord avec l'état de charge active du superviseur (DADA 223050) dans deux relevés ; suit 223020 |
| 5001 | 2 | 4/5 | mesuré | Secteur présent, état du chargeur | 130 ou 131 secteur présent (charge alternative) ; 133 ou 134 sans secteur ; 132 lu une fois à l'arrêt d'une charge, et dans le balayage complet, secteur présent mais presque aucun courant |  | d'accord avec 225015 dans cinq relevés, y compris l'arrêt, le débranchement, le rebranchement et le redémarrage annoncés ; ce qui sépare 130 de 131 et 133 de 134 n'est pas établi ; pour savoir si le secteur est présent, lire 225015 |
| 5006 | 2 | 4/5 | mesuré | Courant tiré du secteur, seconde mesure (A) | (raw-32768)/50 [A] |  | à 0,35 A près du courant déduit de la puissance et de la tension, dans deux relevés ; le superviseur recopie la première mesure (225005), pas celle-ci ; nul hors charge alternative |
| 500A | 2 | 4/5 | mesuré | Tension du bus continu intermédiaire du chargeur ? (V) | raw/20 [V] |  | environ 30 V au-dessus de la tension de la batterie pendant une charge alternative, dans deux relevés ; retombe en plusieurs minutes une fois le secteur coupé, proche de zéro au repos ; le rôle est une supposition |
| 500B | 1 | 4/5 | mesuré | Secteur présent, autre codage | 5 secteur présent (charge alternative), 3 sinon |  | d'accord avec la tension du secteur 225000 dans trois relevés, charge rapide comprise ; ce n'est pas une charge en cours |
| 5010 | 2 | 4/5 | mesuré | Puissance tirée du secteur, seconde lecture (W) | raw/2 [W] |  | égale à 225011 dans deux relevés ; nulle hors charge alternative |
| 5015 | 1 | 4/5 | mesuré | Secteur présent | 1 secteur présent (charge alternative), 0 sinon, charge rapide comprise |  | d'accord avec la tension du secteur 225000 dans cinq relevés ; pour une charge en cours, voir 223020 |
| 5020 | 1 | 4/5 | mesuré | Secteur présent, seconde lecture | 1 secteur présent (charge alternative), 0 sinon, charge rapide comprise |  | d'accord avec la tension du secteur 225000 dans cinq relevés ; pour une charge en cours, voir 223020 |
| 5030 | 1 | 4/5 | mesuré | Secteur présent, autre codage | 1 secteur présent (charge alternative), 4 sinon |  | d'accord avec la tension du secteur 225000 dans trois relevés, charge rapide comprise ; ce n'est pas une charge en cours |
| 5032 | 2 | 4/5 | mesuré | Courant maximal annoncé par le signal pilote (A) | raw/10 [A] ; 0 sans prise alternative | 0x0064 -> 10 A | redonné par le rapport cyclique du pilote lu sur le superviseur (DADA 22E187 x 0,6 A) ; égal au calibre de la borne pendant la charge, un peu au-dessus prise branchée en attente, pour une raison non établie ; un seul calibre de borne vu |
| F010 | 16 | 4/5 | source | Fingerprint (empreinte de programmation) |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) ; peut contenir une partie d'un numéro de série : ne pas publier son contenu |
| F011 | 10 | 4/5 | source | IndexSrvData (nom de la base diag du calculateur) | RZJEVDCDC2 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F012 | 10 | 4/5 | source | Numéro de logiciel constructeur (Ref C) | 296E27502R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A0 | 1 | 4/5 | source | diagnosticVersion (version de diagnostic) | 11 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A1 | 10 | 4/5 | source | Référence pièce (variante Nissan) | 296054290R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A2 | 10 | 4/5 | source | Référence du fichier de configuration | 296054290R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| 3000 | 2 | 3/5 | mesuré | Vitesse du véhicule (km/h) | raw/100 [km/h] |  | égale à la vitesse du superviseur (DADA 2230CE) dans le seul relevé de route qui la lit ; nulle à l'arrêt |
| 3003 | 2 | 3/5 | mesuré | Courant haute tension qui sert à calculer 223012 (rôle non établi) | raw/100 [A] ? |  | 223012 est cette valeur fois la tension de la batterie, dans trois relevés ; plus grand que ce que le convertisseur 14 V tire à l'arrêt : ce n'est pas son courant d'entrée |
| 3006 | 2 | 3/5 | mesuré | Tension d'un étage interne ? (V) | raw/10 [V] |  | environ 1 V sous la tension de la batterie quand celle-ci dépasse 366 V environ, fixe à 365 V en dessous, dans trois relevés ; tombe près de zéro en une dizaine de secondes quand les contacteurs s'ouvrent et revient quand ils se ferment, vu une fois ; le rôle est une supposition ; ni une puissance ni une valeur nominale |
| 3012 | 2 | 3/5 | mesuré | Puissance, limite ou réserve ? (W) | raw [W] |  | égale à 223003 fois la tension de la batterie dans trois relevés ; le plus souvent quelques centaines de watts au-dessus de la puissance du convertisseur 223013, parfois moins ; à l'arrêt, au-dessus de ce que la batterie fournit quand le compresseur de climatisation est arrêté, en dessous quand il tourne : ce n'est pas une consommation |
| 3015 | 2 | 3/5 | mesuré | Grandeur à deux niveaux qui suit une charge active (nature non établie) | 249 ou 250 pendant une charge active, alternative ou rapide ; 270 sinon |  | d'accord avec l'état de charge active du superviseur (DADA 223050) dans deux relevés |
| 3035 | 2 | 3/5 | mesuré | Signal brut du capteur de courant du convertisseur 14 V ? (mV) | raw = 2500 + 9,5 x courant [A] |  | suit le courant de sortie 223005 dans trois relevés ; la nature du signal est une supposition |
| 501F | 1 | 3/5 | mesuré | Grandeur thermique lente du chargeur (unité non établie) | raw |  | monte de quelques unités pendant une charge, alternative ou rapide ; republiée par le superviseur (DADA 2230B2) ; ni raw ni raw-40 ne donnent une température possible en °C |
| 5029 | 2 | 3/5 | mesuré | Limite ou consigne de courant du secteur ? (A) | (raw-2046)/10 [A] |  | fixe au calibre de la borne pendant deux charges alternatives, nulle sans secteur, sans le bruit des mesures 225005 et 225006 ; un seul calibre de borne vu ; une grandeur, pas un état comme publié d'abord ; dans le balayage complet, prise branchée et chargeur peu sollicité, elle valait le faible courant réellement tiré alors que le pilote (225032) annonçait toujours le calibre : plutôt une consigne que la limite de la borne (hypothèse) ; les relevés ne montrent pas si elle monte avant le courant |
| F013 | 10 | 3/5 | source | Secondary Operational Reference |  |  | même DID nommé dans CanZE (ABS-VDC) |
| F111 | 10 | 3/5 | source | VehicleManufacturerECUHardwareNumber_DAI |  |  | même DID nommé dans CanZE (ABS-VDC) |
| F121 | 20 | 3/5 | source | VehicleManufacturerECUSoftwareNumber_DAI |  |  | même DID nommé dans CanZE (ABS-VDC) |
| 3001 | 2 | 2/5 | hypothèse | Température d'un organe du chargeur ? (°C) | raw/10-52 [°C] ? |  | monte lentement pendant une charge alternative ; échelle et décalage repris de 223022, rien pour comparer |
| 5017 | 2 | 2/5 | hypothèse | Fréquence nominale du secteur (Hz) | raw/10 [Hz] | 0x01F4 -> 50 Hz | constant en suivi direct, même débranché : une valeur nominale ou de réglage, pas une mesure ; pour la fréquence mesurée, voir 225024 |
| 5021 | 2 | 2/5 | hypothèse | Température d'un organe du chargeur ? (°C) | raw/10-52 [°C] ? |  | monte lentement pendant une charge alternative ; échelle et décalage repris de 223022, plausibles voiture froide ; l'ancien décalage de 40 donnait 12 °C de trop |
| 5022 | 2 | 2/5 | hypothèse | Température d'un organe du chargeur ? (°C) | raw/10-52 [°C] ? |  | monte lentement pendant une charge alternative ; échelle et décalage repris de 223022, plausibles voiture froide ; l'ancien décalage de 40 donnait 12 °C de trop |
| 5025 | 1 | 2/5 | hypothèse | Tension nominale du secteur (V) ? | raw [V] |  | constant en suivi direct, y compris débranché : valeur nominale, pas une mesure |
| EC01 | 32 | 2/5 | hypothèse | Bitmap de DIDs du bloc 0x01xx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| EC03 | 32 | 2/5 | source | Bitmap de DIDs du bloc 0x03xx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx ; annonce exactement les DIDs du bloc 03xx qui ont répondu ; attribut non établi |
| ECDF | 32 | 2/5 | hypothèse | Bitmap de DIDs du bloc 0xDFxx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| ECF0 | 32 | 2/5 | hypothèse | Bitmap de DIDs du bloc 0xF0xx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| ECF1 | 32 | 2/5 | hypothèse | Bitmap de DIDs du bloc 0xF1xx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| ECFD | 32 | 2/5 | hypothèse | Bitmap de DIDs du bloc 0xFDxx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| EE02 | 32 | 2/5 | hypothèse | Bitmap de DIDs du bloc 0x02xx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| EEDF | 32 | 2/5 | hypothèse | Bitmap de DIDs du bloc 0xDFxx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| EEFF | 32 | 2/5 | hypothèse | Bitmap de DIDs du bloc 0xFFxx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| F0A0 | 1 | 2/5 | hypothèse | FOTA Status |  |  | même DID nommé dans CanZE (LBC2), avec une autre longueur ; constant dans tous les relevés : non vérifiable |
| F0A1 | 10 | 2/5 | hypothèse | FOTA_Resume flag and Address |  |  | même DID nommé dans CanZE (S-GW3), avec une autre longueur ; constant dans tous les relevés : non vérifiable |
| F0A5 | 1 | 2/5 | hypothèse | FOTA cancel counter |  |  | même DID nommé dans CanZE (LBC2) ; constant dans tous les relevés : non vérifiable |
| 3007 | 1 | 1/5 | hypothèse | État réinitialisé au branchement | une valeur stable en temps normal |  | passe par d'autres valeurs pendant quelques secondes au rebranchement du câble ; même comportement sur 223030, 223033 et 223034 |
| 3030 | 1 | 1/5 | hypothèse | État réinitialisé au branchement | une valeur stable en temps normal |  | passe par d'autres valeurs pendant quelques secondes au rebranchement du câble ; même comportement sur 223007, 223033 et 223034 |
| 3033 | 1 | 1/5 | hypothèse | État réinitialisé au branchement | une valeur stable en temps normal |  | passe par d'autres valeurs pendant quelques secondes au rebranchement du câble ; même comportement sur 223007, 223030 et 223034 |
| 3034 | 1 | 1/5 | hypothèse | État réinitialisé au branchement | une valeur stable en temps normal |  | passe par d'autres valeurs pendant quelques secondes au rebranchement du câble ; même comportement sur 223007, 223030 et 223033 |
| 5003 | 2 | 1/5 | hypothèse | Grandeur du chargeur active en charge alternative seulement (nature non établie) | raw |  | quelques dizaines pendant une charge alternative, proportionnelle à la tension de la batterie ; quelques unités sinon ; vu dans deux charges |
| 5004 | 2 | 1/5 | hypothèse | Grandeur du chargeur active en charge alternative seulement (nature non établie) | raw |  | quelques dizaines pendant une charge alternative, bruitée ; quelques unités sinon ; aucune relation trouvée avec les autres lectures |
| 5023 | 2 | 1/5 | hypothèse | Température d'un organe du chargeur ? (°C) | raw/10-52 [°C] ? |  | monte lentement pendant une charge alternative ; échelle et décalage repris de 223022, mais elle lit plusieurs degrés au-dessus des autres sondes voiture froide |

## Inconnus (42)

| DID | Octets | Remarques |
|---|---|---|
| 0147 | 68 | table ou structure ; change dans les relevés en direct, sans raison trouvée |
| 0148 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 3 relevés en direct qui le lisent |
| 0300 | 1 | tout à 0xFF ; constant dans les 3 relevés en direct qui le lisent |
| 0301 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 3 relevés en direct qui le lisent |
| 3011 | 2 | constant alors que la tension du réseau 12 V varie : ce n'est pas la tension du réseau 12 V ; une référence ou une consigne fixe ? |
| 3016 | 1 | constant dans les 3 relevés en direct qui le lisent |
| 3017 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 3 relevés en direct qui le lisent |
| 3024 | 1 | ancienne lecture comme une température du convertisseur retirée : elle bouge à peine quand 223022 et 223036 varient de plus de 10 °C |
| 3031 | 1 | n'a changé qu'une fois, autour d'une charge alternative ; aucune explication trouvée |
| 5007 | 2 | fixe à 32768 hors charge alternative, quelques unités au-dessus pendant une charge : une petite grandeur signée du côté secteur ? |
| 5012 | 2 | même codage que 225011 (zéro à 30000), toujours nul à 1 W près |
| 5013 | 1 | constant à 1 dans trois relevés, charge rapide comprise |
| 5014 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 3 relevés en direct qui le lisent |
| 5016 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 3 relevés en direct qui le lisent |
| 5018 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 3 relevés en direct qui le lisent |
| 5019 | 1 | constant dans les 3 relevés en direct qui le lisent |
| 501A | 1 | constant dans les 3 relevés en direct qui le lisent |
| 501B | 1 | constant dans les 3 relevés en direct qui le lisent |
| 501C | 1 | constant dans les 3 relevés en direct qui le lisent |
| 501D | 1 | constant dans les 3 relevés en direct qui le lisent |
| 501E | 1 | tout à zéro au scan à l'arrêt ; constant dans les 3 relevés en direct qui le lisent |
| 5026 | 2 | change d'une lecture à l'autre, en charge ou non |
| 5027 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 3 relevés en direct qui le lisent |
| 5028 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 3 relevés en direct qui le lisent |
| 5031 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 3 relevés en direct qui le lisent |
| 5033 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 3 relevés en direct qui le lisent |
| 5034 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 3 relevés en direct qui le lisent |
| 5035 | 1 | constant dans les 3 relevés en direct qui le lisent |
| 5037 | 2 | change dans les relevés en direct, sans raison trouvée |
| 5070 | 5 | texte de 5 caractères, constant ; peut-être propre à l'exemplaire : ne pas publier son contenu |
| 5071 | 5 | texte de 5 caractères, constant ; peut-être propre à l'exemplaire : ne pas publier son contenu |
| 5072 | 5 | texte de 5 caractères, constant ; peut-être propre à l'exemplaire : ne pas publier son contenu |
| 5073 | 5 | texte de 5 caractères, constant ; peut-être propre à l'exemplaire : ne pas publier son contenu |
| 5074 | 5 | texte de 5 caractères, constant ; peut-être propre à l'exemplaire : ne pas publier son contenu |
| 5075 | 5 | texte de 5 caractères, constant ; peut-être propre à l'exemplaire : ne pas publier son contenu |
| F062 | 1 | tout à 0xFF ; constant dans les 3 relevés en direct qui le lisent |
| F0A2 | 1 | constant dans les 3 relevés en direct qui le lisent |
| F0AA | 6 | 4 premiers octets constants dans les 3 relevés en direct qui le lisent |
| F0AB | 6 | 4 premiers octets constants dans les 3 relevés en direct qui le lisent |
| FD01 | 256 | bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu ; 4 premiers octets constants dans les 3 relevés en direct qui le lisent |
| FD02 | 256 | bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu ; 4 premiers octets constants dans les 3 relevés en direct qui le lisent |
| FD03 | 256 | bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu ; 4 premiers octets constants dans les 3 relevés en direct qui le lisent |
