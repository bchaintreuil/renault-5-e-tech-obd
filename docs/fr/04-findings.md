# Résultats

English version: [../en/04-findings.md](../en/04-findings.md)

Cette page résume ce qui est compris à ce jour, calculateur par calculateur. L'inventaire des DIDs ne couvre que les huit calculateurs du bus 29 bits ; sur le bus 11 bits, seule l'identification a été lue. Pour les calculateurs 29 bits, la référence est [`data/pids-29bit.csv`](../../data/pids-29bit.csv) et les fiches générées de [pids/](pids/) : si cette page et le CSV divergent, le CSV l'emporte.

Aucune lecture faite sur la voiture étudiée n'apparaît ici. Les preuves sont décrites en mots (« égale à la tension du pack du Mode 01 »), et les codages d'états (`2` = R) sont conservés parce qu'ils font partie du décodage.

## Vue d'ensemble

| ECU | Fonction | DIDs | Identifiés | Probables | Inconnus | Relevé en direct |
|---|---|---|---|---|---|---|
| `DB` | BMS | 428 | 305 | 34 | 89 | en partie (par des applications) |
| `DC` | BMS, seconde entité | 93 | 56 | 14 | 23 | non |
| `DA` | Superviseur (HEVC) | 1 040 | 97 | 139 | 804 | oui, treize relevés |
| `DD` | Chargeur et DC/DC | 133 | 30 | 53 | 50 | oui, un relevé (charge AC) |
| `DF` | Onduleur | 663 | 170 | 44 | 449 | non |
| `2D` | Système de freinage | 204 | 10 | 154 | 40 | trois DIDs utilisés comme repères |
| `98` | Second calculateur thermique | 82 | 15 | 24 | 43 | non |
| `D4` | Passerelle | 118 | 15 | 14 | 89 | non |
| Total, bus 29 bits | | 2 761 | 698 | 476 | 1 587 | |

La plupart des DIDs « identifiés » hors `DA`, `DB` et `DD` sont des données d'identification, des tables de DIDs ou des miroirs normalisés, pas des mesures. La plupart des DIDs « probables » de `2D` viennent d'une correspondance CanZE de même longueur et n'ont pas été vus bouger.

## Règles générales qui se sont vérifiées

- **`F4xx` reprend le Mode 01.** Sur le superviseur, le DID `F4nn` renvoie le PID SAE J1979 `nn` avec le codage normalisé. Vérifié en roulant pour la vitesse (`F40D`), l'odomètre (`F4A6`), la position de pédale (`F449`, `F44A`), l'état de charge (`F45B`) et la tension du module (`F442`). Deux miroirs existent mais ne sont pas alimentés : le couple demandé (`F461`) et le rapport engagé (`F4A4`) restent constants dans toutes les situations.
- **`F8xx` reprend le Mode 09** (InfoTypes). `F802` est le VIN : ne pas le publier.
- **Les noms de la Zoe Ph2 ne se transposent que sur le BMS.** `DB` et `DC` utilisent la même famille de DIDs `9xxx` que les LBC et LBC2 de la Zoe Ph2, avec les mêmes longueurs. `DA` et `DF` réutilisent des numéros de DID de la Zoe avec d'autres contenus.
- **Décalages.** Plusieurs compteurs de 32 bits portent un décalage de `0x80000000` (ou `0xFF800000` pour des minutes).
- **Le pack compte 92 cellules en série.** Le BMS expose 96 emplacements de tension de cellule ; les quatre derniers lisent zéro.

## BMS `DB`

Déjà couvert par le signalset OBDb ; le travail a consisté ici à le vérifier sur une voiture de 2026.

