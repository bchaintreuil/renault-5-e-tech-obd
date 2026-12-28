# ECU 0xDA : Superviseur VE (HEVC, Bosch)

Requête `18DADAF1`, réponse `18DAF1DA`, service UDS `22`. Nom réseau (`F011`) : `RBOSCHEVC3`.

1040 DIDs répondent : 183 identifiés, 199 probables, 658 inconnus. Preuve des deux premiers : 307 mesurés, 41 connus par une source ou une norme seule, 34 hypothèses.

Généré depuis [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) par `tools/build_sheets.py`. Ne pas modifier à la main. Aucune valeur relevée sur la voiture n'est publiée : la colonne *Exemple* contient des valeurs brutes inventées, qui illustrent seulement la formule.

Version anglaise : [ecu-da-supervisor.md](../../en/pids/ecu-da-supervisor.md)

## Identifiés (183)

| DID | Octets | Indice | Preuve | Signification | Décodage | Exemple | Remarques |
|---|---|---|---|---|---|---|---|
| 0129 | 2 | 5/5 | mesuré | Tension réseau 12 V (V) | raw/100 [V] | 0x0546 -> 13.5 V | identique au miroir du PID OBD 22F442 ; même DID sur l'onduleur ; suit 22F442 et la tension mesurée par l'adaptateur au repos, en charge rapide et en charge alternative ; quelques dixièmes de volt sous la sortie du convertisseur 14 V (DADD 223004) |
| 012B | 2 | 5/5 | mesuré | Consigne de tension du convertisseur 14 V (V) | raw/100 [V] |  | une valeur sans bruit que la sortie mesurée du convertisseur (DADD 223004) suit de près ; même valeur que 22012D et 220138 convertisseur en marche ; plus haute pendant une charge, alternative ou rapide ; retombe à une valeur basse fixe quand le convertisseur est arrêté ; le rôle de consigne est déduit de ce comportement |
| 012D | 2 | 5/5 | mesuré | Consigne de tension du convertisseur 14 V, seconde lecture (V) | raw/100 [V] |  | même valeur que 22012B et 220138 convertisseur en marche ; sa valeur de repos, convertisseur arrêté, est différente |
| 0138 | 2 | 5/5 | mesuré | Consigne de tension du convertisseur 14 V, troisième lecture (V) | raw/100 [V] |  | même valeur que 22012B, convertisseur en marche ou arrêté |
| 013C | 1 | 5/5 | mesuré | Courant du réseau 14 V (A) | raw [A], ampères entiers |  | égal au courant de sortie du convertisseur 14 V lu sur le chargeur (DADD 223005) dans trois relevés ; monte avec le frein, la direction, la ventilation et le dégivrage arrière |
| 017D | 4 | 5/5 | mesuré | Compteur de distance par pas de 10 m | raw, grand décalage |  | le nombre de pas correspond à la distance parcourue sur deux trajets (10 m par pas) ; avance au rythme donné par la vitesse du calculateur de frein (DA2D 224B04) |
| 019D | 2 | 5/5 | mesuré | Régime moteur (tr/min) | raw-32768 |  | proportionnel à la vitesse (environ 84 tr/min par km/h), négatif en marche arrière ; rapport constant au régime de roue 2230C7, comme le donne un réducteur à un seul rapport |
| 01A1 | 2 | 5/5 | mesuré | Tension du réseau haute tension, après les contacteurs (V) | environ raw/13 [V] |  | proche de 0 contacteurs ouverts, voiture endormie ; sinon environ un volt sous la tension du BMS, quel que soit le courant ; échelle ajustée sur les lectures ; le calculateur qui la mesure n'est pas établi |
| 01B9 | 1 | 5/5 | mesuré | Charge utilisateur, en pour cent entiers (%) | raw [%] |  | la charge utilisateur du BMS (DADB 229002) arrondie au point le plus proche, dans cinq relevés ; ce n'est pas la charge affichée au tableau de bord |
| 01BE | 2 | 5/5 | mesuré | Limite de couple du moteur (Nm) | raw-1024 [Nm] |  | égale au couple publié du moteur à bas régime, puis à la puissance publiée divisée par le régime ; 1024 quand la voiture n'est pas prête |
| 01DE | 2 | 5/5 | mesuré | Limite de couple du moteur, échelle plus fine (Nm) | (raw - 32768)/32 [Nm] |  | même limite que 2201BE : couple publié du moteur à bas régime, puis puissance publiée divisée par le régime |
| 01E5 | 4 | 5/5 | mesuré | Distance parcourue, valeur récente (km) | (raw - 0x80000000)/1652 [km], par pas de 128 unités |  | avance comme l'odomètre 22F4A6 dans six relevés, à 1 % près ; la valeur récente est repartie une fois, comme le premier mot de 22F817 ; échelle ajustée sur les lectures |
| 01E6 | 4 | 5/5 | mesuré | Distance parcourue, total (km) | (raw - 0x80000000)/1652 [km], par pas de 128 unités |  | d'accord avec l'odomètre 22F4A6 ; échelle ajustée sur les lectures |
| 01F0 | 2 | 5/5 | mesuré | Vitesse véhicule (km/h) | raw/100 [km/h] |  | égale à la vitesse du calculateur de frein (DA2D 224B04) à sa résolution près dans quatre relevés, pente de un à 0,1 % près ; plus fine que 22F40D, qui en est la partie entière |
| 0259 | 1 | 5/5 | mesuré | Température de l'électronique de puissance (°C) | raw-40 [°C] |  | même température que celle lue par le chargeur (DADD 223022, DADD 223036) ; à une unité près de 2230BA ; l'organe mesuré n'est pas établi ; l'ancienne lecture comme une tension 12 V est retirée |
| 026F | 2 | 5/5 | mesuré | Charge utilisateur (%) | raw x 100 / 65535 [%] |  | copie de la charge utilisateur du BMS (DADB 229002), dans cinq relevés ; avance par 0,02 point ; ce n'est pas la charge affichée au tableau de bord |
| 0291 | 1 | 5/5 | mesuré | Décélération longitudinale (m/s2) | int8/10 [m/s2], positive en ralentissant |  | suit la dérivée de la vitesse GPS d'un téléphone dans quatre relevés de route et l'accéléromètre du calculateur de frein (DA2D 224B07) dans un relevé ; échelle connue à 5 % près environ ; en retard d'une seconde environ, donc sans doute filtrée ; calculée sur la vitesse : 0 à chaque arrêt, alors que l'accéléromètre voit la pente |
| 0296 | 1 | 5/5 | mesuré | Frein de parking serré | 1 serré, 0 desserré |  | tous les serrages et desserrages annoncés retrouvés dans quatre relevés ; d'accord avec l'état du frein de parking lu sur le calculateur de frein (DA2D 224D11) ; a lu 0 frein serré pendant une veille avant la mise du contact et 1 dans les trois autres relevés voiture endormie |
| 02A3 | 2 | 5/5 | mesuré | Couple du moteur (Nm) | int16/10 [Nm], positif en traction, négatif en régénération |  | couple fois régime (22019D) concorde avec tension fois courant du BMS dans un relevé de route ; comprend la régénération commandée par la pédale de frein |
| 02B8 | 2 | 5/5 | mesuré | Couple du moteur, en Nm entiers (Nm) | int16 [Nm], positif en traction |  | un dixième de 2202A3 ; même bilan de puissance contre le BMS dans un relevé de route |
| 02BE | 2 | 5/5 | mesuré | Tension cellule mini (V) | raw/100 [V] | 0x0186 -> 3.9 V | égale à la tension du BMS (DADB 229005) divisée par 92 cellules, à la résolution de ce DID près ; 2202BE n'est jamais au-dessus de 2202BF et la moyenne tombe entre les deux, dans quatre relevés ; pas comparées aux extrêmes DADB 229009 et DADB 229007 ; grossière : préférer DADB 229007 et DADB 229009 pour un écart entre cellules |
| 02BF | 2 | 5/5 | mesuré | Tension cellule maxi (V) | raw/100 [V] | 0x0186 -> 3.9 V | égale à la tension du BMS (DADB 229005) divisée par 92 cellules, à la résolution de ce DID près ; 2202BE n'est jamais au-dessus de 2202BF et la moyenne tombe entre les deux, dans quatre relevés ; pas comparées aux extrêmes DADB 229009 et DADB 229007 ; grossière, comme 2202BE |
| 02C1 | 2 | 5/5 | mesuré | Tension HT batterie (V) | raw/10 [V] | 0x0E10 -> 360 V | copie de la tension du BMS (DADB 229005) sans retard mesurable, en roulage et en charge, dans quatre relevés ; reste à la tension du pack contacteurs ouverts, contrairement à 2201A1 |
| 0324 | 1 | 5/5 | mesuré | Énergie utilisable de la batterie à 100 % de charge utilisateur (kWh) | raw [kWh], le plus souvent arrondi au-dessus |  | concorde avec l'énergie disponible du BMS (DADB 2291C8) divisée par la charge utilisateur (DADB 229002) dans trois relevés ; croît avec la température de la batterie ; publié d'abord comme une température, ce qui est faux |
| 0326 | 2 | 5/5 | mesuré | Courant du convertisseur 14 V côté haute tension (A) | raw/100 [A] |  | égal à la puissance du convertisseur lue sur le chargeur (DADD 223013) divisée par la tension de la batterie, dans deux relevés |
| 038E | 2 | 5/5 | mesuré | Pression atmosphérique (hPa) | raw [hPa] |  | à neuf arrêts sur deux jours, la moyenne de chaque arrêt correspond à la pression au niveau de la mer de données météo ramenée à l'altitude GPS, à 3 hPa près environ et sans décalage ; une lecture seule dérive de quelques hPa ; lit trop bas sur la route, jusqu'à 6 hPa environ dans un relevé rapide (air autour du capteur ? hypothèse) ; 22015C est la tension brute du même capteur |
| 0394 | 2 | 5/5 | mesuré | Vitesse affichée au tableau de bord (km/h) | raw/100 [km/h], plancher à 20 km/h |  | environ 1,02 x la vitesse réelle + 2 km/h, dans huit relevés ; reconnue sur deux paliers de régulateur annoncés à la vitesse affichée ; ce n'est pas un régime |
| 03DB | 2 | 5/5 | mesuré | Courant de la batterie haute tension (A) | (raw - 32768)/16,384 [A], positif en charge, négatif en décharge |  | égal au courant du BMS (DADB 229284) à l'arrêt et pendant les deux types de charge, dans trois relevés ; fortes décharges de la route non contrôlées, faute de lectures rapides |
| 1153 | 2 | 5/5 | mesuré | Tension du réseau haute tension, après les contacteurs (V) | raw x 5000/65535 [V] |  | égale à la tension du pack contacteurs fermés ; proche de 0 contacteurs ouverts, voiture endormie ou juste avant une charge, alors que le pack garde sa tension (2202C1) |
| 11C8 | 2 | 5/5 | mesuré | Vitesse véhicule (km/h) | raw/10 [km/h] |  | concorde avec la vitesse du calculateur de frein (pente à moins de 1 % de l'unité) |
| 3011 | 1 | 5/5 | mesuré | Charge réelle (%) | raw/2 [%] |  | la lecture du BMS DADB 229001 moins 3 points, soit (sa valeur brute - 300) x 0,01, dans cinq relevés ; l'écart avec la charge affichée varie : jusqu'à cinq points environ au-dessus, en dessous près du plein ; arrondie au pour cent entier : aucun demi-point n'a jamais été lu |
| 3048 | 2 | 5/5 | mesuré | Puissance de charge prévue ou permise, pas la puissance reçue (kW) | raw [kW], kilowatts entiers |  | en charge rapide : partie entière de la puissance que la batterie permet (DADB 229018), même quand elle en reçoit moins ou plus ; en charge alternative : posée avant le courant, bien sous cette limite ; 0 hors charge, régénération comprise, et batterie à sa limite de charge ; publiée d'abord comme la puissance de charge reçue, ce qui est faux ; « prévue » est une supposition sur son rôle |
| 3049 | 2 | 5/5 | mesuré | Courant fourni par la borne rapide (A) | raw [A], ampères entiers |  | partie entière de 225023 ; proche du courant de la batterie lu par le BMS (DADB 229284), auquel manque ce que la voiture consomme elle-même ; 0 hors charge rapide active |
| 304E | 2 | 5/5 | mesuré | Tension du secteur (V) | raw [V], volts entiers ; 0 hors charge alternative |  | égale à la tension du secteur lue sur le chargeur (DADD 225000) dans deux relevés |
| 3050 | 1 | 5/5 | mesuré | Charge active | 1 du démarrage à l'arrêt d'une charge, alternative ou rapide, 0 sinon, y compris prise branchée en attente |  | contrôlé contre le courant de la batterie dans les deux types de charge ; revient à 0 quelques secondes après la fin du courant, prise encore branchée, pour une charge rapide et pour une charge alternative jusqu'à la batterie pleine ; 0 aussi pour une charge alternative arrêtée à la limite de charge réglée ; un balayage statique a lu 1 en alternatif, batterie à sa limite, secteur présent et chargeur presque sans charge : il ne prouve pas que du courant entre dans la batterie |
| 3052 | 1 | 5/5 | mesuré | Courant tiré du secteur pendant une charge alternative (A) | raw [A], ampères entiers ; 0 sans charge alternative active |  | partie entière de la première mesure de courant du chargeur (DADD 225005), dans deux relevés ; ce n'est pas la limite annoncée par la borne |
| 3055 | 1 | 5/5 | mesuré | Rapport cyclique du signal pilote de charge, en pour cent entiers (%) | raw [%] |  | partie entière de 22E187 dans sept relevés ; ce n'est pas un état de la charge : en alternatif la valeur dépend du courant annoncé par la borne |
| 3056 | 1 | 5/5 | mesuré | État de la charge | 0 hors session, 5 charge active (alternative ou rapide), 8 ou 9 prise branchée sans charge active (attente du programmateur, charge rapide finie) |  | valeur 5 contrôlée contre le courant de la batterie lu par le BMS dans neuf relevés ; ce qui distingue 8 de 9 n'est pas établi |
| 3057 | 1 | 5/5 | mesuré | Prise alternative branchée | 3 tant qu'une prise alternative est branchée, en attente ou en charge, 4 sinon, prise rapide comprise |  | une seule valeur par phase dans tous les relevés de charge ; contrôlé contre le courant du pilote lu sur le chargeur (DADD 225032), dans trois relevés |
| 305A | 1 | 5/5 | mesuré | Prise branchée, et son type | 0 aucune prise, 1 prise alternative, 2 prise rapide |  | garde sa valeur tant que la prise est branchée, en charge ou non ; vu avec les deux types de prise ; contrôlé contre le courant du pilote lu sur le chargeur (DADD 225032) en alternatif, et contre le courant de la batterie en charge rapide |
| 305F | 2 | 5/5 | mesuré | Énergie chargée depuis la dernière remise à zéro (kWh) | raw [kWh], kilowattheures entiers |  | repart parfois de zéro, peut-être à l'effacement des codes défaut (cause non prouvée) ; le total est 223061 ; même compte que le mot 5 de 22F81C dans le balayage complet |
| 3061 | 4 | 5/5 | mesuré | Énergie chargée, total (kWh) | raw-0x80000000 [kWh], kilowattheures entiers |  | suit le compteur du BMS (DADB 229243) avec un décalage constant, dans les deux types de charge ; même compte que le mot 6 de 22F81C dans le balayage complet |
| 3066 | 2 | 5/5 | mesuré | Couple demandé par le conducteur (Nm) | int16/10 [Nm] |  | couple de traction à l'accélération, couple de lever de pied pédale relâchée, un niveau par réglage de régénération ; ne suit pas la pédale de frein, contrairement au couple réel 2202A3 ; bilan de puissance contrôlé contre le BMS, frein relâché |
| 3088 | 1 | 5/5 | mesuré | Charge rapide active | 1 pendant une charge rapide active, 0 sinon, charge alternative comprise |  | contrôlé contre le courant de la batterie lu par le BMS ; 1 du début à la fin du courant |
| 3093 | 1 | 5/5 | mesuré | Température batterie, moyenne (°C) | raw-40 [°C] |  | DADB 229012 arrondi au degré entier |
| 309D | 1 | 5/5 | mesuré | Charge rapide active, autre codage | 9 pendant une charge rapide active, 18 sinon |  | contrôlé contre le courant de la batterie lu par le BMS |
| 30A5 | 2 | 5/5 | mesuré | Puissance de charge maximale admise par la batterie (kW) | raw [kW], kilowatts entiers |  | DADB 229018 arrondi au kilowatt le plus proche, et non tronqué |
| 30AF | 4 | 5/5 | mesuré | Limite de puissance de traction (W) | raw [W] |  | exactement la puissance publiée du moteur au-dessus de 5000 tr/min, moins en dessous ; 100 quand la voiture n'est pas prête |
| 30B3 | 1 | 5/5 | mesuré | Température de la batterie, sonde la plus chaude (°C) | raw-40 [°C] | 0x3C -> 20 °C | copie de DADB 229014 au degré entier, dans trois relevés |
| 30B4 | 1 | 5/5 | mesuré | Température de la batterie, sonde la plus froide (°C) | raw-40 [°C] | 0x3C -> 20 °C | copie de DADB 229013 au degré entier, dans trois relevés |
| 30B6 | 1 | 5/5 | mesuré | Température du liquide de refroidissement à l'entrée de la batterie (°C) | raw-40 [°C] | 0x3C -> 20 °C | DADB 2291CD arrondi au degré entier, dans trois relevés |
| 30BA | 1 | 5/5 | mesuré | Température de l'électronique de puissance, seconde lecture (°C) | raw-40 [°C] |  | à une unité près de 220259 ; même température que celle lue par le chargeur (DADD 223022, DADD 223036) ; l'organe mesuré n'est pas établi ; l'ancienne lecture comme une tension 12 V est retirée |
| 30C7 | 2 | 5/5 | mesuré | Régime de roue (tr/min) | raw [tr/min] |  | proportionnel à la vitesse, avec un rapport qui correspond à la circonférence du pneu |
| 30C8 | 2 | 5/5 | mesuré | Régime de roue (tr/min) | raw [tr/min] |  | proportionnel à la vitesse, avec un rapport qui correspond à la circonférence du pneu |
| 30CE | 2 | 5/5 | mesuré | Vitesse véhicule (km/h) | raw/100 [km/h] |  | concorde avec la vitesse du calculateur de frein (pente à moins de 1 % de l'unité) |
| 30E1 | 1 | 5/5 | mesuré | Charge rapide active, inversé | 0 pendant une charge rapide active, 1 sinon |  | contrôlé contre le courant de la batterie lu par le BMS |
| 30EF | 1 | 5/5 | mesuré | Charge rapide active, inversé, seconde lecture | 0 pendant une charge rapide active, 1 sinon |  | contrôlé contre le courant de la batterie lu par le BMS |
| 3145 | 1 | 5/5 | mesuré | Température du liquide de refroidissement à l'entrée de la batterie, seconde lecture (°C) | raw-40 [°C] |  | DADB 2291CD au degré entier, comme 2230B6, dans trois relevés |
| 31B3 | 2 | 5/5 | mesuré | Puissance électrique du compresseur de climatisation (W) | raw x 10 [W] |  | climatisation et pompe à chaleur ; échelle contrôlée sur le bilan des courants vus par le superviseur, à puissance modérée seulement ; nulle conditionnement d'air arrêté, et la pression du fluide frigorigène monte avec elle |
| 31D4 | 4 | 5/5 | mesuré | Énergie prise par le convertisseur 14 V côté haute tension (J) | raw-0x80000000 [J], compteur cumulé |  | sa cadence est la puissance du convertisseur lue sur le chargeur (DADD 223013), dans deux relevés ; zéro supposé, par analogie avec le compteur de durée d'éveil 220430 |
| 5011 | 1 | 5/5 | mesuré | Charge rapide active, autre lecture | 1 pendant une charge rapide active, 0 sinon |  | contrôlé contre le courant de la batterie lu par le BMS |
| 5013 | 1 | 5/5 | mesuré | Charge rapide active, autre lecture | 1 pendant une charge rapide active, 0 sinon |  | contrôlé contre le courant de la batterie lu par le BMS |
| 5014 | 1 | 5/5 | mesuré | Charge rapide active, autre lecture | 1 pendant une charge rapide active, 0 sinon |  | contrôlé contre le courant de la batterie lu par le BMS |
| 5019 | 1 | 5/5 | mesuré | Phase de la charge rapide | 10 pendant une charge rapide active, 1 pendant sa préparation, 0 sinon |  | valeur 10 contrôlée contre le courant de la batterie ; valeur 1 lue une fois, peu avant le courant |
| 501D | 1 | 5/5 | mesuré | Phase de la charge rapide, troisième codage | 6 pendant une charge rapide active, 1 pendant sa préparation, 0 sinon |  | valeur 6 contrôlée contre le courant de la batterie ; valeur 1 lue une fois, peu avant le courant |
| 5023 | 2 | 5/5 | mesuré | Courant fourni par la borne rapide (A) | (raw - 20000)/10 [A], 0 hors charge rapide active |  | mesuré côté borne : au-dessus du courant de la batterie lu par le BMS (DADB 229284) de ce que tirent les auxiliaires, nettement plus pendant le chauffage de la batterie |
| 502C | 2 | 5/5 | mesuré | Puissance fournie à la voiture par l'infrastructure de charge (kW) | raw/20 [kW] |  | en charge alternative : la puissance que le chargeur embarqué tire du secteur (DADD 225011), au-dessus de ce qui atteint la batterie ; en charge rapide : tension du pack fois courant de la borne 225023 ; garde une petite valeur après la fin d'une charge rapide tant que la prise est branchée |
| E10A | 2 | 5/5 | mesuré | Tension du réseau 12 V, autre lecture (V) | raw x 0,02 [V] |  | même tension que 22F442 ; quelques dixièmes de volt sous la sortie du convertisseur 14 V (DADD 223004) |
| E149 | 2 | 5/5 | mesuré | Charge active, autre codage | 10000 pendant qu'une charge est active, alternative ou rapide, 0 sinon |  | contrôlé contre le courant de la batterie lu par le BMS ; une commande à 100,00 % ? (hypothèse sur l'unité) |
| E14E | 2 | 5/5 | mesuré | Charge rapide active (premier octet) | premier octet : 32 pendant une charge rapide active, 0 sinon |  | contrôlé contre le courant de la batterie lu par le BMS |
| E14F | 2 | 5/5 | mesuré | Charge rapide active, autre codage | 10000 pendant une charge rapide active, 0 sinon |  | contrôlé contre le courant de la batterie lu par le BMS ; une commande à 100,00 %, des contacteurs de charge rapide ? (hypothèse) |
| E151 | 2 | 5/5 | mesuré | Charge rapide active (premier octet), seconde lecture | premier octet : 32 pendant une charge rapide active, 0 sinon |  | contrôlé contre le courant de la batterie lu par le BMS |
| E152 | 2 | 5/5 | mesuré | Charge rapide active, autre codage, seconde lecture | 10000 pendant une charge rapide active, 0 sinon |  | contrôlé contre le courant de la batterie lu par le BMS ; toujours avec 22E14F |
| E187 | 2 | 5/5 | mesuré | Rapport cyclique du signal pilote de charge (%) | raw/100 [%] ; entre 10 et 85 %, courant annoncé par la borne = rapport cyclique x 0,6 A (IEC 61851-1) ; environ 5 % en charge rapide (communication numérique) ; 0 débranchée |  | redonne le courant du pilote lu sur le chargeur (DADD 225032) dans un relevé de charge alternative et dans le balayage complet ; un seul calibre de borne vu ; lit 100 % une fois la charge rapide finie, prise encore branchée |
| F0D0 | 3 | 5/5 | mesuré | Kilométrage véhicule (km entiers) | raw [km] |  | égal à l'odomètre recopié par le BMS (DADB 22925F) au kilomètre près ; passe au kilomètre suivant un peu avant 22F4A6, et peut donc lire un de plus que le tableau de bord |
| F182 | 10 | 5/5 | source | applicationDataIdentification |  |  | DID normalisé ISO 14229 |
| F187 | 10 | 5/5 | source | vehicleManufacturerSparePartNumber (référence pièce) | 237D40976R |  | DID normalisé ISO 14229 |
| F188 | 10 | 5/5 | source | vehicleManufacturerECUSoftwareNumber | 237D52288R |  | DID normalisé ISO 14229 |
| F18A | 10 | 5/5 | source | systemSupplierIdentifier (fournisseur) | BOSCH |  | DID normalisé ISO 14229 |
| F18C | 20 | 5/5 | source | ECUSerialNumber |  |  | DID normalisé ISO 14229 ; numéro de série : ne pas le publier |
| F18E | 10 | 5/5 | source | vehicleManufacturerKitAssemblyPartNumber |  |  | DID normalisé ISO 14229 |
| F190 | 17 | 5/5 | source | VIN |  |  | DID normalisé ISO 14229 ; identifie la voiture : ne jamais publier son contenu |
| F191 | 10 | 5/5 | source | vehicleManufacturerECUHardwareNumber | 237D40975R |  | DID normalisé ISO 14229 |
| F194 | 10 | 5/5 | source | systemSupplierECUSoftwareNumber | A211 |  | DID normalisé ISO 14229 |
| F195 | 32 | 5/5 | source | systemSupplierECUSoftwareVersionNumber | 9811 |  | DID normalisé ISO 14229 |
| F196 | 10 | 5/5 | source | exhaustRegulationOrTypeApprovalNumber | HMLGT7028R |  | DID normalisé ISO 14229 |
| F197 | 32 | 5/5 | source | systemNameOrEngineType | HPCM-HybridPtCtrl |  | DID normalisé ISO 14229 |
| F40D | 1 | 5/5 | mesuré | PID OBD $0D : Vitesse véhicule (km/h) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; partie entière de la vitesse du calculateur de frein (DA2D 224B04) dans quatre relevés ; pour une vitesse plus fine, prendre 2201F0 |
| F442 | 2 | 5/5 | mesuré | PID OBD $42 : Tension du calculateur (V, raw/1000) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; avance par 0,02 V ; le réseau 12 V vu par le superviseur, quelques dixièmes de volt sous la sortie du convertisseur 14 V (DADD 223004) |
| F446 | 1 | 5/5 | mesuré | PID OBD $46 : Température d'air ambiant (°C, raw-40) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; arrondi de 2202BD, plus fin ; égal à la température extérieure du tableau de bord à un degré près |
| F449 | 1 | 5/5 | mesuré | PID OBD $49 : Position pédale d'accélérateur D (%, raw/2.55) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; même octet que le PID $49 du Mode 01, servi par le chargeur ; la course utile ne va pas de 0 à 100 % : pour une demande de 0 à 100, voir 22029F |
| F44A | 1 | 5/5 | mesuré | PID OBD $4A : Position pédale d'accélérateur E (%, raw/2.55) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; égale à la position D (22F449) dans deux relevés |
| F45B | 1 | 5/5 | mesuré | PID OBD $5B : Charge restante batterie hybride/VE (%, raw/2.55) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; arrondi de la charge utilisateur du BMS (DADB 229002) fois 2,55, dans quatre relevés ; plus fin que le PID $5B du Mode 01, servi par le BMS et tronqué au pour cent ; ce n'est pas la charge du tableau de bord |
| F49A | 6 | 5/5 | mesuré | PID OBD $9A : données système hybride/VE (tension et courant HT) | octets 3-4, non signés, /64 [V] ; octets 5-6, signés, /10 [A], positif en sortie de batterie |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; d'accord avec la tension et le courant du BMS sur les paliers ; renouvelé environ une fois par seconde, environ 0,75 s derrière le BMS : pour le courant, préférer DADB 229284 |
| F4A6 | 4 | 5/5 | mesuré | PID OBD $A6 : Odomètre (km, raw/10) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; égal à l'odomètre recopié par le BMS (DADB 22925F) à 0,2 km près ; le tableau de bord en affiche la partie entière |
| F4B7 | 7 | 5/5 | mesuré | PID OBD $B7 : températures de la batterie (°C) | octet 1 : bits de prise en charge ; octets 2 à 4, raw-40 [°C] : minimum, maximum, moyenne ; puis, selon la norme : octet 5 barre omnibus (non prise en charge sur cette voiture), octet 6, raw-40 [°C] : liquide, octet 7 : état du circuit thermique ; octets 5 à 7 non lus en direct |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; minimum, maximum et moyenne égaux à DADB 229013, DADB 229014 et DADB 229012 au degré entier, dans trois relevés |
| F817 | 16 | 5/5 | mesuré | InfoType OBD $17 : données d'usage du véhicule, distance récente et totale (km) | 4 mots de 4 octets : distance récente, puis distance totale, raw/10 [km] ; puis carburant consommé récent et total, à zéro sur une voiture électrique |  | la distance récente avance comme le compteur de distance 22017D ; elle est repartie de zéro une fois ; ce n'est pas le compteur partiel du tableau de bord, dont les remises à zéro ne la changent pas ; le total concorde avec l'odomètre à un kilomètre près environ dans le balayage complet ; nommé dans le manuel d'un simulateur OBD (Au Group Electronics, tableaux 2-7 et 4-13) avec les mêmes quatre mots |
| 0106 | 1 | 4/5 | mesuré | Contact coupé | 7 coupé, 0 mis |  | inverse de 22E16A, mêmes instants |
| 0116 | 2 | 4/5 | mesuré | Charge active (premier octet) et champ de bits : contact, pédales, rapport, mouvement (second octet) | premier octet : 1 pendant qu'une charge est active (alternative ou rapide), 0 sinon ; second octet, champ de bits : bit 0 (0x01) contact coupé, bit 1 (0x02) accélérateur enfoncé, bit 2 (0x04) frein enfoncé, bit 3 (0x08) rapport engagé (R ou D), bit 4 (0x10) voiture en mouvement |  | premier octet contrôlé contre le courant de la batterie lu par le BMS dans douze relevés, voiture à l'arrêt ; à la fin d'une charge alternative il retombe avec 223050, prise encore branchée ; comme lui, 1 dans un balayage statique, batterie à sa limite ; les bits du second octet suivent les actions annoncées sur le contact, les pédales et le sélecteur ; le bit 4 se lève dès que la voiture avance au pas ; le bit 2 peut se lever sans appui quand le superviseur dort |
| 012C | 1 | 4/5 | mesuré | État d'éveil du véhicule | 0 superviseur endormi (voiture coupée seulement, y compris en charge contact coupé), 1 éveillé sans être prêt, 3 prêt à rouler |  | le passage à 3 ne dépend pas de la position D ; tant qu'il lit 0, d'autres DIDs de ce calculateur gardent une valeur par défaut : 2201F3 lit alors 1, comme si le frein était enfoncé |
| 0159 | 2 | 4/5 | mesuré | Tension réseau 12 V, 2e mesure (V) | raw/100 [V] | 0x0546 -> 13.5 V | même valeur que 0129 ; même DID sur l'onduleur ; suit 22F442 et la tension mesurée par l'adaptateur au repos, en charge rapide et en charge alternative |
| 015A | 4 | 4/5 | mesuré | Temps absolu depuis la 1re mise sous tension (min) | raw-0xFF800000 [min] |  | même DID sur l'onduleur, décalé du temps écoulé entre les deux scans ; cohérent avec DADB 229261 ; +1 par minute en suivi direct |
| 015B | 4 | 4/5 | mesuré | Temps absolu depuis la 1re mise sous tension (s) | raw-0x80000000 [s] |  | +1 par seconde entre deux lectures ; même DID sur l'onduleur avec l'écart de temps attendu ; varie entre deux lectures ; +1 par seconde sur 30 min de relevé |
| 0193 | 1 | 4/5 | mesuré | Prêt à rouler | 4 prête, 0 sinon, y compris contact mis sans être prête |  | bascule avec 22012C sur trois relevés |
| 01BA | 1 | 4/5 | mesuré | Prêt à rouler | 1 prêt, 0 sinon |  | bascule avec 22012C ; 220319 vaut aussi 1 en charge |
| 01C2 | 1 | 4/5 | mesuré | État d'alimentation | 1 prête à rouler, 2 coupée, 0 contact mis sans être prête, ou, après certains sommeils, contact coupé et pas remis depuis (bit 0 (0x01) prête, bit 1 (0x02) contact coupé) |  | suit 22E16A et 220193 sur des cycles répétés éteinte, contact, prête dans deux relevés ; concorde avec l'état d'éveil (22012C) et l'état du contact (22E16A) à chaque lecture d'un relevé sur route, d'un relevé de charge rapide et d'un relevé de charge alternative, y compris une phase contact mis sans prête ; lit 0 au lieu de 2, contact coupé, dans une veille complète, et voiture éveillée mais contact pas remis depuis (deux épisodes) ; lit bien 2 superviseur endormi pendant une charge, et de nouveau éveillé ensuite ; préférer 2202D3, qui distingue ces cas |
| 01E8 | 1 | 4/5 | mesuré | Contact mis | 1 mis, 0 coupé |  | mise et coupure du contact retrouvées sur deux relevés |
| 01EB | 2 | 4/5 | mesuré | Pédale d'accélérateur, piste 1 (brut, unité non établie) | raw |  | croît avec la position de pédale 22F449 dans tous les relevés de route ; non nulle au repos |
| 01EC | 2 | 4/5 | mesuré | Pédale d'accélérateur, piste 2 (brut, unité non établie) | raw |  | la moitié de la piste 1 (2201EB) dans dix relevés |
| 01EF | 1 | 4/5 | mesuré | Contact mis sans être prête | 3 dans cet état, 0 sinon |  | retrouvé dans toutes ces phases de douze relevés, sans exception ; suit 22E16A et 220193 |
| 01F3 | 1 | 4/5 | mesuré | Pédale de frein enfoncée | 0 relâchée, 1 enfoncée |  | tous les appuis annoncés retrouvés dans quatre relevés ; lit 1 sans appui quand le superviseur dort (état d'éveil 22012C à 0) ; 22026A, 22026B, 2203F5 et 2203F7 lisent alors relâché pendant une charge, mais pas toujours autrement ; des appuis brefs vus par les autres lectures du frein manquent ici (cause non tranchée) |
| 01FA | 1 | 4/5 | mesuré | Pédale d'accélérateur en fin de course | 1 en fin de course, 0 sinon |  | suit les actions annoncées dans deux relevés, toujours avec le bit 10 de 220393 ; reste à 0 quand la pédale n'est que partiellement enfoncée |
| 020D | 1 | 4/5 | mesuré | Position du sélecteur | 2 = R, 3 = N, 4 = D |  | toutes les manœuvres annoncées retrouvées sur quatre relevés ; lit 3 chaque fois que la voiture est coupée ou endormie ou en charge |
| 020F | 1 | 4/5 | mesuré | Position du sélecteur | 1 = R, 2 = N, 3 = D |  | mêmes instants que 22020D |
| 0215 | 1 | 4/5 | mesuré | Marche arrière sélectionnée | 1 en R, 3 sinon |  | en R seulement, sur deux relevés |
| 0219 | 1 | 4/5 | mesuré | Prêt à rouler | 1 prêt, 0 sinon |  | bascule avec 22012C ; 220319 vaut aussi 1 en charge |
| 0256 | 1 | 4/5 | mesuré | État combiné : prêt à rouler ou charge | 170 prête à rouler, 85 charge alternative active, 43 charge rapide active, 0 sinon |  | bascule en même temps que 22012C et dans les deux types de charge ; revient à 0 à la fin de la charge, prise encore branchée, qu'elle ait été arrêtée ou que la batterie soit pleine ; comme 223050, encore à sa valeur de charge (85) dans un balayage statique, batterie à sa limite |
| 026A | 1 | 4/5 | mesuré | Pédale de frein enfoncée | 1 relâché, 4 enfoncé, 2 appui léger ou en passant |  | d'accord avec l'état de la pédale 2201F3, à quelques lectures près, quand les deux sont lus ensemble ; superviseur endormi (22012C à 0), lit relâché pendant une charge, mais enfoncé sans appui dans une veille complète avant la mise du contact (un épisode) : ne lire aucun état de frein quand 22012C est à 0 |
| 026B | 1 | 4/5 | mesuré | Pédale de frein enfoncée | 0 relâchée, 1 enfoncée |  | tous les appuis annoncés retrouvés dans quatre relevés ; superviseur endormi (22012C à 0), lit relâché pendant une charge, mais enfoncé sans appui dans une veille complète avant la mise du contact (un épisode) : ne lire aucun état de frein quand 22012C est à 0 |
| 0272 | 1 | 4/5 | mesuré | Pas prête à rouler | 1 prête, 3 sinon |  | suit 220193 sans exception ; une troisième valeur apparaît brièvement au début d'une charge alternative |
| 0295 | 1 | 4/5 | mesuré | Accélérateur relâché | 1 pied levé, 0 sinon |  | d'accord avec la position de pédale 22F449, au repos ou non, dans douze relevés |
| 0299 | 1 | 4/5 | mesuré | Réglage de réponse du groupe motopropulseur | 0 normale, 1 éco, 2 sport |  | suit la réponse du groupe motopropulseur choisie dans le mode de conduite personnalisé, pas le mode lui-même ; suit les changements annoncés dans trois relevés, à l'arrêt et sur route ; ne change pas avec le niveau de régénération |
| 02A8 | 1 | 4/5 | mesuré | Course de la pédale d'accélérateur | raw, 0 au repos à 250 en fin de course |  | suit les actions annoncées dans deux relevés, nulle dès que la pédale est au repos ; soit 0,4 % de course par unité si 250 est la pleine course ; l'échelle de 2201F5 en est tirée |
| 02A9 | 1 | 4/5 | mesuré | Course de la pédale d'accélérateur, seconde piste | brut, 0 au repos à 255 en fin de course |  | suit les actions annoncées dans deux relevés, nulle dès que la pédale est au repos |
| 02AA | 1 | 4/5 | mesuré | Pédale d'accélérateur, autre échelle | brut, 0 au repos à 255 en fin de course |  | suit les actions annoncées dans deux relevés ; croît plus vite que 2202A8 et 2202A9 et sature avant elles |
| 02C6 | 1 | 4/5 | mesuré | Limiteur de vitesse sélectionné | 1 sélectionné, 0 sinon |  | change en même temps que 22032C et que le bit 11 de 220393 ; suit les actions annoncées dans deux relevés, aucun changement en dehors |
| 02D2 | 1 | 4/5 | mesuré | Feux de détresse allumés | 1 allumés, 0 éteints |  | suit les feux de détresse annoncés dans trois relevés |
| 02D3 | 1 | 4/5 | mesuré | État d'alimentation, autre codage | 6 prête à rouler, 3 contact mis sans être prête, 2 coupée et éveillée (aussi en passant à la mise en route), 0 superviseur endormi, 5 vu autour de l'endormissement et du réveil dans deux relevés de charge |  | suit 22E16A et 220193 sur des cycles répétés éteinte, contact, prête dans deux relevés ; concorde avec l'état d'éveil (22012C) et l'état du contact (22E16A) dans un relevé sur route et deux relevés de charge ; 0 se lit superviseur endormi, pendant une charge ou avant la mise du contact ; 5 seulement dans deux relevés de charge |
| 0319 | 1 | 4/5 | mesuré | Prête à rouler, ou charge active | 1 prête ou en charge (alternative ou rapide), 0 sinon |  | publié d'abord comme « prête à rouler » seul ; 1 dans toutes les phases de charge des relevés, 0 une fois la charge finie, prise encore branchée, arrêtée ou batterie pleine ; comme 223050, 1 dans un balayage statique, batterie à sa limite |
| 031E | 1 | 4/5 | mesuré | Ceinture du conducteur détachée | 0 bouclée, 1 détachée, 2 vu une fois, détachée et porte ouverte |  | suit les actions annoncées dans deux relevés ; ne réagit pas à la porte seule quand la ceinture est bouclée |
| 032C | 1 | 4/5 | mesuré | Limiteur de vitesse sélectionné, autre codage | 2 sélectionné, 0 sinon |  | change en même temps que 2202C6 ; suit les actions annoncées dans deux relevés, aucun changement en dehors |
| 032F | 1 | 4/5 | mesuré | Champ de bits : point mort, pédale de frein, régulateur ou limiteur | bit 4 (0x10) = sélecteur en N, bit 2 (0x04) = pédale de frein enfoncée, bit 0 (0x01) = régulateur ou limiteur sélectionné, contact mis |  | le bit 4 est d'accord avec le sélecteur (22020D) à chaque lecture, le bit 2 avec la pédale de frein (2201F3) dans quatre relevés ; le bit 0 reste à préciser : sur un trajet il est levé alors que 220338 et 2202C6 lisent 0 ; le bit 2 peut se lever sans appui quand le superviseur dort |
| 0330 | 1 | 4/5 | mesuré | Champ de bits : frein de parking et marche arrière | bit 4 (0x10) = frein de parking serré, bit 1 (0x02) = marche arrière sélectionnée |  | suit 220296 et 220215 dans quatorze relevés, sans exception |
| 0338 | 1 | 4/5 | mesuré | État du régulateur de vitesse | 0 aucun, 3 sélectionné (peut rester à 3 après la coupure du contact, 0 après un sommeil de la voiture), 6 en régulation, 4 suspendu après une régulation, 8 vu en passant au passage à prête |  | sélectionné et aucun suivent les actions annoncées dans deux relevés à l'arrêt ; 6 lu seulement dans les deux paliers annoncés au régulateur, peu de lectures ; 4 après chacun d'eux |
| 033E | 1 | 4/5 | mesuré | Contact coupé, et sommeil du superviseur | 0 contact mis, et parfois contact coupé, voiture éveillée après un sommeil et contact pas remis depuis ; 1 contact coupé, superviseur éveillé ; 2 ou 3 superviseur endormi |  | suit 22E16A et l'état d'éveil 22012C dans neuf relevés ; ce qui distingue 2 de 3 n'est pas établi ; exception, dans trois relevés : 0 au lieu de 1 contact coupé, voiture éveillée après un sommeil et contact pas remis depuis ; dans un quatrième il a lu 1, comme attendu, dans ce cas ; préférer 22E16A |
| 0349 | 1 | 4/5 | mesuré | Prêt à rouler | 2 prêt, 0 sinon |  | bascule avec 22012C |
| 034C | 1 | 4/5 | mesuré | Porte conducteur ouverte | 1 ouverte, 0 fermée |  | suit les actions annoncées dans deux relevés |
| 0390 | 2 | 4/5 | mesuré | Pédale de frein enfoncée | premier octet : 0 relâché, 0x90 enfoncé (0xB0 lu une fois), 0x80 appui léger ou en passant ; superviseur endormi, 0x10 seul pendant une charge, 0xB0 dans une veille complète |  | d'accord avec l'état de la pédale 2201F3, à quelques lectures près, quand les deux sont lus ensemble ; superviseur endormi (22012C à 0), lit relâché pendant une charge, mais enfoncé sans appui dans une veille complète avant la mise du contact (un épisode) : ne lire aucun état de frein quand 22012C est à 0 |
| 0393 | 2 | 4/5 | mesuré | Champ de bits : fin de course de l'accélérateur, limiteur de vitesse | bit 10 (0x0400) = pédale en fin de course, bit 11 (0x0800) = limiteur de vitesse sélectionné |  | suit 2201FA et 2202C6 et les actions annoncées, dans trois relevés ; les autres bits n'ont jamais changé |
| 03F5 | 1 | 4/5 | mesuré | Pédale de frein enfoncée | 1 relâché ou appui léger, 4 enfoncé franchement ; 2 lu seulement superviseur endormi |  | d'accord avec l'état de la pédale 2201F3, à quelques lectures près, quand les deux sont lus ensemble ; superviseur endormi (22012C à 0), lit relâché pendant une charge, mais enfoncé sans appui dans une veille complète avant la mise du contact (un épisode) : ne lire aucun état de frein quand 22012C est à 0 |
| 03F7 | 1 | 4/5 | mesuré | Pédale de frein enfoncée | 1 relâchée, 2 enfoncée |  | d'accord avec l'état de la pédale 2201F3, à quelques lectures près, quand les deux sont lus ensemble ; superviseur endormi (22012C à 0), lit relâché pendant une charge, mais enfoncé sans appui dans une veille complète avant la mise du contact (un épisode) : ne lire aucun état de frein quand 22012C est à 0 |
| 0430 | 4 | 4/5 | mesuré | Durée d'éveil cumulée (s) | raw-0x80000000 [s] |  | un pas par seconde tant que la voiture est éveillée, s'arrête pendant un sommeil complet ; même compteur que 2230DF et 2230E2 ; zéro contrôlé : le total s'accorde avec les heures entières de 22045F à 1 % près environ |
| 0442 | 1 | 4/5 | mesuré | Réglage de réponse du groupe motopropulseur, autre codage | 1 normale, 3 éco, 2 sport |  | change en même temps que 220299, dont il donne la valeur dans un autre codage ; suit les changements annoncés dans trois relevés, à l'arrêt et sur route |
| 1086 | 1 | 4/5 | mesuré | Pas prête à rouler, autre codage | 1 prête, 2 sinon, 0 à la place de 2 après certains sommeils, contact mis ou non, jusqu'à ce que la voiture soit prête à rouler, et parfois en passant lors d'un changement d'état (bit 0 (0x01) = prête) |  | suit 220193 sans exception |
| 309B | 1 | 4/5 | mesuré | Rapport engagé (R ou D) | 1 engagé, 0 en N |  | d'accord avec le sélecteur 22020D à chaque lecture de douze relevés |
| 309C | 1 | 4/5 | mesuré | Sélecteur en N | 1 en N, 0 en R ou D |  | inverse de 22309B ; d'accord avec le sélecteur 22020D à chaque lecture de onze relevés |
| 30DC | 2 | 4/5 | mesuré | Régime moteur (tr/min), signé | int16 [tr/min] |  | égal à 22019D moins 32768, dans deux relevés |
| 30DF | 4 | 4/5 | mesuré | Durée d'éveil cumulée, seconde lecture (s) | raw-0x80000000 [s] |  | même compteur que 220430 : un pas par seconde tant que la voiture est éveillée, s'arrête pendant un sommeil complet ; même zéro |
| 30E2 | 4 | 4/5 | mesuré | Durée d'éveil cumulée, troisième lecture (s) | raw-0x80000000 [s] |  | même compteur que 220430 : un pas par seconde tant que la voiture est éveillée, s'arrête pendant un sommeil complet ; même zéro |
| 3186 | 1 | 4/5 | mesuré | Limite de décharge du V2L réglée par le conducteur (%) | raw [%] | 0x32 -> 50 % | suit les deux changements annoncés de ce réglage, dans un relevé ; seul à changer parmi les 626 DIDs lus dans ce relevé, les longs sur leurs quatre premiers octets seulement ; constant dans les huit autres relevés qui le lisent, à la valeur qu'il avait avant le premier changement ; l'arrêt du V2L à ce pourcentage affiché n'a pas été essayé |
| 318A | 4 | 4/5 | mesuré | Durée d'éveil cumulée, compteur distinct (s) | raw-0x80000000 [s] |  | un pas par seconde tant que la voiture est éveillée, s'arrête pendant un sommeil complet ; repart environ une seconde après 220430 à chaque réveil ; le total s'accorde avec 220430, et avec les heures entières de 22045F, à 1 % près environ |
| 318B | 4 | 4/5 | mesuré | Durée d'éveil cumulée, compteur distinct, seconde lecture (s) | raw-0x80000000 [s] |  | comme 22318A |
| 31A7 | 1 | 4/5 | mesuré | Contact mis | 1 mis, 0 coupé |  | mise et coupure du contact retrouvées sur deux relevés |
| 5001 | 2 | 4/5 | mesuré | Rapport engagé (R ou D) | 1000 engagé, 0 en N |  | d'accord avec le sélecteur 22020D à chaque lecture de onze relevés |
| 502E | 1 | 4/5 | mesuré | Limite de charge réglée par le conducteur, en pour cent affichés (%) | raw [%] | 0x32 -> 50 % | suit tous les changements annoncés de la limite, dans trois relevés ; à l'échelle du tableau de bord, pas de la charge utilisateur DADB 229002 |
| E10B | 1 | 4/5 | mesuré | Pédale de frein enfoncée | 0 relâché ou appui léger, 1 enfoncé franchement ; lit 1 quand le superviseur dort |  | d'accord avec l'état de la pédale 2201F3 dans presque toutes les lectures ; s'en écarte sur un appui léger, que 2201F3 voit et pas lui |
| E16A | 1 | 4/5 | mesuré | Contact mis | 1 mis, 0 coupé |  | tous les changements annoncés retrouvés ; d'accord dans dix-huit relevés, sans exception |
| E175 | 2 | 4/5 | mesuré | Marche arrière sélectionnée | premier octet : 32 en R (8192 sur deux octets), 0 sinon |  | en R seulement, sur deux relevés |
| F0D3 | 3 | 4/5 | mesuré | Temps absolu depuis la 1re mise sous tension, seconde lecture (min) | raw [min] |  | même horloge que 22015A ; +1 par minute en suivi direct ; le nom « Display_Temperature », repris d'une autre base, ne s'applique pas |
| F400 | 4 | 4/5 | source | PID OBD $00 : PIDs supportés 01-20 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F403 | 2 | 4/5 | source | PID OBD $03 : État du système carburant |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; constant, comme attendu sur une voiture électrique ; norme seule, non mesuré |
| F41F | 2 | 4/5 | mesuré | PID OBD $1F : Temps depuis le démarrage (s) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; un pas par seconde quand la voiture est prête |
| F420 | 4 | 4/5 | source | PID OBD $20 : PIDs supportés 21-40 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F440 | 4 | 4/5 | source | PID OBD $40 : PIDs supportés 41-60 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F451 | 1 | 4/5 | source | PID OBD $51 : Type d'énergie (8 = électrique) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; norme seule, non mesuré |
| F460 | 4 | 4/5 | source | PID OBD $60 : PIDs supportés 61-80 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F461 | 1 | 4/5 | source | PID OBD $61 : Couple demandé par le conducteur (%, raw-125) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; constant en roulage et dans toutes les positions du sélecteur : présent mais non alimenté ; norme seule, non mesuré |
| F465 | 2 | 4/5 | source | PID OBD $65 : Entrées/sorties auxiliaires |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; norme seule, non mesuré |
| F480 | 4 | 4/5 | source | PID OBD $80 : PIDs supportés 81-A0 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F4A0 | 4 | 4/5 | source | PID OBD $A0 : PIDs supportés A1-C0 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F4A4 | 4 | 4/5 | source | PID OBD $A4 : Rapport de transmission engagé |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; constant en roulage et dans toutes les positions du sélecteur : présent mais non alimenté ; norme seule, non mesuré |
| F4B2 | 1 | 4/5 | source | PID OBD $B2 : état de santé de la batterie de traction (%) | raw/2,55 [%] |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; alimenté, avec la même valeur que le PID $B2 du Mode 01 servi par le BMS ; constant dans tous les relevés ; norme seule, non mesuré |
| F4B3 | 19 | 4/5 | mesuré | PID OBD $B3 : puissance de charge réelle de la batterie haute tension (kW) | octets 2-3, non signés, /20 [kW] ; les autres champs ne sont connus que par la norme |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; puissance qui entre dans la batterie pendant une charge, contrôlée contre le BMS dans les deux types de charge ; nulle en roulant, régénération comprise |
| F4BE | 10 | 4/5 | source | PID OBD $BE : état de santé de la batterie haute tension, système et packs (%) | octet 1 : bits de prise en charge ; octet 2 le système, octet 3 le pack A, puis les autres packs, raw x 0,4 [%], 0xFF absent |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; constant dans tous les relevés ; norme seule, non mesuré |
| F4C0 | 4 | 4/5 | source | PID OBD $C0 : PIDs supportés C1-E0 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F4E0 | 4 | 4/5 | source | PID OBD $E0 : PIDs supportés E1-FF |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F802 | 17 | 4/5 | source | InfoType OBD $02 : VIN |  |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) ; identifie la voiture : ne jamais publier son contenu |
| F804 | 144 | 4/5 | source | InfoType OBD $04 : Identifiants de calibration (CALID) | 237D32290R |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) |
| F806 | 36 | 4/5 | source | InfoType OBD $06 : Numéros de vérification de calibration (CVN) |  |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) |
| F80A | 20 | 4/5 | source | InfoType OBD $0A : Nom du calculateur | PCM-PowertrainCtrl |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) ; un octet non imprimable suit PCM |
| F80F | 17 | 4/5 | source | InfoType OBD $0F : Numéro d'homologation |  |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) ; le contenu ressemble à une référence de pièce Renault ; nom donné par CanZE Zoe Ph2 et par le manuel d'un simulateur OBD, non vérifié dans la norme elle-même |
| F810 | 1 | 4/5 | source | InfoType OBD $10 : Identification du protocole | 1 OBD sur UDS, 2 OBD classique, selon le manuel d'un simulateur OBD |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) ; nom donné par CanZE Zoe Ph2 et par le manuel d'un simulateur OBD, non vérifié dans la norme elle-même |
| F81C | 24 | 4/5 | source | InfoType OBD $1C : données de recharge au réseau, énergie chargée (kWh) | 6 mots de 4 octets : mots 5 et 6 = énergie chargée récente et totale, raw/10 [kWh] ; mots 1 à 4, propres aux hybrides rechargeables, à zéro |  | égaux à 22305F et 223061 au kilowattheure près dans le balayage complet, une seule lecture ; nommé dans le manuel d'un simulateur OBD (Au Group Electronics, tableaux 2-7 et 4-13) avec les mêmes six mots, les deux derniers étant l'énergie du réseau entrée dans la batterie ; source seule, non mesuré |

## Probables (199)

| DID | Octets | Indice | Preuve | Signification | Décodage | Exemple | Remarques |
|---|---|---|---|---|---|---|---|
| 0118 | 4 | 4/5 | mesuré | Temps passé entre 1,6 et 60 km/h environ (conduite en ville), valeur récente | raw x 2 [s], deux bits de tête masqués |  | les deux seuils de vitesse mesurés sur route dans quatre relevés, environ 2 et 60 km/h ; le 1,6 km/h du nom est celui du texte californien ; même compte que le mot 5 de 22F819 dans le balayage complet ; même définition que la conduite en ville du texte californien sur les données d'usage (13 CCR 1962.5) ; la valeur récente est repartie de zéro une fois, pas le total 220119 |
| 0119 | 4 | 4/5 | mesuré | Temps passé entre 1,6 et 60 km/h environ (conduite en ville), total | raw x 2 [s], deux bits de tête masqués |  | avance avec 220118 ; même compte que le mot 6 de 22F819 dans le balayage complet |
| 011A | 4 | 4/5 | mesuré | Temps prête à rouler et à l'arrêt, valeur récente | raw x 2 [s], deux bits de tête masqués |  | même compte que le mot 3 de 22F819 dans le balayage complet ; la condition sur la pédale de la définition californienne de l'arrêt n'a pas été essayée |
| 011B | 4 | 4/5 | mesuré | Temps prête à rouler et à l'arrêt, total | raw x 2 [s], deux bits de tête masqués |  | avance avec 22011A ; même compte que le mot 4 de 22F819 dans le balayage complet |
| 011C | 4 | 4/5 | mesuré | Temps prête à rouler, valeur récente | raw x 2 [s], deux bits de tête masqués |  | avance d'un pas toutes les deux secondes, en roulant ou non, tant que la voiture est prête ; même compte que le mot 1 de 22F819, dans le balayage complet et en direct |
| 011D | 4 | 4/5 | mesuré | Temps prête à rouler, total | raw x 2 [s], deux bits de tête masqués |  | avance avec 22011C ; même compte que le mot 2 de 22F819 dans le balayage complet |
| 015C | 2 | 4/5 | mesuré | Pression atmosphérique, tension brute du capteur | raw |  | proportionnel à la pression 22038E dans neuf relevés |
| 016F | 4 | 4/5 | mesuré | Compteur des réveils après un sommeil complet de la voiture | raw |  | n'avance que dans les intervalles où les compteurs d'éveil (220430, 22318A, 22318B) perdent du temps ; ce n'est pas un compteur de charges |
| 0186 | 1 | 4/5 | mesuré | Conditionnement d'air en marche, ou voiture pas prête | 6 quand le conditionnement d'air est en marche ou que la voiture n'est pas prête, 1 voiture prête et conditionnement arrêté |  | suit les actions annoncées sur la climatisation et le chauffage ; même valeur pour l'air froid et l'air chaud ; ce n'est pas un indicateur du seul conditionnement d'air, puisqu'il lit aussi 6 voiture coupée |
| 018F | 1 | 4/5 | mesuré | Conditionnement d'air en marche, ou voiture pas prête, seconde lecture | 6 quand le conditionnement d'air est en marche ou que la voiture n'est pas prête, 1 voiture prête et conditionnement arrêté (2 en passant) ; 7 parfois à la place de 6 |  | même comportement que 220186 ; ce n'est pas un indicateur du seul conditionnement d'air ; 7 lu dans cinq relevés : en passant, voiture prête, dans deux d'entre eux, d'une charge alternative jusqu'à la fin du relevé, prise débranchée, dans le troisième, et après une charge alternative, prise débranchée, dans deux relevés du même matin ; raison non trouvée |
| 01C7 | 40 | 4/5 | mesuré | Historique des 10 dernières charges : la voiture a roulé depuis la charge précédente | 10 x 4 octets, la plus récente en premier, int32 + 600000 : 1 oui, 0 non |  | la table se décale d'une case à chaque charge ; d'accord avec toutes les charges connues par les relevés ; écrite au début de la charge |
| 01D3 | 40 | 4/5 | mesuré | Historique des 10 dernières charges : kilométrage (km) | 10 x 4 octets, la plus récente en premier, raw-0xFF800000 [km] |  | même grandeur que 22306E avec un autre décalage ; à moins d'un kilomètre de l'odomètre aux charges connues ; historique de la voiture : ne pas publier son contenu |
| 01D5 | 10 | 4/5 | mesuré | Historique des 10 dernières charges : charge utilisateur au début (%) | 10 x 1 octet, la plus récente en premier, raw/2,55 [%] |  | écrite dès le début de la charge ; même grandeur que 223065, plus fine |
| 01D7 | 10 | 4/5 | mesuré | Historique des 10 dernières charges : charge utilisateur à la fin (%) | 10 x 1 octet, la plus récente en premier, raw/2,55 [%] |  | écrite à la fin de la charge ; même grandeur que 22306D, plus fine |
| 01DB | 40 | 4/5 | mesuré | Historique des 10 dernières charges : kilométrage au début de la charge (km) | 10 x 4 octets, la plus récente en premier, (raw-0xFFFF0001)/10 [km], modulo 2^32 (retour à zéro supposé) |  | écrite au début de la charge ; à moins d'un demi-kilomètre de l'odomètre pour quatre charges vues dans les relevés ; même grandeur que 2201D3, plus fine ; certaines entrées lisent à la place zéro ou une valeur proche, la plus récente comprise, pour une raison non trouvée (vu après une charge interrompue) : 2201D3 est plus sûr ; historique de la voiture : ne pas publier son contenu |
| 01F5 | 2 | 4/5 | mesuré | Position de la pédale d'accélérateur (%) | raw/10 [%], 0 pied levé |  | fonction linéaire de la piste 2 de la pédale (2201EC) après une petite zone morte, dans trois relevés ; échelle tirée de 2202A8, fin de course non lue |
| 0262 | 4 | 4/5 | mesuré | Prête à rouler | quatre octets à 0xFF quand la voiture n'est pas prête, à 0 quand elle l'est |  | aucune exception dans dix relevés ; peut être une grandeur de 4 octets invalide hors de l'état prête |
| 026C | 2 | 4/5 | mesuré | Couple du moteur, autre lecture (Nm) | (raw - 20000)/10 [Nm] |  | suit le couple réel 2202A3 à la même échelle ; contrôlé dans quatre relevés de route, zéro à l'arrêt |
| 026D | 1 | 4/5 | mesuré | Compresseur de climatisation arrêté | 1 arrêté, 0 en marche |  | d'accord avec la puissance du compresseur 2231B3, nulle ou non, à chaque lecture de neuf relevés ; ses bascules toutes les une à trois minutes sont les cycles du compresseur |
| 029D | 2 | 4/5 | mesuré | Pédale d'accélérateur, suit la piste 1 | raw |  | croît avec 2201EB dans trois relevés de route |
| 029E | 2 | 4/5 | mesuré | Pédale d'accélérateur, suit la piste 1, seconde lecture | raw |  | presque égal à 22029D dans trois relevés de route |
| 029F | 1 | 4/5 | mesuré | Demande du conducteur à l'accélérateur (%) | brut, 0 au repos à 100 en fin de course |  | nulle pied levé et croissante avec la position de pédale 22F449 dans tous les relevés de route ; croît plus vite que la course à mi-pédale, donc sans doute prise après la cartographie ; la loi de la pédale propre à chaque mode n'est pas établie |
| 02BD | 2 | 4/5 | mesuré | Température extérieure (°C) | raw x 265/65535 - 60 [°C] |  | même grandeur que 22F446, qui en est l'arrondi, dans six relevés ; avance par quart de degré |
| 02C5 | 1 | 4/5 | mesuré | Régulateur ou limiteur de vitesse sélectionné, contact mis | 1 sélectionné, 0 sinon |  | égal au bit 0 de 22032F à chaque lecture de quatre relevés ; publié d'abord comme « contact mis », ce qui est faux : il lit 0 pendant une longue partie de route sans aucune des deux fonctions ; définition à préciser : sur un trajet il lit 1 alors que 220338 et 2202C6 lisent 0, voir 22032F |
| 0323 | 2 | 4/5 | mesuré | Puissance de régénération maximale admise, copie de la valeur du BMS (kW) | raw/100 [kW], par pas de 0,25 kW |  | copie de DADB 22900E, dont le rôle et l'unité viennent de la seule source ; la régénération est restée bien en dessous dans les relevés, rien ne montre donc qu'elle limite |
| 032A | 2 | 4/5 | mesuré | Courant de traction, estimé (A) | int16/10 [A], positif en traction, nul sans couple |  | à quelques pour cent du courant de la batterie moins le convertisseur 14 V et le compresseur de climatisation, donc une partie des pertes est laissée de côté ; une puissance par pas de 35 W environ n'est pas exclue |
| 032D | 1 | 4/5 | mesuré | Superviseur endormi | 4 endormi, 0 éveillé ou prêt |  | suit l'état d'éveil 22012C dans dix relevés, voiture coupée, en charge ou non ; la première lecture « propre à la charge alternative » est retirée |
| 032E | 1 | 4/5 | mesuré | Superviseur endormi | 8 endormi, 0 éveillé ou prêt |  | suit l'état d'éveil 22012C dans dix relevés, voiture coupée, en charge ou non ; la première lecture « propre à la charge alternative » est retirée |
| 039F | 2 | 4/5 | mesuré | Compteur des réveils après un sommeil complet de la voiture, 2 octets | raw |  | avance dans les mêmes intervalles que 22016F, avec un pas de plus dans une nuit ; ce n'est pas un compteur de charges |
| 03E2 | 1 | 4/5 | mesuré | Superviseur endormi | 1 endormi, 0 éveillé ou prêt |  | suit l'état d'éveil 22012C dans dix relevés, voiture coupée, en charge ou non ; la première lecture « propre à la charge alternative » est retirée |
| 03E3 | 1 | 4/5 | mesuré | Superviseur endormi | 1 endormi, 0 éveillé ou prêt |  | suit l'état d'éveil 22012C dans dix relevés, voiture coupée, en charge ou non ; la première lecture « propre à la charge alternative » est retirée |
| 03E4 | 1 | 4/5 | mesuré | Superviseur endormi | 1 endormi, 0 éveillé ou prêt |  | suit l'état d'éveil 22012C dans dix relevés, voiture coupée, en charge ou non ; la première lecture « propre à la charge alternative » est retirée |
| 03E7 | 1 | 4/5 | mesuré | Superviseur endormi | 1 endormi, 0 éveillé ou prêt |  | suit l'état d'éveil 22012C dans dix relevés, voiture coupée, en charge ou non ; la première lecture « propre à la charge alternative » est retirée |
| 03FA | 1 | 4/5 | mesuré | Superviseur endormi | 1 endormi, 0 éveillé ou prêt |  | suit l'état d'éveil 22012C dans dix relevés, voiture coupée, en charge ou non ; la première lecture « propre à la charge alternative » est retirée |
| 0401 | 1 | 4/5 | mesuré | Conditionnement d'air en marche (froid ou chaud) | 40 en marche, 10 arrêté |  | suit les actions annoncées sur la climatisation et le chauffage ; même valeur pour l'air froid et l'air chaud ; deux retombées brèves sans action annoncée ; l'organe qu'il reflète n'est pas établi |
| 0408 | 1 | 4/5 | mesuré | Superviseur endormi | 1 endormi, 0 éveillé ou prêt |  | suit l'état d'éveil 22012C dans dix relevés, voiture coupée, en charge ou non ; la première lecture « propre à la charge alternative » est retirée |
| 0432 | 4 | 4/5 | mesuré | Temps passé en traction (s) | raw-0x80000000 [s] |  | un pas par seconde au plus, et seulement quand le moteur tire ; ce n'est pas une énergie ; zéro supposé égal à celui de 220430 : le total reste sous le temps prête à rouler 22011D |
| 045F | 2 | 4/5 | mesuré | Durée d'éveil cumulée, en heures entières (h) | raw [h] |  | suit 220430 dans neuf relevés |
| 304B | 1 | 4/5 | mesuré | Charge demandée | 1 prise branchée tant qu'une charge est attendue ou active (programmateur, alternative, rapide), et en alternatif jusqu'au débranchement une fois la charge finie ; 0 sinon, y compris charge rapide finie prise encore branchée |  | une seule valeur par phase dans tous les relevés de charge ; pour détecter une charge en cours, prendre 223050 |
| 304C | 1 | 4/5 | mesuré | Température d'une sonde de la prise de charge alternative (°C) | raw-40 [°C] |  | suit 22501E et 22501F à un degré près dans huit relevés ; les trois s'écartent des sondes de la prise rapide (225025 à 225027) pendant une charge |
| 3053 | 1 | 4/5 | mesuré | Charge alternative active | 3 pendant une charge alternative active, 0 sinon, y compris en attente du programmateur et en charge rapide |  | une seule valeur par phase dans tous les relevés de charge |
| 3054 | 1 | 4/5 | mesuré | Charge alternative active, autre codage | 7 pendant une charge alternative active, 11 sinon, y compris en attente du programmateur et en charge rapide |  | une seule valeur par phase dans tous les relevés de charge |
| 3058 | 1 | 4/5 | mesuré | Trappe de charge ouverte | 1 de l'ouverture de la trappe à sa fermeture, prise branchée ou non, 0 trappe fermée |  | se lève avec la trappe seule, avant toute prise ; ce n'est pas une charge en cours, comme publié d'abord |
| 305C | 1 | 4/5 | mesuré | Charge alternative active, autre codage | 1 pendant une charge alternative active, 4 sinon, y compris en attente du programmateur et en charge rapide |  | une seule valeur par phase dans tous les relevés de charge |
| 305D | 1 | 4/5 | mesuré | Charge alternative active, autre codage | 1 pendant une charge alternative active, 4 sinon, y compris en attente du programmateur et en charge rapide |  | une seule valeur par phase dans tous les relevés de charge |
| 3063 | 40 | 4/5 | mesuré | Historique des 10 dernières charges : heure de début (min) | 10 x 4 octets, la plus récente en premier, raw [min], sur l'horloge de 22F0D3 (brut) et de 22015A (une fois décodé) |  | écrite à la fin de la charge ; même origine que 223070 ; ancienneté de la charge = 22F0D3 moins cette valeur, en minutes ; historique de la voiture : ne pas publier son contenu |
| 3064 | 20 | 4/5 | mesuré | Historique des 10 dernières charges : durée (min) | 10 x 2 octets, la plus récente en premier, raw [min] |  | écrite à la fin de la charge ; égale à 223070 moins 223063 |
| 3065 | 10 | 4/5 | mesuré | Historique des 10 dernières charges : charge utilisateur au début (%) | 10 x 1 octet, la plus récente en premier, raw [%] |  | écrite à la fin de la charge ; 2201D5 porte la même grandeur, plus fine et écrite plus tôt |
| 3068 | 10 | 4/5 | mesuré | Historique des 10 dernières charges : sonde de batterie la plus chaude au début (°C) | 10 x 1 octet, la plus récente en premier, raw-40 [°C] |  | écrite à la fin de la charge ; la température moyenne a été essayée et ne convient pas |
| 3069 | 10 | 4/5 | mesuré | Historique des 10 dernières charges : température la plus haute de la prise utilisée (°C) | 10 x 1 octet, la plus récente en premier, raw-40 [°C] |  | écrite à la fin de la charge ; la plus haute de 225025 à 225027 en charge rapide, de 22304C, 22501E et 22501F en charge alternative |
| 306B | 20 | 4/5 | mesuré | Historique des 10 dernières charges : puissance maximale disponible (kW) | 10 x 2 octets, la plus récente en premier, raw [kW] |  | écrite à la fin de la charge ; plus haute valeur de 22502D pendant la charge : ce que la borne offre, pas ce que la voiture prend |
| 306C | 20 | 4/5 | mesuré | Historique des 10 dernières charges : puissance disponible moyenne (kW) | 10 x 2 octets, la plus récente en premier, raw [kW] |  | écrite à la fin de la charge ; moyenne de 22502D, pas la puissance fournie en moyenne, plus basse en charge rapide |
| 306D | 10 | 4/5 | mesuré | Historique des 10 dernières charges : charge utilisateur à la fin (%) | 10 x 1 octet, la plus récente en premier, raw [%] |  | écrite à la fin de la charge ; 2201D7 porte la même grandeur, plus fine |
| 306E | 40 | 4/5 | mesuré | Historique des 10 dernières charges : kilométrage (km) | 10 x 4 octets, la plus récente en premier, raw-0x80000000 [km] |  | écrite à la fin de la charge ; 2201D3 porte la même grandeur avec un autre décalage ; historique de la voiture : ne pas publier son contenu |
| 3070 | 40 | 4/5 | mesuré | Historique des 10 dernières charges : heure de fin (min) | 10 x 4 octets, la plus récente en premier, raw [min], sur l'horloge de 22F0D3 (brut) et de 22015A (une fois décodé) |  | écrite à la fin de la charge ; même origine que 223063 ; ancienneté de la charge = 22F0D3 moins cette valeur, en minutes ; historique de la voiture : ne pas publier son contenu |
| 3072 | 1 | 4/5 | mesuré | Conditionnement d'air en marche (froid ou chaud) | 245 en marche, 25 arrêté, 242 autre état de marche non identifié |  | suit les actions annoncées sur la climatisation et le chauffage, avec 220401 et 22E157 ; même valeur pour l'air froid et l'air chaud ; 242 se lit entre autres au début des charges rapides : une demande du circuit thermique sans climatisation de l'habitacle ? (hypothèse) |
| 3075 | 2 | 4/5 | mesuré | Charge demandée (premier octet) | premier octet : 170 quand une charge est demandée (22304B à 1), 0 sinon ; second octet non décodé |  | une seule valeur par phase dans tous les relevés de charge |
| 3076 | 1 | 4/5 | mesuré | Charge demandée, seconde lecture | 1 prise branchée tant qu'une charge est attendue ou active, 0 sinon |  | même valeur que 22304B dans les relevés de charge qui lisent les deux ; non lu dans le relevé de la fin d'une charge alternative, où 22304B reste à 1 jusqu'au débranchement |
| 3082 | 1 | 4/5 | mesuré | Prise branchée sans charge active | 1 en attente du programmateur ou charge rapide finie prise encore branchée, 0 sinon |  | une seule valeur par phase dans tous les relevés de charge |
| 3083 | 1 | 4/5 | mesuré | Prise branchée, quel que soit son type | 1 branchée, 0 sinon |  | reste à 1 après l'arrêt du courant, jusqu'au retrait du connecteur ; 0 trappe ouverte sans prise ; ce n'est pas une charge en cours |
| 3087 | 1 | 4/5 | mesuré | Charge alternative active | 1 pendant une charge alternative active, 0 sinon, y compris en attente et en charge rapide |  | une seule valeur par phase dans tous les relevés de charge ; la première lecture comme un état contact coupé est écartée |
| 3089 | 1 | 4/5 | mesuré | Prise branchée, quel que soit son type, seconde lecture | 1 branchée, 0 sinon |  | même valeur que 223083 dans tous les relevés de charge ; ce n'est pas une charge en cours |
| 308A | 1 | 4/5 | mesuré | Prise branchée sans charge active, seconde lecture | 1 en attente du programmateur ou charge rapide finie prise encore branchée, 0 sinon |  | comme 223082 ; lu aussi à 1 un instant au début d'une charge rapide |
| 308C | 1 | 4/5 | mesuré | 2210D4 divisé par 100 (rôle non établi) | raw |  | mêmes paliers que 2210D4 dans dix relevés |
| 30A2 | 1 | 4/5 | mesuré | Avancement de la charge | 0 hors session, 1 en attente du programmateur, 3 charge active avec courant, 2 charge finie prise encore branchée, 6 trappe ouverte avant que la prise soit vue |  | une seule valeur par phase de la charge dans tous les relevés de charge ; 2 lu aussi en alternatif, batterie à la limite de charge réglée et batterie pleine, jusqu'au débranchement ; 6 lu une fois dans chacun de deux relevés, seules lectures faites trappe ouverte (223058) et prise pas encore vue (22305A) : état de la trappe ouverte, ou détection de la prise ? (hypothèse) |
| 30A3 | 1 | 4/5 | mesuré | Charge alternative active, autre codage | 4 pendant une charge alternative active, 0 sinon, y compris en attente du programmateur et en charge rapide |  | une seule valeur par phase dans tous les relevés de charge |
| 30A4 | 1 | 4/5 | mesuré | Portes verrouillées récemment, pas l'état des serrures | passe à 1 quand les portes se verrouillent, revient à 0 environ deux minutes plus tard, portes toujours verrouillées ; reste à 1 pendant les charges |  | suit les verrouillages annoncés dans deux relevés et le verrouillage automatique au départ ; 0 ne veut pas dire déverrouillé |
| 30B1 | 4 | 4/5 | mesuré | Puissance mécanique du moteur (W) | int32 [W], 100 au repos |  | égale au couple 22308F fois le régime (22019D) dans cinq relevés, à quelques pour cent près ; avec le couple 2202A3, l'accord n'est pas établi (jusqu'à 20 % d'écart environ) |
| 30B7 | 2 | 4/5 | mesuré | Puissance électrique du circuit thermique (W) | raw x 0,24 [W] |  | compresseur et chauffage de la batterie ensemble ; suit la puissance du compresseur 2231B3 et la cadence du chauffage dans neuf relevés |
| 30BC | 1 | 4/5 | mesuré | 2210D4 divisé par 100, seconde lecture (rôle non établi) | raw |  | mêmes paliers que 2210D4 dans dix relevés |
| 30C4 | 10 | 4/5 | mesuré | Historique des 10 dernières charges : type | 10 x 1 octet, la plus récente en premier : 1 alternative, 2 rapide, 0 quand la voiture alimente un appareil (V2L) |  | écrite à la fin de la charge ; d'accord avec toutes les charges connues par les relevés |
| 30D3 | 2 | 4/5 | mesuré | Compteur des charges de plus de cinq minutes | raw |  | un pas environ cinq minutes après le début d'une charge, alternative ou rapide ; ce n'est pas un nombre de cellules, comme supposé d'abord |
| 30EE | 1 | 4/5 | mesuré | 22E111 divisé par 100 (rôle non établi) | raw |  | arrondi, contrôlé sur quatre paliers ; la première lecture comme « pas prête à rouler » est retirée |
| 3185 | 1 | 4/5 | mesuré | Mode de la chaîne de traction | 0 ni prête ni en charge, 1 charge rapide active, 2 charge alternative active, 4 prête à rouler |  | une seule valeur par phase dans tous les relevés ; 0 en attente du programmateur, et une fois une charge alternative finie, prise encore branchée ; comme 223050, encore à sa valeur de charge (2) dans un balayage statique, batterie à sa limite |
| 31D3 | 4 | 4/5 | mesuré | Énergie prise par le compresseur de climatisation (J) | raw-0x80000000 [J], compteur cumulé |  | sa cadence est la puissance du compresseur 2231B3 dans huit relevés ; zéro supposé, par analogie avec le compteur de durée d'éveil 220430 |
| 31D6 | 4 | 4/5 | mesuré | Énergie prise par le chauffage de la batterie (J) | raw-0x80000000 [J], compteur cumulé |  | n'avance que pendant le chauffage du liquide de la batterie : avant et au début des charges rapides ; ce n'est pas un compteur de charge, comme publié d'abord ; zéro supposé, par analogie avec le compteur de durée d'éveil 220430 |
| 31EC | 1 | 4/5 | mesuré | Prise rapide branchée | 2 tant qu'une prise rapide est branchée, en charge ou non, 0 sinon |  | une seule valeur par phase dans tous les relevés de charge |
| 5005 | 20 | 4/5 | mesuré | Historique des 10 dernières charges : puissance moyenne fournie par la borne ou le secteur (kW) | 10 x 2 octets, la plus récente en premier, raw [kW] |  | écrite à la fin de la charge |
| 5006 | 20 | 4/5 | mesuré | Historique des 10 dernières charges : puissance moyenne admise par la batterie (kW) | 10 x 2 octets, la plus récente en premier, raw [kW] |  | écrite à la fin de la charge ; moyenne de la limite du BMS DADB 229018 |
| 5009 | 20 | 4/5 | mesuré | Historique des 10 dernières charges : durée de charge estimée au départ (min) | 10 x 2 octets, la plus récente en premier, raw [min] |  | écrite dès le début de la charge, non mise à jour pendant ; seul champ trouvé qui porte le temps restant annoncé au conducteur : égal à lui au départ d'une charge ; ce temps allait jusqu'aux 100 % du tableau de bord, pas jusqu'à la fin du courant (une charge) |
| 501A | 1 | 4/5 | mesuré | Phase de la charge rapide, autre codage | 6 pendant une charge rapide active, 9 charge finie prise encore branchée, 0 sinon ; 2 lu brièvement autour du branchement d'une prise rapide, sens non établi |  | valeur 9 lue à la fin de deux charges |
| 501B | 1 | 4/5 | mesuré | Prise rapide branchée, autre codage | 2 tant qu'une prise rapide est branchée, en charge ou non, 1 sinon |  | une seule valeur par phase dans tous les relevés de charge |
| 501E | 1 | 4/5 | mesuré | Température d'une sonde de la prise de charge alternative, deuxième sonde (°C) | raw-40 [°C] |  | suit 22501F à un degré près dans neuf relevés, et 22304C dans les huit qui le lisent ; les trois s'écartent des sondes de la prise rapide pendant une charge |
| 501F | 1 | 4/5 | mesuré | Température d'une sonde de la prise de charge alternative, troisième sonde (°C) | raw-40 [°C] |  | suit 22501E à un degré près dans neuf relevés, et 22304C dans les huit qui le lisent ; les trois s'écartent des sondes de la prise rapide pendant une charge |
| 5025 | 1 | 4/5 | mesuré | Température d'une sonde de la prise de charge rapide (°C) | raw-40 [°C] |  | monte pendant une charge rapide, avec 225026 et 225027, dans neuf relevés |
| 5026 | 1 | 4/5 | mesuré | Température d'une sonde de la prise de charge rapide, deuxième sonde (°C) | raw-40 [°C] |  | monte pendant une charge rapide, avec 225025 et 225027, dans neuf relevés |
| 5027 | 1 | 4/5 | mesuré | Température d'une sonde de la prise de charge rapide, troisième sonde (°C) | raw-40 [°C] |  | monte pendant une charge rapide, avec 225025 et 225026, dans neuf relevés |
| 5028 | 2 | 4/5 | mesuré | Limite de courant de la charge rapide (A) | raw [A] ; 0 en charge alternative |  | égale à la puissance 22502D divisée par la tension du pack 2202C1, dans deux relevés ; garde sa dernière valeur un moment après le débranchement ; le rôle de limite est une supposition |
| 502D | 2 | 4/5 | mesuré | Puissance disponible pour la charge (kW) | raw/20 [kW] |  | en charge alternative : courant annoncé par le signal pilote fois tension du secteur ; prise rapide branchée : suit la limite 225029, au même niveau ou un peu en dessous ; revient à 0 au débranchement ; ce n'est pas un courant, comme publié d'abord |
| E108 | 2 | 4/5 | mesuré | Pression atmosphérique, seconde lecture brute | raw |  | proportionnel à la pression 22038E dans neuf relevés |
| E10D | 2 | 4/5 | mesuré | Même grandeur à paliers que 2210D4, à deux unités près (rôle non établi) | raw |  | mêmes paliers que 2210D4 dans dix relevés |
| E10F | 2 | 4/5 | mesuré | État du contact, retardé | second octet : 16 contact mis, 18 à partir de 30 s environ après la coupure du contact, retour à 16 à la remise du contact |  | les coupures du contact de quelques secondes ne le changent pas ; vu dans trois relevés ; 16 aussi après certains sommeils, contact coupé et pas remis depuis : dans un relevé il est passé à 18 en une minute environ sans nouvelle coupure, dans deux relevés du même matin il est resté à 16 pendant plus de six minutes ; après les sommeils de deux relevés de charge il est resté à 18 ; raison non établie |
| E11B | 2 | 4/5 | mesuré | Pression du fluide frigorigène, tension brute d'un capteur | raw |  | monte quand le compresseur de climatisation tourne (2231B3), niveau bas et stable circuit au repos, dans neuf relevés |
| E138 | 1 | 4/5 | mesuré | État du contact, retardé, autre codage | 5 contact mis, 6 à partir de 30 s environ après la coupure du contact, retour à 5 à la remise du contact |  | change en même temps que 22E10F, dans trois relevés ; comme lui, 5 aussi après certains sommeils, contact coupé et pas remis depuis : voir 22E10F |
| E13B | 4 | 4/5 | mesuré | Minuterie (s) | raw [s], origine inconnue |  | un pas par seconde quand la voiture est prête, dans trois relevés ; ce qui la fait repartir n'est pas connu |
| E13C | 4 | 4/5 | mesuré | Minuterie, seconde lecture (s) | raw [s], origine inconnue |  | un pas par seconde quand la voiture est prête, dans trois relevés ; ce qui la fait repartir n'est pas connu |
| E13D | 2 | 4/5 | mesuré | Tension brute d'une sonde de température de la prise de charge alternative | raw, baisse quand la prise chauffe |  | varie avec les températures des sondes 22304C, 22501E et 22501F dans neuf relevés ; quelques lectures isolées aberrantes |
| E13E | 2 | 4/5 | mesuré | Tension brute d'une sonde de température de la prise de charge alternative, deuxième sonde | raw, baisse quand la prise chauffe |  | varie avec les températures des sondes 22304C, 22501E et 22501F dans neuf relevés |
| E13F | 2 | 4/5 | mesuré | Tension brute d'une sonde de température de la prise de charge alternative, troisième sonde | raw, baisse quand la prise chauffe |  | varie avec les températures des sondes 22304C, 22501E et 22501F dans neuf relevés |
| E140 | 2 | 4/5 | mesuré | Tension brute d'une sonde de température de la prise de charge alternative, quatrième lecture | raw, baisse quand la prise chauffe |  | varie avec les températures des sondes 22304C, 22501E et 22501F dans neuf relevés |
| E141 | 4 | 4/5 | mesuré | Charge demandée (troisième octet) | troisième octet : 78 quand une charge est demandée (22304B à 1), 0 sinon ; autres octets non décodés |  | d'accord avec 22304B à chaque lecture de neuf relevés |
| E142 | 2 | 4/5 | mesuré | Phase de la charge (premier octet) | premier octet : 14 hors charge (13 par moments), 48 en attente du programmateur, 54 charge alternative active, 53 charge rapide active ; les deux octets forment un seul nombre qui varie par petits pas |  | 53 et 54 stables pendant toutes les charges relevées ; 48 se lit aussi juste avant le début d'une charge rapide, et en alternatif avec 223050 à 1, batterie à sa limite (balayage complet) : il ne prouve pas l'attente du programmateur ; 45 lu une fois juste avant une charge alternative |
| E143 | 2 | 4/5 | mesuré | Tension brute d'une sonde de température de la prise de charge rapide | raw, baisse quand la prise chauffe |  | varie avec les températures des sondes 225025, 225026 et 225027 dans neuf relevés |
| E144 | 2 | 4/5 | mesuré | Tension brute d'une sonde de température de la prise de charge rapide, deuxième sonde | raw, baisse quand la prise chauffe |  | varie avec les températures des sondes 225025, 225026 et 225027 dans neuf relevés |
| E145 | 2 | 4/5 | mesuré | Phase de la charge, autre codage (premier octet) | premier octet : 45 ou 46, parfois 43, 44 ou 47, sans courant de charge notable (hors charge, en attente, charge finie), 51 ou 52 charge alternative active, 26 charge rapide active (24 juste avant le début de l'une d'elles) ; les deux octets forment un seul nombre qui varie par petits pas, d'où les valeurs voisines |  | les groupes de valeurs restent distincts dans tous les relevés de charge, mais le premier octet passe d'une valeur voisine à l'autre dans une même phase ; 46 se lit aussi en alternatif, batterie à sa limite (balayage complet) : suit sans doute le courant plutôt que l'état |
| E146 | 2 | 4/5 | mesuré | Trappe de charge ouverte (premier octet) | premier octet : 32 trappe ouverte, prise branchée ou non, 0 sinon |  | suit 223058 dans tous les relevés de charge |
| E147 | 2 | 4/5 | mesuré | Trappe de charge ouverte, autre codage | 10000 trappe ouverte, prise branchée ou non, 0 sinon |  | suit 223058 dans tous les relevés de charge ; une commande à 100,00 % ? (hypothèse sur l'unité) |
| E14A | 1 | 4/5 | mesuré | Aucune prise branchée | 1 sans prise, trappe ouverte ou non, 0 prise branchée, alternative ou rapide |  | inverse de 223083 dans tous les relevés de charge |
| E157 | 2 | 4/5 | mesuré | Conditionnement d'air en marche (froid ou chaud) | 9599 en marche, 999 arrêté, 9499 quand 223072 lit 242 (autre état de marche non identifié) |  | suit les actions annoncées sur la climatisation et le chauffage, avec 220401 et 223072 ; quelques paliers fixes, les mêmes pour l'air froid et l'air chaud : ce n'est pas une puissance mesurée |
| E177 | 1 | 4/5 | mesuré | Trappe de charge ouverte, seconde lecture | 1 trappe ouverte ou prise branchée, 0 trappe fermée |  | même valeur que 223058 ; s'est levé avant lui dans une charge alternative ; ce n'est pas une charge en cours |
| E17A | 2 | 4/5 | mesuré | Superviseur endormi (premier octet) | premier octet : 55 endormi, 29 éveillé ou prêt ; second octet non décodé |  | suit l'état d'éveil 22012C dans dix relevés |
| E17B | 2 | 4/5 | mesuré | Superviseur endormi (premier octet), seconde lecture | premier octet : 55 endormi, 29 éveillé ou prêt ; second octet non décodé |  | suit l'état d'éveil 22012C dans dix relevés |
| E17D | 2 | 4/5 | mesuré | Superviseur endormi (premier octet), troisième lecture | premier octet : 55 endormi, 29 éveillé ou prêt ; second octet non décodé |  | suit l'état d'éveil 22012C dans dix relevés |
| E17E | 2 | 4/5 | mesuré | Superviseur endormi (premier octet), autre codage | premier octet : 55 endormi, 56 éveillé ou prêt ; second octet non décodé |  | suit l'état d'éveil 22012C dans dix relevés |
| E185 | 2 | 4/5 | mesuré | Prise branchée, et son type (premier octet) | premier octet : 97 aucune prise, 64 prise alternative, 78 ou 79 prise rapide ; second octet non décodé |  | stable dans chaque phase de tous les relevés de charge |
| F010 | 16 | 4/5 | source | Fingerprint (empreinte de programmation) |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) ; peut contenir une partie d'un numéro de série : ne pas publier son contenu |
| F011 | 10 | 4/5 | source | IndexSrvData (nom de la base diag du calculateur) | RBOSCHEVC3 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F012 | 10 | 4/5 | source | Numéro de logiciel constructeur (Ref C) | 237D32290R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F0D1 | 1 | 4/5 | source | Nombre de cycles (compteur lié aux défauts) |  |  | DID commun aux calculateurs Renault (nom CanZE Zoe Ph2) ; un compteur, pas une donnée d'identification ; source seule, non mesuré |
| F1A0 | 1 | 4/5 | source | diagnosticVersion (version de diagnostic) | 21 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A1 | 10 | 4/5 | source | Référence pièce (variante Nissan) | 237D40976R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A2 | 10 | 4/5 | source | Référence du fichier de configuration | 237D32101R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F819 | 24 | 4/5 | mesuré | InfoType $19 : durées d'usage (s) | 6 mots de 4 octets, raw [s] : temps prête à rouler (récent, total), temps prête à l'arrêt (récent, total), temps de conduite en ville (récent, total) |  | premier mot contrôlé en direct contre 22011C ; mots 2 à 6 égaux à 22011D, 22011A, 22011B, 220118 et 220119 dans le balayage complet, une seule lecture ; même liste que le texte californien sur les données d'usage (13 CCR 1962.5) ; aucune source lue ne nomme cet InfoType |
| 0189 | 2 | 3/5 | mesuré | Pression du fluide frigorigène, calculée (unité non établie) | raw |  | varie avec la valeur brute du capteur 22E11B dans neuf relevés |
| 0197 | 2 | 3/5 | mesuré | Seconde limite de couple, plus haute que le couple publié du moteur (nature non établie) | (raw - 10240)/10 [Nm] ? |  | plate à bas régime, puis décroissante ; même courbe que 220198 à une autre échelle ; 10240 quand la voiture n'est pas prête ; ce n'est pas la limite de décharge du BMS (DADB 22900F) recopiée |
| 0198 | 2 | 3/5 | mesuré | Seconde limite de couple, autre échelle (nature non établie) | (raw - 32768)/32 [Nm] ? |  | même grandeur que 220197 dans trois relevés |
| 019F | 2 | 3/5 | mesuré | Couple du moteur, autre lecture ? (Nm) | (raw - 10240)/10 [Nm] ? |  | grandeur signée centrée sur 10240 qui croît avec l'accélération longitudinale ; suit le couple réel 2202A3 de moins près que 22026C et 22308F : non tranché |
| 01A3 | 1 | 3/5 | mesuré | Grandeur liée à la température de l'électronique de puissance (nature non établie) | raw |  | varie dans le même sens que 220259 dans onze relevés ; une consigne de refroidissement ? (hypothèse) |
| 01BF | 2 | 3/5 | mesuré | Troisième limite de couple, plus basse que le couple publié du moteur (nature non établie) | (raw - 32768)/32 [Nm] ? |  | plate à bas régime, puis décroissante ; la même dans tous les modes de conduite et à tous les niveaux de régénération ; le couple réel 2202A3 peut la dépasser : ce n'est pas un plafond du couple de traction instantané |
| 01CE | 20 | 3/5 | mesuré | Historique des 10 dernières charges : énergie récupérée au freinage depuis la charge précédente (kWh) | 10 x 2 octets, la plus récente en premier, (5100 - raw) x 0,05 [kWh] |  | écrite au début de la charge ; signe et ordre de grandeur contrôlés contre la puissance du moteur intégrée entre deux charges, pas connu à 10 % près seulement |
| 01D0 | 20 | 3/5 | mesuré | Historique des 10 dernières charges : énergie dépensée en traction depuis la charge précédente (kWh) | 10 x 2 octets, la plus récente en premier, (raw - 5100) x 0,05 [kWh] |  | écrite au début de la charge ; signe et ordre de grandeur contrôlés contre la puissance du moteur intégrée entre deux charges, pas connu à 10 % près seulement |
| 01DD | 2 | 3/5 | mesuré | Troisième limite de couple, seconde lecture (nature non établie) | (raw - 32768)/32 [Nm] ? |  | même valeur que 2201BF ; ce n'est pas la limite de régénération du BMS (DADB 22900E) recopiée |
| 025D | 4 | 3/5 | mesuré | Change en même temps que 22E111 (codage non établi) | raw |  | simultanéité contrôlée dans huit relevés ; les quatre octets ne sont pas décodés |
| 0292 | 1 | 3/5 | mesuré | Indicateur de 0 à 100 lié à 2202C8 (nature non établie) | raw |  | varie dans le même sens que 2202C8 dans dix relevés ; chute avec lui aux fortes accélérations |
| 02A1 | 2 | 3/5 | mesuré | Couple demandé par l'accélérateur (Nm) | (raw - 20000)/10 [Nm] |  | suit 223066 en roulage, dans un relevé de route, pas le couple réel (2202A3) ; à ignorer à l'arrêt, où il peut garder une valeur ancienne |
| 02A2 | 2 | 3/5 | mesuré | Grandeur liée au freinage (nature et unité non établies) | raw, second octet |  | croît avec la pression lue sur le calculateur de frein (DA2D 224B0E), sur un seul trajet |
| 0355 | 1 | 3/5 | mesuré | Conditions générales d'un cycle de conduite réunies depuis le démarrage | 1 réunies, 0 non réunies ; revient à 0 au démarrage suivant |  | se lève après dix minutes depuis le démarrage et environ cinq minutes au-dessus de 40 km/h, les seuils habituels du diagnostic embarqué ; d'accord avec quatre trajets |
| 03DC | 42 | 3/5 | mesuré | Compteur des passages en marche arrière (quatre premiers octets) | octets 1 à 4 : raw ; la suite de la réponse n'est pas décodée |  | un pas à chaque passage en R dans dix relevés, aucun pas ailleurs ; peu d'évènements |
| 0433 | 4 | 3/5 | mesuré | Vitesse moyenne depuis l'origine ou une remise à zéro ancienne (km/h) | raw/100 [km/h] |  | monte quand la voiture roule plus vite que cette moyenne et baisse sinon, comme le fait une distance divisée par un temps de mouvement |
| 10D4 | 2 | 3/5 | mesuré | Grandeur à paliers, sans doute du circuit thermique (rôle non établi) | raw ; voiture prête : 3000 à basse vitesse, 8000 au-dessus de 31 km/h environ, retour à 3000 vers 28 km/h ; 8000 aussi à l'arrêt au début d'une charge rapide, quand la batterie est chauffée, et une fois juste après le lancement d'une navigation vers une borne ; quand 22308B lit 0 : 3500 en charge, 1312 prise branchée sans charge et quelques minutes avant et après une charge rapide ; 1000 superviseur endormi |  | seuil de vitesse contrôlé avec deux lectures de vitesse ; limite ou consigne : régime maximal d'un compresseur ou d'un ventilateur, abaissé à basse vitesse ? (hypothèse) |
| 308B | 1 | 3/5 | mesuré | Suit la grandeur à paliers 2210D4 (rôle non établi) | 15 quand 2210D4 lit 3000 ou 8000, 0 quand il lit 1312 ou 3500 |  | aucune exception dans huit relevés ; 0 prise branchée sans chauffage de la batterie, et quelques minutes avant et après une charge rapide ; borne basse de la même limite ? (hypothèse) |
| 308F | 2 | 3/5 | mesuré | Couple du moteur, autre lecture (Nm) | int16/10 [Nm] |  | suit le couple réel 2202A3 à la même échelle ; un seul relevé lit les deux ensemble |
| 30B2 | 1 | 3/5 | mesuré | Même valeur que DADD 22501F : grandeur thermique lente du chargeur (unité non établie) | raw |  | à une unité près de DADD 22501F dans deux relevés |
| 30BD | 16 | 3/5 | mesuré | Distance parcourue par tranche de vitesse (km) | 4 x 4 octets, raw-0x80000000 [km] |  | première tranche : en dessous de 35 km/h environ ; les autres seuils ne sont pas connus ; seul le premier compteur a été suivi sur route, les trois autres ont été lus dans deux sondages, où la somme des quatre égale l'odomètre (22F4A6) à un kilomètre près |
| 30CF | 2 | 3/5 | mesuré | Compteur des charges rapides commencées | raw |  | un pas au début de chaque charge rapide lue, aucun en charge alternative ni en roulant ; peu d'évènements |
| 30D0 | 2 | 3/5 | mesuré | Compteur des charges rapides terminées | raw |  | un pas à la fin de chaque charge rapide lue, là où 2230CF compte les débuts ; peu d'évènements |
| 31CB | 1 | 3/5 | mesuré | Demande au circuit thermique | 0 contact coupé et conditionnement d'air arrêté, 208 conditionnement d'air en marche, 133 au début d'une charge rapide |  | seule la valeur 0 est contrôlée, dans neuf relevés ; le rôle de 208 et de 133 vient de peu de lectures |
| 31D0 | 1 | 3/5 | mesuré | La voiture a été prête depuis le dernier réveil du superviseur | 0, puis 2 dès le premier passage à prête ; retour à 0 quand le superviseur s'endort |  | peu d'évènements, deux de chaque sorte |
| 31D8 | 2 | 3/5 | mesuré | Compteur des mises en route (passages à prête) | raw |  | un pas à chaque passage à prête, aucun ailleurs ; peu d'évènements |
| 5003 | 40 | 3/5 | mesuré | Historique des 10 derniers évènements de la prise alternative : heure (min) | 10 x 4 octets, raw [min], sur l'horloge de 22F0D3 comme 223063 |  | les branchements et les départs de charge programmée en font partie ; tous les branchements n'y sont pas : un branchement bref sans charge manquait ; la liste complète des évènements n'est pas connue ; pour le dernier branchement, lire 225004, qui peut aussi porter un autre évènement ; historique de la voiture : ne pas publier son contenu |
| 5004 | 40 | 3/5 | mesuré | Heure du dernier branchement d'une prise, alternative ou rapide, ou d'un autre évènement de la prise ? (min) | 4 premiers octets, raw [min], sur l'horloge de 22F0D3 comme 223063 ; les neuf autres cases étaient à zéro dans le balayage |  | un pas à chaque branchement lu, aucun ailleurs ; une exception : après une charge complète, un instant situé entre la fin de la charge et le débranchement, sans branchement à ce moment |
| 5007 | 20 | 3/5 | mesuré | Historique des 10 dernières charges : puissance maximale du chargeur embarqué (kW) ? | 10 x 2 octets, la plus récente en premier : 7 alternatif monophasé, 11 alternatif triphasé, 0 rapide |  | écrite à la fin de la charge ; lire 7 et 11 comme des kilowatts est une supposition |
| 5015 | 1 | 3/5 | mesuré | État de la prise de charge : prise déverrouillée ? | 0 ou 1 ; 1 trappe ouverte sans prise, puis pendant une partie de la charge et de sa fin jusqu'au débranchement |  | même état que 22E153, 22E154 et 22E155 dans neuf relevés ; le rôle est une supposition |
| 5024 | 2 | 3/5 | mesuré | Paramètre de la session de charge rapide (nature et unité non établies) | 412 tant qu'une prise rapide est branchée, 0 sinon |  | même valeur sur deux bornes différentes ; une limite de tension en volts ? (hypothèse) |
| E111 | 2 | 3/5 | mesuré | Seconde grandeur à paliers, sans doute du circuit thermique (rôle non établi) | raw ; voiture prête, à basse vitesse : 2999 en D ou R, 3046 en N ; 3499 au-dessus de 31 km/h environ, en charge et contact coupé ; 999 superviseur endormi |  | seuil de vitesse contrôlé avec deux lectures de vitesse ; resté au palier bas à toute vitesse pendant le chauffage de la batterie, dans un relevé ; limite ou consigne (hypothèse) |
| E14D | 1 | 3/5 | mesuré | État de petite vitesse (rôle non établi) | 1 à l'arrêt et à petite vitesse, 0 en roulant et pendant que le courant d'une charge rapide passe |  | hystérésis : passe à 0 entre 20 et 26 km/h environ en accélérant, revient à 1 vers 10 km/h en ralentissant |
| E150 | 1 | 3/5 | mesuré | État de petite vitesse, seconde lecture (rôle non établi) | 1 à l'arrêt et à petite vitesse, 0 en roulant et pendant que le courant d'une charge rapide passe |  | même comportement que 22E14D |
| E153 | 2 | 3/5 | mesuré | État de la prise de charge : prise déverrouillée ? | 8192 ou 0 ; non nul trappe ouverte sans prise, puis pendant une partie de la charge et de sa fin jusqu'au débranchement |  | même état que 225015, 22E154 et 22E155 dans neuf relevés ; le rôle est une supposition |
| E154 | 2 | 3/5 | mesuré | État de la prise de charge : prise déverrouillée ? | 10000 ou 0 ; non nul trappe ouverte sans prise, puis pendant une partie de la charge et de sa fin jusqu'au débranchement |  | même état que 225015, 22E153 et 22E155 dans neuf relevés ; le rôle est une supposition |
| E155 | 2 | 3/5 | mesuré | État de la prise de charge : prise déverrouillée ? | 8192 ou 0 ; non nul trappe ouverte sans prise, puis pendant une partie de la charge et de sa fin jusqu'au débranchement |  | même état que 225015, 22E153 et 22E154 dans neuf relevés ; le rôle est une supposition |
| E179 | 2 | 3/5 | mesuré | Tension brute qui change de niveau avec l'état d'éveil (rôle non établi) | raw |  | un niveau superviseur éveillé, un autre plus bas endormi, dans neuf relevés ; ni une température ni la tension 12 V |
| E17C | 2 | 3/5 | mesuré | Tension brute qui change de niveau avec l'état d'éveil, seconde lecture (rôle non établi) | raw |  | mêmes niveaux que 22E179 dans neuf relevés |
| F816 | 32 | 3/5 | mesuré | InfoType OBD $16 : compteur des mises en route (quatre premiers octets) | premier mot de 4 octets : raw ; la suite n'est pas décodée |  | un pas à chaque passage à prête ; les reprises rapides semblent ne pas être comptées, contrairement à 2231D8 ; peu d'évènements ; aucune source lue ne nomme cet InfoType |
| F81D | 32 | 3/5 | mesuré | InfoType $1D : temps prête à rouler, conditionnement d'air arrêté (premier mot, s) | premier mot de 4 octets : raw [s] ; les autres ne sont pas décodés |  | aucune hausse quand le conditionnement d'air est en marche ; aucune source lue ne nomme cet InfoType |
| F896 | 8 | 3/5 | mesuré | InfoType OBD $96 : compteur des mises en route (quatre premiers octets) | premier mot de 4 octets : raw ; la suite n'est pas décodée |  | mêmes pas que 22F816 ; peu d'évènements ; aucune source lue ne nomme cet InfoType |
| 012E | 2 | 2/5 | hypothèse | Autre consigne de tension du réseau 14 V ? (V) | raw/100 [V] |  | valeurs rondes, plus hautes en charge ; la sortie du convertisseur (DADD 223004) ne la suit pas toujours, contrairement à 22012B |
| 012F | 1 | 2/5 | hypothèse | État lié à la veille du superviseur autour d'une charge alternative ? | 4 presque toujours, y compris en charge alternative superviseur éveillé ; 0 lu seulement superviseur endormi, pendant une charge alternative ou dans les minutes qui la précèdent |  | ne change que dans les relevés de charge alternative, mais ne permet pas de reconnaître une charge alternative ; constant sur des cycles répétés éteinte, contact, prête dans deux relevés, ce qui écarte la lecture « contact coupé » ; n'a pas changé pendant une charge rapide avec le superviseur en veille ; dans le second relevé de charge alternative, change pendant deux des périodes de veille du superviseur, la première avant la charge, et revient ensuite |
| 0181 | 1 | 2/5 | hypothèse | État vu pendant une charge alternative (nature non établie) | 1 lu pendant une charge alternative, dans le balayage complet et une fois après une charge alternative, prise débranchée, 0 sinon, charge rapide comprise |  | resté à 0 pendant tout un autre relevé de charge alternative : ce n'est pas un indicateur de charge alternative ; peu de lectures |
| 0196 | 2 | 2/5 | hypothèse | Température d'un organe de la traction ? (°C) | raw x 0,00736 - 92 [°C] ? |  | monte en roulant ; avec cette échelle, toutes les valeurs vues tombent sur un degré entier ; égale à DADF 227010 (raw-40) chaque fois que les deux ont été lues ensemble, dont deux fois à chaud ; exactement 0 °C après un sommeil de la voiture, jusqu'à la mise du contact : une valeur par défaut ; organe inconnu ; ce n'est pas la tension du réseau 12 V |
| 01C5 | 20 | 2/5 | hypothèse | Historique des 10 dernières charges : énergie des auxiliaires depuis la charge précédente (kWh) ? | 10 x 2 octets, la plus récente en premier, raw-15000 [kWh] ? |  | circuit thermique ou convertisseur 14 V : les deux lectures restent possibles ; écrite au début de la charge |
| 0265 | 1 | 2/5 | hypothèse | État qui suit en partie la veille du superviseur | 1 le plus souvent ; 0 dans presque toutes les lectures superviseur endormi, et parfois éveillé |  | dans un relevé de charge rapide, passe à 0 plus d'une minute après l'état d'éveil (22012C), et ne revient à 1 qu'un certain temps après le réveil du superviseur ; vu d'abord en charge alternative, d'où la lecture antérieure « propre à la charge alternative », retirée ; constant sur des cycles répétés éteinte, contact, prête, pendant lesquels le superviseur ne se met pas en veille ; reste à 0 superviseur éveillé dans la plupart des lectures d'une charge alternative, et un moment dans une charge rapide : dépend d'autre chose que de la veille |
| 02A6 | 1 | 2/5 | hypothèse | Dernier mode de la voiture ? | 4 après un passage à prête, 2 depuis le branchement d'une prise alternative, 1 depuis celui d'une prise rapide ; 0, 1 ou 2 superviseur endormi |  | garde ensuite sa valeur : au repos, elle dépend de ce qui a précédé |
| 02C8 | 1 | 2/5 | hypothèse | Indicateur de 0 à 100 lié à la demande de puissance ? | raw |  | 100 à l'arrêt et à allure calme, chute en quelques secondes aux fortes accélérations, remonte en quelques dizaines de secondes, plafond plus bas à vitesse élevée |
| 305B | 1 | 2/5 | hypothèse | Charge rapide finie, prise encore branchée ? | 1 dans cette phase, 0 dans toutes les autres |  | lu à la fin de deux charges rapides |
| 3073 | 1 | 2/5 | hypothèse | Chauffage du liquide de la batterie en marche ? | 100 en marche, 0 sinon |  | lu à 100 dans trois intervalles seulement, chacun avec un réchauffement du liquide de la batterie : en route vers une borne rapide choisie dans la navigation, et au début de charges rapides |
| 308D | 10 | 2/5 | hypothèse | Historique des 10 dernières charges : cause de la fin ? | 10 x 1 octet, la plus récente en premier : 1 limite atteinte, batterie pleine comprise, 3 arrêt demandé par le conducteur, 8 interruption ou débranchement, 2 vu une fois, inexpliqué |  | lu face aux quelques charges dont la fin est connue |
| 31D2 | 1 | 2/5 | hypothèse | État lié à la ceinture du conducteur | 2 au repos, 1 autour des actions sur la ceinture |  | a changé une fois sans que 22031E change |
| 5008 | 10 | 2/5 | hypothèse | Historique des 10 dernières charges : marque, arrêt voulu par le conducteur ? | 10 x 1 octet, la plus récente en premier : 1 sur certaines charges, 0 sur les autres |  | vaut 1 exactement quand 22308D vaut 2 ou 3 |
| 5029 | 2 | 2/5 | hypothèse | Limite de puissance de la charge rapide (kW) ? | raw/20 [kW] ; 0 en charge alternative |  | haute à l'ouverture de la session, puis descend par pas de 5 kW vers la puissance réelle en restant au-dessus ; garde sa dernière valeur après le débranchement ; une puissance, pas un courant comme publié d'abord ; le rôle de limite est une supposition |
| 502A | 2 | 2/5 | hypothèse | Paramètre de la session de charge rapide ? | 462 dès le début d'une charge rapide, gardé après le débranchement ; 0 avant |  | nature et unité non établies |
| E176 | 2 | 2/5 | hypothèse | Tension brute d'une sonde de température du circuit thermique ? | raw, baisse quand la sonde chauffe ? |  | baisse quand le compresseur de climatisation ou le chauffage de la batterie travaillent, remonte lentement sinon |
| F013 | 10 | 2/5 | hypothèse | Secondary Operational Reference |  |  | même DID nommé dans CanZE sur neuf calculateurs de la Zoe, avec la même longueur ; vide ici, donc non vérifiable |
| F0A5 | 1 | 2/5 | hypothèse | FOTA cancel counter |  |  | même DID nommé dans CanZE (LBC2) ; constant dans tous les relevés : non vérifiable |
| F88B | 8 | 2/5 | hypothèse | InfoType $8B : compteur d'usage, récent et total (grandeur non établie) | 2 mots de 4 octets, raw |  | le total est égal à 2231D9 dans le balayage complet ; aucune source lue ne nomme cet InfoType |
| F8A2 | 8 | 2/5 | hypothèse | InfoType OBD $A2 (contenu non décodé) |  |  | plage F8xx miroir des InfoTypes OBD ; aucune source lue ne nomme celui-ci |
| F8A5 | 1 | 2/5 | hypothèse | InfoType OBD $A5 (contenu non décodé) |  |  | plage F8xx miroir des InfoTypes OBD ; aucune source lue ne nomme celui-ci |
| F8A6 | 2 | 2/5 | hypothèse | InfoType OBD $A6 (contenu non décodé) |  |  | plage F8xx miroir des InfoTypes OBD ; aucune source lue ne nomme celui-ci |
| F8A7 | 2 | 2/5 | hypothèse | InfoType OBD $A7 (contenu non décodé) |  |  | plage F8xx miroir des InfoTypes OBD ; aucune source lue ne nomme celui-ci |
| 02A7 | 1 | 1/5 | hypothèse | État lié au régulateur de vitesse ? | 0, et 1 une seule fois |  | un seul changement dans les relevés |
| 0339 | 2 | 1/5 | hypothèse | Consigne liée au régulateur de vitesse ? | int16, -20000 au repos |  | une autre valeur lue une seule fois |
| 0386 | 1 | 1/5 | hypothèse | Évènement fugitif de la commande des aides à la conduite | 0, non nul pendant un cycle de lecture |  | non nul pendant un cycle quand le régulateur ou le limiteur est manœuvré, dans deux relevés |
| 03F0 | 1 | 1/5 | hypothèse | État lié au régulateur de vitesse ? | 0, et 1 une seule fois |  | un seul changement dans les relevés |
| 03F2 | 1 | 1/5 | hypothèse | Évènement fugitif de la commande des aides à la conduite | 0, non nul pendant un cycle de lecture |  | non nul pendant un cycle quand le régulateur ou le limiteur est manœuvré, dans deux relevés |
| 123F | 1 | 1/5 | hypothèse | Demande de chauffage ? | brut |  | non nul chauffage au maximum dans un relevé, et une fois sans action annoncée |
| 3042 | 2 | 1/5 | hypothèse | Compteur lié aux charges alternatives ? | raw |  | un pas au début d'une charge alternative, aucun en charge rapide ; mais plusieurs pas pendant une nuit où un seul démarrage est connu ; ce n'est pas un courant de batterie, comme le suggèrent les données d'autres Renault |
| 306A | 10 | 1/5 | hypothèse | Historique des 10 dernières charges : température (°C), autre capteur | 10 x 1 octet, la plus récente en premier, raw-40 [°C] |  | tout à 0x28, valeur de repos des tables voisines |
| 31CE | 2 | 1/5 | hypothèse | Puissance du chauffage de l'habitacle ? | raw |  | peu de lectures chauffage en marche |
| 31D5 | 4 | 1/5 | hypothèse | Énergie prise par le chauffage de l'habitacle (J) ? | raw-0x80000000 [J] ?, compteur cumulé |  | voisin des compteurs d'énergie 2231D3, 2231D4 et 2231D6 ; peu de lectures chauffage en marche ; zéro supposé, par analogie avec le compteur de durée d'éveil 220430 |
| 31EA | 4 | 1/5 | hypothèse | Compteur lié à la descente du conducteur en fin de trajet ? | raw |  | peu d'évènements |