| DID | Grandeur | Décodage | Statut | Preuve |
|---|---|---|---|---|
| `9002` | État de charge utilisateur | u16 / 100, % | identifié | Suit l'état de charge affiché ; le SOC réel (`9001`) lit quelques points de plus |
| `9001` | État de charge réel | (u16 - 300) / 100, % | identifié | Même DID que la Zoe Ph2 |
| `91C8` | Énergie disponible | u24, Wh | identifié | Cohérent avec le SOC utilisateur multiplié par la capacité utilisable |
| `9003` | État de santé | u16 / 100, % | identifié par la source | Aucune référence indépendante |
| `9005` | Tension du pack | u16 / 10, V | identifié | Égale à la somme des tensions de cellules. Le signalset d'origine utilisait / 100, ce qui est faux pour ce pack |
| `9006` | Somme des tensions de cellules | u32 / 1024, V | identifié | Égale à la somme des 92 DIDs de cellule. Le signalset d'origine l'appelait une moyenne, avec un autre diviseur |
| `9284` | Courant du pack | s32 / 1000, A, positif en charge à l'état brut | identifié | Après inversion : positif en traction, négatif au lever de pied, confirmé sur un trajet ; signe en charge confirmé indirectement par le courant du Mode 01 |
| `9012` | Température moyenne du pack | u16 / 16 - 40, °C | identifié | Égale à la moyenne tronquée des 12 sondes (`9131` à `913C`) |
| `9013`, `9014` | Température minimale et maximale | u16 / 16 - 40, °C | identifié par la source | Elles encadrent la moyenne ; non démontré, les sondes étant trop proches les unes des autres |
| `925F` | Odomètre vu par le BMS | u32 / 100, km | identifié | Égal à l'odomètre du superviseur |
| `91CF` | Kilométrage du pack | (u32 - 0x80000000) / 32, km | probable 4 | En retard sur l'odomètre d'un écart constant sur plusieurs points appariés. Ne pas l'utiliser comme odomètre |
| `9243` | Énergie chargée cumulée | u32 / 1000, kWh | identifié, périmètre ouvert | Supérieure au total affiché par l'application du constructeur ; le superviseur tient un compteur voisin (`DA` `3061`) |
| `9210`, `9215` | Compteurs de charges complètes et partielles | compteurs | identifié par la source | Leur somme dépasse nettement le nombre de sessions de l'application du constructeur : les recharges d'appoint voiture branchée sont probablement comptées une à une |
| `9245`, `9247` | Énergie déchargée, énergie régénérée | u32 / 1000, kWh | identifié | Cohérentes entre elles et avec la consommation moyenne sur le kilométrage |

Commandes du signalset d'origine qui ne répondent pas sur la voiture 2026 (`7F 22 31`) : `912E`, `91C9`, `91EF`, `91F0`, `925A`. Quatre autres répondent avec une réponse plus courte que ce qu'attend le signalset : `9129`, `91CC`, `9256`, `927A`.

## Seconde entité du BMS `DC`

Même boîtier que `DB` sous une seconde adresse, avec sa propre référence de logiciel. Elle correspond au LBC2 de la Zoe Ph2 : mesure d'isolement haute tension et un sous-ensemble de la famille `9xxx`. Les DIDs qui ne font que doubler `DB` n'ont pas été triés.

## Superviseur `DA`

Le calculateur le plus utile et le plus gros : 1 040 DIDs, dont environ 850 restent constants sur un trajet.

### Confirmé par les relevés en direct

| Groupe | DIDs | Décodage |
|---|---|---|
| Vitesse | `F40D` (km/h), `01F0`, `30CE` (/ 100), `11C8` (/ 10) | Égales à la vitesse du calculateur de frein |
| Odomètre | `F4A6` (/ 10 km), `F0D0` (km entiers) | Suivent la distance sur trois trajets |
| Distance | `017D` | Compteur par pas de 10 m ; `F817` contient des distances en 0,1 km |
| Régime moteur | `019D` (brut - 32 768), `30DC` (signé) | Proportionnel à la vitesse, environ 84 tr/min par km/h, négatif en marche arrière |
| Régime de roue | `30C7`, `30C8` | tr/min |
| Accélérateur | `F449`, `F44A` (% x 2,55), pistes `01EB`, `01EC` | Suivent le PID de pédale du Mode 01 |
| Pédale de frein | `01F3`, `026B`, `E10B`, `026A`, `03F5`, `03F7`, `0390` | Appuyée / relâchée |
| Sélecteur | `020D` (2 R, 3 N, 4 D), `020F` (1 R, 2 N, 3 D) | |
| Marche arrière | `0215`, `E175` | |
| Rapport engagé | `309B`, `309C`, `5001` | Engagé en R ou D, pas en N |
| Frein de parking | `0296`, valeur de bit 16 de `0330` | |
| Contact | `E16A`, `01E8`, `31A7`, `02C5` (et `0106`, `033E` en inverse) | |
| État d'éveil | `012C` | 0 veille, 1 éveillé, 3 prêt à rouler |
| Prêt à rouler | `0193`, `01BA`, `0219`, `0256`, `0319`, `0349` | |
| État de charge | `F45B` (% x 2,55), `026F` (brut x 100 / 65 535), `01B9` (% entier) | |
| Tension du pack | `02C1` (/ 10 V) | Égale à celle du Mode 01 |
| Tension de cellule min, max | `02BE`, `02BF` (/ 100 V) | Égales à la tension du pack / 92 |
| Réseau 12 V | `F442`, `0129`, `0159` | Suivent la tension mesurée par l'adaptateur |
| Puissance de charge | `3048` | kW entiers, AC et DC |
| Temps | `015B` (s), `015A` (min), `F0D3`, `0430`, `30DF`, `30E2`, `318A`, `318B` | Compteurs |

### Même grandeur sur le superviseur, sur le calculateur source et en Mode 01

Un relevé sur route a lu les mêmes grandeurs sur plusieurs calculateurs dans le même cycle d'interrogation. La référence est le calculateur qui produit la valeur ; l'autre lecture est comparée à la référence interpolée au même instant, sur les tronçons où la référence est stable. Le retard est le décalage de temps qui donne le meilleur accord, au quart de seconde.

| Grandeur | Référence | Autre lecture | Accord sur les tronçons stables | Retard |
|---|---|---|---|---|
| Vitesse | `2D` `4B04` | `DA` `01F0` | à la résolution de 0,01 km/h près | aucun |
| | | `DA` `F40D`, Mode 01 `0D` | km/h entier, tronqué : lit un tiers de km/h trop bas en moyenne | aucun |
| | | `DA` `30CE`, `11C8`, `DF` `F40D`, vitesses de roue `2D` `4B00` à `4B03` | à un demi-km/h près | non mesurable à leur cadence |
| Tension du pack | `DB` `9005` | `DA` `02C1` | à 0,1 V près | aucun |
| | | `DA` `F49A`, Mode 01 `9A` | à 0,1 V près | 0,5 à 0,75 s |
| Courant du pack | `DB` `9284` | `DA` `F49A` (octets 5-6, signés, / 10), Mode 01 `9A` | à environ 1 A près, résolution 0,1 A contre 0,005 A | 0,5 à 0,75 s |
| État de charge utilisateur | `DB` `9002` | `DA` `026F` | à 0,01 point près | |
| | | `DA` `F45B` | à 0,2 point près, pas de 1/255 | |
| | | Mode 01 `5B` (répondu par le BMS), `DB` `F45B` | tronqué à 1/255 : lit un demi-point trop bas en moyenne | |
| État de charge réel | `DB` `9001` | `DA` `3011` | à un demi-point près | |
| Kilométrage | `DB` `925F` | `DA` `F4A6` | à 0,05 km près | |
| Température batterie | `DB` `9012`, `9013`, `9014` | `DA` `3093`, `30B4`, `30B3` | degré entier contre 1/16 de degré | |
| Liquide de la batterie | `DB` `91CD` | `DA` `30B6`, `3145` | degré entier | |
| Accélérateur | `DA` `F449` | Mode 01 `49` | identique | aucun |
| Frein de parking | `DA` `0296` | `2D` `4D11`, `4D12` | changent à une lecture d'écart | |

Ce qui en découle :

- Vitesse, tension du pack, état de charge utilisateur, kilométrage et température batterie se lisent sur le superviseur sans perte par rapport au calculateur qui les produit.
- Le courant du pack fait exception : la seule lecture sans retard est celle du BMS. Aucun autre DID du superviseur ne s'est révélé porter le courant du pack.
- L'état de charge du Mode 01 n'est pas un arrondi de la valeur du BMS mais une troncature, d'où la lecture constamment basse.
- L'énergie du trajet, intégrée à partir de tension fois courant, concorde à 3 % près entre le BMS, le miroir du superviseur et le Mode 01, et avec l'ordinateur de bord. La période d'interrogation de 2 s ne permet pas un classement plus fin. Les compteurs d'énergie du BMS (`9245` moins `9247`) comptent environ 7 % de plus ; la cause n'est pas établie.
- En charge rapide, il en va de même : la tension du superviseur égale celle du BMS, la puissance de charge du superviseur `3048` égale tension fois courant du BMS au kW près, et les courants de charge du superviseur `3049` et `5023` égalent la valeur absolue du courant du BMS. La borne affiche quelques kW et environ 2 V de plus.
- Énergie en charge rapide : le compteur du BMS `9243` monte d'environ 98 % de l'énergie comptée par la borne, il compte donc ce qui entre dans la batterie ; en charge alternative monophasée il monte d'environ 90 % de l'énergie comptée par le boîtier de charge. L'énergie disponible `91C8` monte davantage pendant que la batterie se réchauffe, et elle reste à 0,1 kWh près du niveau d'énergie que la voiture communique aux applications Android Automotive.
- État de santé : seul le BMS `9003` porte une valeur ; le miroir du superviseur `F4B2` n'est pas alimenté.

### Probable

- Le courant de charge circule : `3050` (1), `3185` (2 en alternatif, 1 en continu), et `3088` en charge rapide seulement (faible). Ils restent à 0 tant que la voiture est branchée en attente d'un départ programmé.
- Charge demandée ou en cours : `304B`, `3076`, déjà à 1 en attente d'un départ programmé, de retour à 0 quand la charge se termine. Session de charge, 1 du branchement au débranchement, attente comprise : `3083`, `3089`. Trappe de charge ouverte ou système de charge éveillé, premier à monter (avant le branchement du câble) et dernier à retomber : `3058`, `E177`. Ces distinctions reposent sur une charge rapide et une charge alternative à départ programmé, lues toutes les 20 s.
- Type de charge : `305A` (0 aucune, 1 AC, 2 DC), connu dès le câble branché et conservé jusqu'au débranchement. Deux charges alternatives et deux charges rapides observées.
- Charge rapide DC seulement : courant `3049`, `5023`. `5029` descend par paliers pendant la charge mais le courant réel reste au-dessus : ce n'est pas la consigne suivie.
- Côté AC : tension du secteur `304E` (d'accord avec la lecture du chargeur lui-même).
- Consigne de fin de charge `502E` ; énergie chargée cumulée `3061` ; SOC réel `3011` (/ 2).
- Historique des charges : `3063` à `3070` contiennent les dix dernières charges (heure de début, durée, odomètre dans `306E`, et des champs non décodés).
- Tension ou consigne du convertisseur : `012B`, `012D`, `012E`, `0138`.
- Feux de détresse `02D2` ; accélérateur relâché `0295`.
- Accélérateur : course de la pédale `02A8`, `02A9`, demande du conducteur `029F`, fin de course `01FA` et bit 10 de `0393`.
- État du régulateur de vitesse `0338` : 0 coupé, 3 armé, 6 en régulation, 4 suspendu avec une vitesse mémorisée (deux relevés sur route) ; limiteur de vitesse armé `02C6`, `032C` et bit 11 de `0393` ; bit 0 de `032F` pour l'un ou l'autre.
- État d'alimentation (éteinte, contact mis sans être prête, prête) : `01EF`, `0272`, `1086`, chacun avec son codage. `01C2` et `02D3` sont passés en identifiés après avoir concordé avec les états d'éveil et de contact sur un relevé sur route et deux relevés de charge ; `30EE` est retiré, car il change aussi en roulant.
- Réglage de réponse du groupe motopropulseur `0299`, `0442` : ils suivent la réponse choisie dans le mode de conduite personnalisé, pas le mode de conduite lui-même.
- Porte conducteur `034C`, ceinture du conducteur `031E`, verrouillage centralisé `30A4`.
- Conditionnement d'air en marche `0186`, `018F`, `0401`, `3072`, `E157` (faible) : les cinq changent ensemble, avec les mêmes valeurs en air froid et en air chaud. `3072` et `E157` se mettent aussi en marche quelques minutes au début d'une charge rapide, pendant que le liquide de la batterie se réchauffe.
- Charge du réseau 12 V `013C` (faible).
- Températures batterie lues en brut - 40 : moyenne `3093`, maximum `30B3`, minimum `30B4`, liquide `30B6` et `3145` ; chacune égale la valeur du BMS au degré entier sur un relevé sur route.
- Autres températures lues en brut - 40 (`304C`, `501E`, `5025` à `5027`, `0324`) : plausibles, ni confirmées ni contredites.

### Suppositions antérieures contredites par les relevés en direct

Gardées ici parce que les mêmes pièges en attraperont d'autres :

- `01B9` ressemblait à une température sur une seule lecture statique, puis a été nommé « état de charge affiché » ; c'est l'état de charge utilisateur du BMS arrondi à l'unité. La valeur du tableau de bord s'en écarte jusqu'à un point, en dessous à faible charge et au-dessus à forte charge, et aucun DID lu à ce jour ne la porte.
- `304B` a été lu comme « 1 tant que le courant de charge circule » après une charge rapide ; une charge alternative à départ programmé l'a montré à 1 pendant que la voiture attend sans courant.
- `F0D3`, nommé « Display_Temperature » dans une autre base, est un compteur de minutes.
- `30D3` lisait par hasard 92 et a été pris pour le nombre de cellules ; il dérive d'un jour à l'autre.
- `E179`, `E17C`, `E17E`, `0196`, `015D` tombaient dans la plage du 12 V sur une lecture ; aucun ne suit le réseau 12 V.
- `E14D`, `E150` ressemblaient à « véhicule immobile » mais ne s'accordent avec lui que 85 % du temps.
- `032F` était lu comme « frein et sélecteur » ; ses bits sont le neutre, la pédale de frein, et le régulateur ou le limiteur armé.
- `0116` était lu comme un état simple ; c'est un champ de bits où la pédale de frein et un rapport engagé ont chacun un bit.
- Douze états (`012F`, `0265`, `032D`, `032E`, `03E2` à `03E4`, `03E7`, `03FA`, `0408`, `3087`, `308B`) étaient décrits comme « charge alternative ou contact coupé », puis comme « propres à la charge alternative » parce qu'ils restent constants sur des cycles éteinte, contact, prête. Une charge rapide voiture éteinte a montré que neuf d'entre eux suivent la veille du superviseur (`012C` à 0), quel que soit le type de charge. Une charge alternative pendant laquelle le superviseur s'est endormi et réveillé plusieurs fois l'a confirmé. `012F` et `3087` n'ont pas bougé pendant la charge rapide ; `308B` bouge dans d'autres situations et est retiré.

### Non trouvé sur `DA`

Niveau de régénération (One Pedal compris), auto hold, angle du volant, feux de croisement, essuie-glaces automatiques : aucun DID ne suit les actions annoncées, sur route (niveaux de régénération et modes de conduite changés aux arrêts) ou à l'arrêt avec une action à la fois. Le mode de conduite lui-même n'a pas été trouvé non plus, seulement le réglage de réponse du groupe motopropulseur.

## Chargeur et DC/DC `DD`

Un relevé en direct pendant une charge AC, avec un arrêt, un débranchement et une reprise.

| DIDs | Grandeur | Décodage | Statut |
|---|---|---|---|
| `5000`, `5002` | Tension du secteur | / 10, V ; zéro dès que la charge s'arrête | identifié |
| `5024` | Fréquence du secteur | / 10, Hz ; zéro hors charge | identifié |
| `3002`, `3032`, `5008`, `5036` | Haute tension | / 10, V ; égale à celle du Mode 01 | identifié |
| `3004` | Tension de sortie du convertisseur 14 V | / 1000, V | identifié |
| `3010`, `3023` | Tension 12 V | / 1000, V ; suivent `3004`, un peu plus bas | probable 4 |
| `5032` | Courant AC maximal autorisé | / 10, A ; égal au calibre de la prise pendant la charge | probable 4 |
| `3005` | Courant de sortie du convertisseur | / 10, A ; non recoupé | probable 3 |
| `5011` | Puissance de charge | brut - 30 000, W | probable 3 |
| `5009` | Courant de sortie haute tension du chargeur | / 100, A | probable 3 |
| `5001` | État du chargeur | 131 en charge, 133 arrêté ou débranché, 134 branché en attente | probable 3 |
| `5015`, `5020` | Charge en cours | 1 / 0 | probable 3 |

Contredits : `3006` n'est pas la puissance de sortie du convertisseur, `3011` n'est pas une mesure du 12 V, `3020` est un état lié à la charge et non une température, `5017` et `5025` sont des valeurs nominales (fréquence et tension), pas des mesures. Aucun DID du chargeur ne réagit à la trappe de charge.

Le superviseur et le chargeur s'accordent sur le réseau 14 V, la tension du pack, la puissance de charge (le superviseur arrondit et mesure côté batterie) et la tension du secteur. Ils ne s'accordent pas sur un courant côté secteur, donc `DA` `3052` reste une hypothèse.

## Onduleur `DF`

Pas encore relevé en direct. D'après le scan statique :

- Les DIDs se regroupent en `70xx` (mesures), `E0xx`/`E1xx` et `FDxx`.
- **Piste :** les DIDs de 4 octets en `E1xx` se lisent comme des flottants IEEE 754 gros-boutistes. `E136` et `E137` décodés ainsi égalent la haute tension lue ailleurs au même moment, et d'autres DIDs de la plage donnent des températures plausibles. Si cela se confirme, la plage est déjà en unités physiques.
- `015A`, `015B` contiennent le même temps absolu que sur le superviseur.
- Les meilleurs candidats pour un premier relevé en roulant sont les DIDs qui bougeaient déjà entre deux lectures à l'arrêt : des entiers signés de 4 octets qui oscillent autour de zéro, de `7038` à `703E` (courants de phase, couple ou régime).

## Système de freinage `2D`

Suit les définitions CanZE ABS-VDC de la Zoe Ph2 et les signalsets OBDb Nissan, avec des longueurs identiques, d'où 154 DIDs « probables ». Trois ont servi de repères dans les relevés en roulant et se sont comportés comme attendu : vitesse du véhicule `4B04` (/ 100 km/h), accélération longitudinale `4B07`, pression de freinage `4B0E`. La formule Zoe de la vitesse de lacet `4B0C` donne une valeur impossible à l'arrêt : l'échelle diffère. Le partage de la régénération, l'auto hold et les états du frein de parking électrique (`4D11`, `4D12`, `4D1F`) sont les prochaines cibles.

## Second calculateur thermique `98` et passerelle `D4`

- `98` : 82 DIDs, rôle non établi (pompe à chaleur, circuit thermique de la batterie). Rien de décodé au-delà de l'identification.
- `D4` : 118 DIDs, dont 66 réponses longues tronquées dans le scan et à relire avec contrôle de flux. Aucune mesure attendue.

## Calculateurs 11 bits

Seules les données d'identification ont été lues. Voir [02-ecus.md](02-ecus.md) et [03-11-bit-bus.md](03-11-bit-bus.md).

## Limites de ces résultats

- Une voiture, un niveau de logiciel, quelques jours d'un hiver doux, des états de charge moyens. Les échelles n'ont pas été vérifiées aux extrêmes (froid, batterie pleine ou vide, forte puissance).
- La charge AC a été observée contact coupé et la charge rapide DC voiture éveillée : certaines différences entre les deux peuvent venir de l'état du contact plutôt que du type de charge.
- Le chargeur a été relevé une fois, en AC seulement. L'onduleur, le système de freinage, `98`, `DC` et `D4` n'ont pas été relevés du tout.