## Inconnus (658)

| DID | Octets | Remarques |
|---|---|---|
| 0107 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 0108 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 0117 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 012A | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0130 | 2 | constant dans les 8 relevés en direct qui le lisent |
| 0131 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0132 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0133 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 0134 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 0137 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 013E | 2 | constant dans les 8 relevés en direct qui le lisent |
| 013F | 1 | constant dans les 8 relevés en direct qui le lisent |
| 0153 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0154 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0155 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0158 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 015D | 2 | constant dans toutes les situations : pas une mesure du réseau 12 V ; constant dans les 8 relevés en direct qui le lisent |
| 015E | 2 | change dans les relevés en direct, sans raison trouvée |
| 015F | 2 | constant dans les 8 relevés en direct qui le lisent |
| 0170 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0174 | 2 | change dans les relevés en direct, sans raison trouvée |
| 0178 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0179 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 017A | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 017B | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 017C | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 017E | 1 | constant dans les 8 relevés en direct qui le lisent |
| 0182 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0183 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0184 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0185 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0187 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 018A | 4 | constant dans les 8 relevés en direct qui le lisent |
| 018B | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 018C | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 018D | 2 | constant dans les 8 relevés en direct qui le lisent |
| 018E | 2 | tout à 0xFF ; constant dans les 8 relevés en direct qui le lisent |
| 0190 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0191 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 0192 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 0194 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0195 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 0199 | 2 | constant dans les 8 relevés en direct qui le lisent |
| 019A | 2 | constant dans les 8 relevés en direct qui le lisent |
| 019B | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 019C | 2 | constant dans les 8 relevés en direct qui le lisent |
| 019E | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 01A2 | 4 | constant dans les 8 relevés en direct qui le lisent |
| 01A4 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 01A5 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 01A6 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 01A7 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 01A8 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 01A9 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 01AA | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 01AB | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 01AC | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 01AD | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 01AE | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 01AF | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 01B0 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 01B1 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 01B2 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 01B3 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 01B4 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 01B5 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 01B6 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 01B7 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 01B8 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 01C3 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 01C4 | 4 | constant dans les 8 relevés en direct qui le lisent |
| 01C6 | 120 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 01C8 | 2 | change dans les relevés en direct, sans raison trouvée |
| 01C9 | 120 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 01CA | 20 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 01CB | 60 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 01CC | 20 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 01CD | 60 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 01CF | 60 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 01D1 | 60 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 01D2 | 120 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 01D4 | 120 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 01D6 | 30 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 01D8 | 30 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 01D9 | 40 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 01DA | 120 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 01DC | 120 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 01E3 | 10 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 01E4 | 40 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 01E7 | 10 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 01E9 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 01EA | 2 | constant dans les 8 relevés en direct qui le lisent |
| 01ED | 2 | constant dans les 8 relevés en direct qui le lisent |
| 01EE | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 01FB | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0204 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 0205 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 020C | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0210 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0217 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 021B | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 021C | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 021D | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0223 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0239 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 023B | 1 | constant dans les 8 relevés en direct qui le lisent |
| 023E | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 023F | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0241 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0242 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0243 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0244 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0245 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0246 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0247 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0249 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 024A | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0257 | 4 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0258 | 2 | constant dans les 8 relevés en direct qui le lisent |
| 025E | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 025F | 1 | constant dans les 8 relevés en direct qui le lisent |
| 0261 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 0264 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 0266 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0267 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0269 | 4 | constant dans les 8 relevés en direct qui le lisent |
| 026E | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0270 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0271 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 0273 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0274 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0275 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0276 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0277 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0278 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0279 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 027A | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0283 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0284 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0285 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0286 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0287 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0288 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0289 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 028A | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 028B | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 028C | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 028D | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0293 | 1 | change dans les relevés en direct, sans raison trouvée |
| 02C2 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 02C3 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 02C4 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 02C7 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 02CA | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 02CC | 1 | constant dans les 8 relevés en direct qui le lisent |
| 02CD | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 02CE | 1 | constant dans les 8 relevés en direct qui le lisent |
| 02CF | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 02D4 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 02D5 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0317 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 0318 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 031A | 1 | constant dans les 8 relevés en direct qui le lisent |
| 0325 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0327 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0328 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 0329 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 032B | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0331 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0332 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0333 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0334 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0335 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0336 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0337 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 033A | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 033B | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 033C | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 033D | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 033F | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0341 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0342 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0343 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 0344 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0345 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 0346 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0347 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0348 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 034D | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 034F | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0356 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0357 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0358 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0359 | 4 | constant dans les 8 relevés en direct qui le lisent |
| 035A | 20 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 035B | 4 | constant dans les 8 relevés en direct qui le lisent |
| 035C | 6 | 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 035F | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0361 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0362 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0363 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0364 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0365 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0366 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0367 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0368 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0369 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 036A | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 036B | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 036C | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 036D | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 036E | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 036F | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0370 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0371 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0372 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0373 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0374 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0375 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0376 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0377 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0378 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0379 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 037A | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0381 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0382 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0383 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0384 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 0385 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0387 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 0388 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0389 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 038B | 4 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 038C | 4 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 038D | 4 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 038F | 2 | constant dans les 8 relevés en direct qui le lisent |
| 0391 | 2 | constant dans les 8 relevés en direct qui le lisent |
| 0392 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0395 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0396 | 2 | tout à 0xFF ; constant dans les 8 relevés en direct qui le lisent |
| 0397 | 4 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 039C | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 039E | 1 | constant dans les 8 relevés en direct qui le lisent |
| 03A1 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03A2 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03A3 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03A5 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03D3 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 03D5 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03DD | 42 | table ou structure ; change dans les relevés en direct, sans raison trouvée |
| 03DE | 84 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 03DF | 84 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 03E1 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03E5 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03E6 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03E8 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03E9 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03EA | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03EB | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03EC | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03ED | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03EE | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03EF | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03F1 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03F3 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03F4 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03F6 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03F8 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03F9 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03FB | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03FC | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03FD | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03FE | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 03FF | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0402 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0403 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0404 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0405 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0406 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0407 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0409 | 46 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 040A | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 040B | 1 | constant dans les 8 relevés en direct qui le lisent |
| 040C | 24 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 040D | 8 | 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 040E | 1 | constant dans les 8 relevés en direct qui le lisent |
| 040F | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0410 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0419 | 28 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 041B | 8 | 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 041C | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0431 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0434 | 4 | constant dans les 8 relevés en direct qui le lisent |
| 0435 | 4 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0436 | 4 | constant dans les 8 relevés en direct qui le lisent |
| 0437 | 4 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0438 | 4 | constant dans les 8 relevés en direct qui le lisent |
| 0439 | 4 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 043B | 4 | constant dans les 8 relevés en direct qui le lisent |
| 043C | 4 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 043D | 4 | constant dans les 8 relevés en direct qui le lisent |
| 043E | 4 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 043F | 4 | constant dans les 8 relevés en direct qui le lisent |
| 0441 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0445 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 0447 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 1087 | 2 | tout à 0xFF ; constant dans les 8 relevés en direct qui le lisent |
| 11CD | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 11F4 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 1243 | 4 | change dans les relevés en direct, sans raison trouvée |
| 1244 | 4 | constant dans les 8 relevés en direct qui le lisent |
| 1245 | 4 | constant dans les 8 relevés en direct qui le lisent |
| 1246 | 4 | constant dans les 8 relevés en direct qui le lisent |
| 3006 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3007 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3031 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 303B | 1 | constant dans les 8 relevés en direct qui le lisent |
| 303C | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3041 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3043 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 3044 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3045 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 10 relevés en direct qui le lisent |
| 3046 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 3047 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 304A | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 304D | 1 | constant dans les 8 relevés en direct qui le lisent |
| 304F | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3051 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3059 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 305E | 1 | constant dans les 8 relevés en direct qui le lisent |
| 306F | 10 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3071 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 3074 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 3077 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3078 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3079 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 307A | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 307B | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 307C | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 307D | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 307E | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 307F | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3081 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3084 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3085 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3086 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 308E | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3091 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 3092 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 3094 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3095 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3096 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3097 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 3098 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 3099 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 309A | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 309E | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 309F | 1 | constant dans les 8 relevés en direct qui le lisent |
| 30AE | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 30B0 | 4 | change dans les relevés en direct, sans raison trouvée |
| 30B5 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 30B8 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 30B9 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 30BB | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 30BE | 1 | constant dans les 8 relevés en direct qui le lisent |
| 30CB | 1 | constant dans les 8 relevés en direct qui le lisent |
| 30CC | 1 | constant dans les 8 relevés en direct qui le lisent |
| 30D1 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 30D4 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 30D5 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 30D6 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 30DA | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 30E3 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 30E4 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 30E5 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 30F0 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 30F1 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 30F2 | 20 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 30F3 | 80 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 30F4 | 20 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 30F5 | 20 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 30F6 | 20 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 30F7 | 20 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 30FB | 40 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 30FC | 20 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 30FD | 20 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 30FE | 20 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 30FF | 20 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3101 | 20 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3102 | 20 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3103 | 20 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3104 | 20 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3105 | 20 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3106 | 20 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3107 | 20 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3108 | 40 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3109 | 20 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 310A | 40 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 310B | 40 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 310C | 40 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 310D | 40 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 310E | 40 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 310F | 40 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3110 | 40 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3111 | 40 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3112 | 40 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3113 | 40 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3114 | 40 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3115 | 20 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3116 | 40 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3117 | 40 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3118 | 40 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3119 | 40 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 311A | 40 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 311B | 40 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 311C | 40 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 311D | 20 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 311E | 40 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 311F | 40 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3121 | 80 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3122 | 40 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3123 | 40 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3124 | 40 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3125 | 160 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3126 | 20 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3127 | 40 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3128 | 40 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3129 | 40 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 312A | 80 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 312B | 160 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 312C | 160 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 312D | 80 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 312E | 80 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 312F | 80 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3130 | 80 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3131 | 80 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3132 | 80 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3133 | 40 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3134 | 80 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3135 | 80 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3136 | 80 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3137 | 80 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3138 | 80 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3139 | 80 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 313A | 80 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 313B | 80 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 313C | 40 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 313D | 80 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 313E | 80 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 313F | 160 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3141 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3142 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3144 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3146 | 160 | tronquée au balayage : début et fin lus, milieu manquant ; une table de compteurs de 4 octets, tous à zéro dans la part lue |
| 3147 | 80 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3148 | 80 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 314A | 1 | ancienne lecture comme la limite de décharge du V2L retirée : il n'a pas suivi les deux changements annoncés de ce réglage, que 223186 suit ; constant dans tous les relevés en direct qui le lisent |
| 314B | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 314D | 80 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 314E | 1 | constant dans les 8 relevés en direct qui le lisent |
| 314F | 1 | tout à zéro au scan à l'arrêt ; constant dans les 10 relevés en direct qui le lisent |
| 3150 | 4 | constant dans les 8 relevés en direct qui le lisent |
| 3151 | 2 | constant dans les 8 relevés en direct qui le lisent |
| 3152 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 3153 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 3154 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3155 | 4 | constant dans les 8 relevés en direct qui le lisent |
| 3156 | 2 | constant dans les 8 relevés en direct qui le lisent |
| 3157 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 3158 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 3159 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 315A | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 315B | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 315C | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 315D | 1 | constant dans les 8 relevés en direct qui le lisent |
| 315E | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 315F | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3161 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3162 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3163 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3164 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3165 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3166 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3167 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3168 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3169 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 316A | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 316B | 1 | constant dans les 8 relevés en direct qui le lisent |
| 316C | 1 | constant dans les 8 relevés en direct qui le lisent |
| 316D | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 316F | 1 | constant dans les 8 relevés en direct qui le lisent |
| 3170 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 3171 | 4 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3172 | 4 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3173 | 4 | constant dans les 8 relevés en direct qui le lisent |
| 3174 | 4 | constant dans les 8 relevés en direct qui le lisent |
| 3177 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3178 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3179 | 80 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 317A | 10 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 317B | 10 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 317C | 10 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 317D | 10 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 317E | 10 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 317F | 10 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3181 | 10 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3182 | 20 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3183 | 5 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3184 | 5 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 3190 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3191 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3192 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3193 | 4 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3194 | 4 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3195 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3196 | 4 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3197 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3198 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 3199 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 319A | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 319B | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 319C | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 319D | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 319E | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 319F | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 31A1 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 31A2 | 4 | constant dans les 8 relevés en direct qui le lisent |
| 31A3 | 4 | constant dans les 8 relevés en direct qui le lisent |
| 31A4 | 4 | constant dans les 8 relevés en direct qui le lisent |
| 31A5 | 4 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 31A8 | 20 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 31A9 | 20 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 31AA | 5 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 31AB | 10 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 31C2 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 31C4 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 31D7 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 31D9 | 4 | constant dans les 8 relevés en direct qui le lisent ; même nombre que le total de 22F88B dans le balayage complet |
| 31E9 | 4 | constant dans les 8 relevés en direct qui le lisent |
| 31EB | 4 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 31ED | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 31F9 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 3236 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 3481 | 2 | constant dans les 8 relevés en direct qui le lisent |
| 5002 | 10 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 500A | 20 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| 500B | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 500C | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 500D | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 500E | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 500F | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 5010 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 5016 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 5017 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 5018 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 5021 | 2 | constant dans les 8 relevés en direct qui le lisent |
| 5022 | 2 | constant dans les 8 relevés en direct qui le lisent |
| 502B | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| 5038 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 506F | 1 | constant dans les 8 relevés en direct qui le lisent |
| 7028 | 1 | constant dans les 8 relevés en direct qui le lisent |
| 7029 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| A147 | 403 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| A148 | 403 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| A149 | 403 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| A14A | 403 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| A152 | 403 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| A159 | 403 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| A163 | 403 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue est presque toute à zéro |
| A165 | 403 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| A167 | 403 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| A168 | 403 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| A16A | 403 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| A16B | 403 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| E107 | 4 | change dans les relevés en direct, sans raison trouvée |
| E109 | 2 | constant dans les 8 relevés en direct qui le lisent |
| E10E | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E110 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E112 | 1 | constant dans les 8 relevés en direct qui le lisent |
| E113 | 1 | constant dans les 8 relevés en direct qui le lisent |
| E114 | 1 | constant dans les 8 relevés en direct qui le lisent |
| E115 | 1 | constant dans les 8 relevés en direct qui le lisent |
| E116 | 1 | constant dans les 8 relevés en direct qui le lisent |
| E117 | 1 | constant dans les 8 relevés en direct qui le lisent |
| E118 | 1 | constant dans les 8 relevés en direct qui le lisent |
| E119 | 1 | constant dans les 8 relevés en direct qui le lisent |
| E11A | 1 | constant dans les 8 relevés en direct qui le lisent |
| E11D | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E11E | 2 | constant dans les 8 relevés en direct qui le lisent |
| E11F | 2 | constant dans les 8 relevés en direct qui le lisent |
| E125 | 2 | constant dans les 8 relevés en direct qui le lisent |
| E126 | 2 | constant dans les 8 relevés en direct qui le lisent |
| E127 | 2 | constant dans les 8 relevés en direct qui le lisent |
| E12B | 2 | constant dans les 8 relevés en direct qui le lisent |
| E12C | 2 | constant dans les 8 relevés en direct qui le lisent |
| E12D | 2 | constant dans les 8 relevés en direct qui le lisent |
| E131 | 2 | constant dans les 8 relevés en direct qui le lisent |
| E132 | 2 | constant dans les 8 relevés en direct qui le lisent |
| E133 | 2 | constant dans les 8 relevés en direct qui le lisent |
| E137 | 176 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| E139 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E13A | 1 | constant dans les 8 relevés en direct qui le lisent |
| E148 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E14B | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E14C | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E156 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E158 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E159 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E15A | 4 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E15B | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E15C | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E15D | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E15E | 1 | constant dans les 8 relevés en direct qui le lisent |
| E15F | 1 | constant dans les 8 relevés en direct qui le lisent |
| E160 | 1 | constant dans les 8 relevés en direct qui le lisent |
| E161 | 1 | constant dans les 8 relevés en direct qui le lisent |
| E162 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E163 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E164 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E166 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E168 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E169 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E16B | 1 | constant dans les 8 relevés en direct qui le lisent |
| E16C | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E16D | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E16E | 2 | constant dans les 8 relevés en direct qui le lisent |
| E16F | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E170 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E171 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E172 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E173 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E174 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E178 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E180 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E181 | 1 | constant dans les 8 relevés en direct qui le lisent |
| E182 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E183 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E184 | 1 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E186 | 2 | tout à zéro au scan à l'arrêt ; constant dans les 8 relevés en direct qui le lisent |
| E18C | 36 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| E18D | 192 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| E18E | 192 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| E18F | 104 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| E190 | 36 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| E191 | 192 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| E192 | 192 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| E193 | 104 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| F054 | 6 | tout à zéro au scan à l'arrêt ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| F062 | 1 | tout à 0xFF ; constant dans les 8 relevés en direct qui le lisent |
| F075 | 20 | chaîne ASCII ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| F080 | 75 | table ou structure ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| F0AA | 6 | 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| F0AB | 6 | 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| FD00 | 256 | tronquée au balayage : début et fin lus, milieu manquant ; bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu |
| FD01 | 256 | bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu ; 4 premiers octets constants dans les 8 relevés en direct qui le lisent |
| FD02 | 256 | tronquée au balayage : début et fin lus, milieu manquant ; bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu |
| FD03 | 256 | tronquée au balayage : début et fin lus, milieu manquant ; bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu |
| FD04 | 256 | tronquée au balayage : début et fin lus, milieu manquant ; bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu |
