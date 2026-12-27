# Résultats

English version: [../en/04-findings.md](../en/04-findings.md)

Cette page résume ce qui est compris à ce jour, calculateur par calculateur. L'inventaire des DIDs ne couvre que les huit calculateurs du bus 29 bits ; le bus 11 bits est décrit dans [03-11-bit-bus.md](03-11-bit-bus.md). Pour les calculateurs 29 bits, la référence est [`data/pids-29bit.csv`](../../data/pids-29bit.csv) et les fiches générées de [pids/](pids/) : si cette page et le CSV divergent, le CSV l'emporte.

Aucune lecture faite sur la voiture étudiée n'apparaît ici, sauf la plus haute tension de son pack, arrondie, parce qu'elle décrit la batterie du modèle. Les preuves sont décrites en mots (« égale à la tension du pack du Mode 01 »), et les codages d'états (`2` = R) sont conservés parce qu'ils font partie du décodage. Dans les décodages, « brut » est le nombre tel qu'il est lu, avant toute conversion, et les octets d'une réponse sont numérotés à partir de 1 après le DID.

## Vue d'ensemble

| ECU | Fonction | DIDs | Identifiés | Probables | Inconnus | Suivi en direct |
|---|---|---|---|---|---|---|
| `DB` | BMS | 428 | 307 | 32 | 89 | oui, huit relevés, deux sessions Pelican, et un sondage répété de 146 DIDs à l'arrêt |
| `DC` | BMS, seconde entité | 93 | 53 | 15 | 25 | non, mais quatre DIDs comparés dans deux sondages |
| `DA` | Superviseur (HEVC) | 1 040 | 183 | 199 | 658 | oui, vingt relevés et deux sessions Pelican, tous les DIDs lisibles sans risque |
| `DD` | Chargeur et DC/DC | 133 | 39 | 52 | 42 | oui, huit relevés et une session Pelican |
| `DF` | Onduleur | 663 | 173 | 40 | 450 | la vitesse ; la haute tension, l'horloge et l'odomètre en quelques lectures |
| `2D` | Système de freinage | 204 | 20 | 144 | 40 | quinze DIDs, plus treize comparés dans deux sondages |
| `98` | Second calculateur thermique | 82 | 15 | 23 | 44 | un DID, quelques lectures |
| `D4` | Passerelle | 118 | 15 | 13 | 90 | non, mais un DID comparé dans deux sondages |
| Total, bus 29 bits | | 2 761 | 805 | 518 | 1 438 | |

« Identifié » ne veut pas dire « mesuré ». Après l'analyse croisée de décembre 2026 et les relevés des 24 et 25 décembre, 532 DIDs ont été suivis en direct ou dans un sondage répété avec un comportement qui convient au sens donné : 307 sur le superviseur, 145 sur le BMS, 36 sur le chargeur, 28 sur le calculateur de frein, dix sur l'onduleur, quatre sur la seconde entité du BMS, un sur le second calculateur thermique et un sur la passerelle. Pour une trentaine d'entre eux, la plupart sur des calculateurs peu lus, la preuve n'est qu'une comparaison entre deux sondages : le balayage statique du 16 décembre, et la lecture du fichier Car Scanner complet le 25 décembre, plusieurs trajets et charges plus tard. Les autres DIDs identifiés sont des données d'identification, des listes de DIDs servis, des miroirs normalisés, ou des grandeurs nommées par une source ouverte pour la même famille de calculateur. Les notes de ces dernières disent « source seule, non mesuré » ou « norme seule, non mesuré ».

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/coverage-dark.svg">
  <img alt="Barres empilées : DIDs identifiés, probables et inconnus de chaque calculateur 29 bits, les nombres du tableau ci-dessus." src="figures/coverage-light.svg" width="400">
</picture>

## Règles générales qui se sont vérifiées

- **`F4xx` utilise le codage du Mode 01, mais n'en est pas une copie.** Sur le superviseur, le DID `F4nn` porte la grandeur du PID SAE J1979 `nn` avec le codage normalisé. Contrôlé en direct pour la vitesse (`F40D`), l'odomètre (`F4A6`), la pédale (`F449`, `F44A`), l'état de charge (`F45B`), la tension 12 V (`F442`), la température extérieure (`F446`), la tension et le courant du pack (`F49A`) et les températures de la batterie (`F4B7`). La valeur peut pourtant différer de celle que rend le Mode 01 : `F45B` est arrondi là où le PID `5B`, auquel répond le BMS, est tronqué. Deux miroirs existent mais ne sont pas alimentés : le couple demandé (`F461`) et le rapport engagé (`F4A4`) restent constants dans toutes les situations. La plupart des miroirs de valeur du superviseur ne sont pas annoncés par ses propres masques (`F400`, `F420`...) : les masques ne listent donc pas tout ce qui se lit.
- **Trois calculateurs répondent au Mode 01**, chacun pour ses propres PIDs : le chargeur `DD` (vitesse `0D`, pédale `49`, compteurs `21`, `30`, `31` et quelques autres), le BMS `DB` (`5B`, `9A`, `B2`, `BE`) et le superviseur `DA` (`51`, `9A`). L'onduleur `DF` contient des miroirs `F4xx` mais ne répond pas au Mode 01. La température extérieure, l'odomètre et la tension 12 V ne sont pas disponibles en Mode 01, même si le chargeur annonce le PID `42` : les lire sur le superviseur par le service `22`.
- **`F8xx` reprend le Mode 09** (InfoTypes). `F802` est le VIN : ne pas le publier. CanZE nomme `0F` (numéro d'homologation) et `10` (identification du protocole). Le [manuel d'un simulateur OBD](https://www.auelectronics.com/downloads/usermanual_simobd2can.pdf) (tableaux 2-7 et 4-13) les nomme aussi, ainsi que `17` (distance et carburant consommé) et `1C` (énergie du réseau), avec les longueurs et les mots trouvés ici. Nous n'avons trouvé aucun nom pour `16`, `19`, `1D`, `8B` et `96` : sur le superviseur, ils sont décrits d'après leur comportement ou leur contenu. Les autres ne sont pas décodés.
- **Les noms de la Zoe Ph2 se transposent sur le BMS, et avec prudence sur le frein.** Parmi les numéros de DID que `DB`, `DC` et `2D` partagent avec la Zoe Ph2, plus de neuf sur dix ont la même longueur. Sur `2D`, deux formules ont dû être écartées et plusieurs échelles, signes ou zéros corrigés. Sur le BMS, les échelles publiées de `9130`, `9268` et `9269` donnent des valeurs impossibles ou invraisemblables : les remarques le disent. `DA`, `DF` et `DD` réutilisent des numéros de DID de la Zoe avec d'autres contenus : chaque nom de grandeur ou d'état publié pour la Zoe ou le Captur a été essayé sur le superviseur, et aucun n'a été confirmé.
- **Listes de DIDs.** Plusieurs calculateurs contiennent des champs de bits qui listent les DIDs qu'ils servent, un bit par DID. Sur l'onduleur, 138 masques annoncent exactement les DIDs qui ont répondu au balayage dans les plages qu'ils couvrent ; 165 autres DIDs, dont tout le bloc `FDxx`, ne sont dans aucun masque.
- **Décalages.** Plusieurs compteurs de 32 bits portent un décalage de `0x80000000` (ou `0xFF800000` pour des minutes). Beaucoup de grandeurs signées sont envoyées non signées, avec un décalage (`32768`, `20000`, `30000`).
- **Le pack compte 92 cellules en série.** Le BMS expose 96 emplacements de tension de cellule ; les quatre derniers lisent zéro. La plus haute tension du pack lue jusqu'ici, à la fin de la seule charge complète relevée (lente, en AC), est d'environ 396 V, soit 4,30 V par cellule en moyenne. C'est une observation sur une seule voiture, pas une limite publiée par le constructeur.
- **Un superviseur endormi répond encore.** Quand `012C` vaut 0, certains états sont périmés ou faux : la pédale de frein se lit « appuyée » sans appui. Lire d'abord `012C`.

## Charge réelle, utilisateur, affichée

| Charge | Où la lire | Décodage |
|---|---|---|
| Réelle, sur toute la batterie | `DB` `9001` ; `DA` `3011` | (brut - 300) / 100, % ; brut / 2, % |
| Utilisateur, sur la part que la voiture laisse utiliser | `DB` `9002` ; `DA` `026F`, `01B9`, `F45B` ; Mode 01 `5B` | brut / 100, % ; brut x 100 / 65 535, % entier, brut / 2,55 ; brut / 2,55, tronqué au pour cent |
| Affichée au tableau de bord | dans aucun DID trouvé | loi expérimentale, voir ci-dessous |

La charge utilisateur (`DB` `9002`) est la valeur recommandée : elle se lit directement, avec le pas le plus fin. Ce n'est pas le chiffre du tableau de bord, qui est plus bas quand la batterie est basse et plus haut quand elle est presque pleine.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/levels-dark.svg">
  <img alt="Deux jauges, valeurs calculées avec la loi expérimentale : 97 % utilisateur valent 100 % affichés, 57 % valent 57 %, 10 % valent 7 %. La réelle est de 0 à 5 points au-dessus de l'utilisateur, puis de 1 à 2 en dessous près du plein." src="figures/levels-light.svg" width="400">
</picture>

### Charge affichée (expérimental)

**Cette loi a été ajustée sur une seule voiture.** On ignore si elle dépend de la santé de la batterie, de sa température ou du logiciel : ne pas l'employer sur une autre voiture sans la contrôler. Elle remplace la première version, (utilisateur - 2,9) / 0,95 arrondie, qui donnait environ un demi-point de trop près du vide et atteignait 100 % un peu trop tard.

Le pourcentage du tableau de bord n'a été trouvé dans aucun DID du bus 29 bits, mais sur cette voiture il se calcule à partir de la charge utilisateur :

> affichée = (utilisateur - 3,45) / 0,94, arrondie à l'entier le plus proche et plafonnée à 100

La loi donne le chiffre affiché exact dans les 66 comparaisons faites entre 4 et 99 % affichés. Elle a été ajustée sur celles faites jusqu'au 24 décembre, puis elle a donné d'avance, à un dixième de point près, la charge utilisateur à laquelle le tableau de bord est passé à 100 % le 25 décembre : la formule y arrive un ou deux pas de `9002` après le tableau de bord. Rien n'a été lu sous 4 % affichés. La partie entière de (utilisateur - 2,98) / 0,94 donne les mêmes chiffres : les lectures ne disent pas laquelle des deux la voiture calcule. La charge utilisateur avance par pas de 0,07 point, les dernières décimales n'ont donc pas de sens. Les deux échelles se croisent vers 57 %.

Autrement dit, la voiture garde de chaque côté une marge d'environ 3 points que le tableau de bord ne montre pas : 100 % affichés arrivent vers 97 % de charge utilisateur et, en prolongeant la loi, 0 % affiché vers 3 %. Dans la seule charge complète relevée, une charge lente, le courant a continué une quarantaine de minutes après le passage du tableau de bord à 100 % ; pendant les dix dernières environ, la charge utilisateur était elle aussi à 100 %. Au-delà de 97,5 % environ de charge utilisateur, la formule sans son plafond donne plus de 100. Aucune source ne décrit le rôle exact de cette marge.

### Écart entre réelle et utilisateur

L'écart entre la charge réelle et la charge utilisateur n'est pas constant, et il change de sens. Dans les relevés jusqu'à 80 % environ, la charge réelle est plus haute, de presque rien à quatre ou cinq points ; près du plein, dans la seule charge complète relevée, elle est plus basse d'un à deux points. Le croisement lui-même n'a pas été relevé : il se situe sans doute entre 80 et 88 %. L'écart dépend du niveau de la batterie, et il semble grandir quand la batterie refroidit (probable).

## BMS `DB`

La meilleure source pour la batterie : les valeurs les plus fines, sans retard. Déjà couvert par le signalset OBDb ; le travail a consisté ici à le vérifier sur une voiture de 2026.

| DID | Grandeur | Décodage | Statut | Preuve |
|---|---|---|---|---|
| `9002` | Charge utilisateur | u16 / 100, % | identifié 5 | Recopiée par le superviseur et par le Mode 01 ; ce n'est pas le pourcentage affiché, voir plus haut |
| `9001` | Charge réelle | (u16 - 300) / 100, % | identifié 5 | Le superviseur publie la même valeur (`DA` `3011`) |
| `91C8` | Énergie disponible | u24, Wh | identifié 5 | Suit la charge utilisateur et l'énergie échangée ; augmente avec la température de la batterie. Ce n'est pas une capacité |
| `9003` | État de santé | u16 / 100, % | identifié 4, source seule | Constant dans les relevés, comme attendu sur quelques jours |
| `9005` | Tension du pack | u16 / 10, V | identifié 5 | Égale à la somme des tensions de cellules. Le signalset d'origine utilisait / 100, ce qui est faux pour ce pack |
| `9006` | Somme des tensions de cellules | u32 / 1024, V | identifié 5 | Égale à la somme des 92 cellules. Le signalset d'origine l'appelait une moyenne, avec un autre diviseur |
| `9007`, `9009` | Tension de la cellule la plus haute, la plus basse | u16 / 1024, V | identifié 5 | `9007` égale la plus haute des 92 cellules lues dans le même cycle ; `9009` suit la plus basse, quelques pas au-dessus |
| `9284` | Courant du pack | s32 / 1000, A, positif en charge à l'état brut | identifié 5 | Signe et échelle établis par les compteurs d'énergie, en roulant et dans les deux types de charge |
| `9012` | Température moyenne du pack | u16 / 16 - 40, °C | identifié 5 | Égale à la moyenne des 12 sondes (`9131` à `913C`) |
| `9013`, `9014` | Sonde la plus froide, la plus chaude | u16 / 16 - 40, °C | identifié 5 | Égales au minimum et au maximum des 12 sondes |
| `91CD` | Liquide de la batterie | u16 / 16 - 40, °C | identifié 5 | Son écart avec le pack fixe la vitesse à laquelle le pack se réchauffe ; la place de la sonde vient de la source |
| `9018` | Puissance de charge admise par la batterie | u16 / 100, kW | identifié 5 | La puissance d'une charge rapide se cale dessus ; elle la dépasse parfois de quelques kW dans les premières minutes |
| `91C6`, `91C7` | Résistance interne, en charge et en décharge | u16 / 4, mOhm | identifié 5 | Baisse quand la batterie se réchauffe. La mesure tient l'échelle à 30 % près environ ; le sens vient de la source |
| `925F` | Odomètre recopié par le BMS | u32 / 100, km | identifié 5 | Égal à l'odomètre du superviseur, dix fois plus fin |
| `91CF` | Kilométrage mémorisé par la batterie | (u32 - 0x80000000) / 32, km | probable 4 | Réécrit par paliers et en retard sur l'odomètre. Ne pas l'utiliser comme odomètre |
| `9243` | Énergie entrée dans la batterie pendant les charges, total | u32, Wh | identifié 5 | En alternatif ou en charge rapide ; sa hausse suit tension fois courant intégré sur une charge, sa valeur absolue n'a pas été contrôlée |
| `9245`, `9247` | Énergie déchargée, énergie récupérée en roulant | u32, Wh | identifié 5 | Suivent tension fois courant intégré sur un trajet |
| `9210`, `9215` | Compteurs de charges complètes et partielles, selon la source | compteurs | identifié 4 | `9210` gagne un à la fin de la seule charge suivie jusqu'à la batterie pleine. `9215` gagne un à la fin d'une charge arrêtée avant 100 % et ne bouge pas à la fin de la charge complète : les deux semblent séparer charges complètes et partielles ; mais `9215` avance plus souvent que le compteur de charges du superviseur : ce qu'il compte n'est pas établi |
| `9011` | Tension 12 V | u16 / 1024, V | identifié 5 | L'échelle vient de la source : la mesure seule n'exclut pas tout à fait / 1000 |

Les 92 tensions de cellules et les 12 sondes sont mesurées aussi. L'équilibrage est compté par `9250`, égal à `9252` (voiture endormie) plus `9263` (voiture éveillée) ; l'unité vient de la source. Aucun de ces compteurs n'a bougé pendant la fin d'une charge complète, ni dans les minutes qui ont suivi.

Commandes du signalset d'origine qui ne répondent pas sur la voiture 2026 (`7F 22 31`) : `912E`, `91C9`, `91EF`, `91F0`, `925A`. Quatre autres répondent avec une réponse plus courte que ce qu'attend le signalset : `9129`, `91CC`, `9256`, `927A`.

## Seconde entité du BMS `DC`

Même boîtier que `DB` sous une seconde adresse, avec sa propre référence de logiciel. Elle correspond au LBC2 de la Zoe Ph2 : mesure d'isolement haute tension et un sous-ensemble de la famille `9xxx`. Soixante-sept de ses 93 DIDs ont un nom dans CanZE. Aucun n'a été suivi en direct : quatre d'entre eux (`9007`, `9009`, `9261`, `9262`) ont été comparés à `DB` dans deux sondages, et les noms des autres reposent sur la source ou une norme seule, sauf `920B`, qui n'est qu'une supposition.

## Superviseur `DA`

Le calculateur le plus utile et le plus gros : 1 040 DIDs. Il coordonne la traction et la recharge, et recopie beaucoup de mesures des autres calculateurs, souvent avec moins de décimales. Les tableaux ci-dessous gardent les DIDs utiles ; la fiche [ecu-da-supervisor.md](pids/ecu-da-supervisor.md) les contient tous.

### La batterie vue du superviseur

| DIDs | Grandeur | Décodage | Statut |
|---|---|---|---|
| `026F` ; `01B9` ; `F45B` | Charge utilisateur | brut x 100 / 65 535, % ; % entier ; brut / 2,55, % | identifié 5 |
| `3011` | Charge réelle | brut / 2, % | identifié 5 |
| `02C1` | Tension du pack | brut / 10, V | identifié 5 |
| `1153` ; `01A1` | Réseau haute tension, après les contacteurs : proche de zéro quand ils sont ouverts | brut x 5000 / 65 535, V ; environ brut / 13, V | identifié 5 |
| `03DB` | Courant du pack, positif en charge | (brut - 32 768) / 16,384, A | identifié 5, fortes décharges non contrôlées |
| `F49A` | Tension et courant du pack dans une seule réponse, courant positif en décharge | octets 3-4, u16 / 64, V ; octets 5-6, s16 / 10, A | identifié 5 |
| `02BE`, `02BF` | Tension de la cellule la plus basse, la plus haute | brut / 100, V | identifié 5 |
| `30B4`, `3093`, `30B3` | Sonde la plus froide, moyenne, sonde la plus chaude | brut - 40, °C | identifié 5 |
| `F4B7` | Les trois mêmes températures dans une seule réponse | octets 2, 4 et 3, brut - 40, °C | identifié 5 |
| `30B6`, `3145` | Liquide à l'entrée de la batterie | brut - 40, °C | identifié 5 |
| `0324` | Énergie utilisable à 100 % de charge utilisateur ; augmente avec la température de la batterie | kWh entiers | identifié 5 |
| `30A5` | Puissance de charge que la batterie admet | kW entiers | identifié 5 |
| `0323` | Puissance de régénération admise, copie de la valeur du BMS | brut / 100, kW | probable 4 |

### Conduite

| DIDs | Grandeur | Décodage | Statut |
|---|---|---|---|
| `01F0`, `30CE` ; `11C8` ; `F40D` | Vitesse du véhicule | brut / 100 ; brut / 10 ; km/h entiers, tronqués | identifié 5 |
| `0394` | Vitesse affichée au tableau de bord, environ 1,02 x la vitesse réelle + 2 km/h, avec un plancher à 20 km/h | brut / 100, km/h | identifié 5 |
| `F4A6` ; `F0D0` | Odomètre ; `F0D0` passe un peu en avance au kilomètre suivant | brut / 10, km ; km entiers | identifié 5 |
| `017D` | Compteur de distance | pas de 10 m | identifié 5 |
| `019D` ; `30DC` | Régime du moteur, environ 84 tr/min par km/h, négatif en marche arrière | brut - 32 768 ; signé, tr/min | identifié 5 ; 4 |
| `30C7`, `30C8` | Régime de roue | brut, tr/min | identifié 5 |
| `02A3` ; `02B8` | Couple du moteur, négatif en régénération | signé / 10, Nm ; signé, Nm | identifié 5 |
| `3066` | Couple demandé par le conducteur | signé / 10, Nm | identifié 5 |
| `01BE` ; `01DE` | Limite de couple du moteur : le couple publié à bas régime, puis ce que permet la puissance publiée | brut - 1 024, Nm ; (brut - 32 768) / 32, Nm | identifié 5 |
| `30AF` | Limite de puissance de traction | brut, W | identifié 5 |
| `30B1` | Puissance mécanique du moteur | signé, W | probable 4 |
| `0291` | Décélération, calculée à partir de la vitesse : elle ne voit pas la pente | signé / 10, m/s² | identifié 5 |
| `F449`, `F44A` ; `01EB`, `01EC` | Pédale d'accélérateur, non nulle pied levé | brut / 2,55, % ; pistes brutes | identifié 5 ; 4 |
| `01F5` ; `02A8` ; `02A9` ; `029F` | Pédale d'accélérateur, zéro pied levé | brut / 10, % ; 0 à 250 ; 0 à 255 ; 0 à 100 | probable 4 ; identifié 4 ; identifié 4 ; probable 4 |

### États de la voiture

| DIDs | État | Valeurs | Statut |
|---|---|---|---|
| `012C` | État d'éveil | 0 superviseur endormi, 1 éveillée, 3 prête à rouler | identifié 4 |
| `0193` ; `01BA`, `0219` ; `0349` | Prête à rouler | 4 ; 1 ; 2, sinon 0 | identifié 4 |
| `0319` | Prête à rouler, ou charge active, comme `3050` | 1, sinon 0 | identifié 4 |
| `01C2` ; `02D3` | État d'alimentation : prête, contact mis, coupée. Préférer `02D3` : après certains sommeils, `01C2` lit 0 alors que le contact est encore coupé | 1, 0, 2 ; 6, 3, 2 | identifié 4 |
| `01E8`, `E16A`, `31A7` | Contact mis | 1, sinon 0 | identifié 4 |
| `020D` ; `020F` | Sélecteur R, N, D | 2, 3, 4 ; 1, 2, 3 | identifié 4 |
| `309B` ; `5001` ; `309C` | Rapport engagé (R ou D) ; `309C` est l'inverse | 1 ; 1000 ; 0 | identifié 4 |
| `0296`, bit 4 de `0330` | Frein de parking serré | 1, sinon 0 | identifié 5 ; 4 |
| `01F3`, `026B`, `E10B` ; `026A` ; `03F7` | Pédale de frein appuyée | 1 ; 4 ; 2 | identifié 4 |
| `0338` | Régulateur de vitesse | 0 aucun, 3 sélectionné, 6 en régulation, 4 suspendu | identifié 4 |
| `02C6` ; `032C` | Limiteur de vitesse sélectionné | 1 ; 2, sinon 0 | identifié 4 |
| `0299` ; `0442` | Réponse du groupe motopropulseur : normale, éco, sport | 0, 1, 2 ; 1, 3, 2 | identifié 4 |
| `034C` ; `031E` | Porte du conducteur ouverte ; ceinture du conducteur détachée | 1, sinon 0 | identifié 4 |
| `02D2` | Feux de détresse allumés | 1, sinon 0 | identifié 4 |
| `30A4` | Portes verrouillées récemment : retour à 0 environ deux minutes plus tard, portes toujours verrouillées | 1, sinon 0 | probable 4 |

### Recharge en cours

| DIDs | Grandeur ou état | Décodage | Statut |
|---|---|---|---|
| `3058`, `E147` | Trappe de charge ouverte | 1 ; 10000, sinon 0 | probable 4 |
| `305A` | Prise branchée, et son type | 0 aucune, 1 alternative, 2 rapide | identifié 5 |
| `304B`, `3076` | Charge demandée, attente du programmateur comprise. En alternatif, `304B` reste à 1 après la fin de la charge, jusqu'au débranchement | 1, sinon 0 | probable 4 |
| `3050` | Charge active, alternative ou rapide ; retour à 0 quand le courant s'arrête, prise encore branchée, à la limite réglée par le conducteur comme batterie pleine. Le balayage statique a lu 1 en alternatif, batterie à sa limite, mais le secteur alimentait encore la voiture | 1, sinon 0 | identifié 5 |
| `3088` | Charge rapide active | 1, sinon 0 | identifié 5 |
| `3087` | Charge alternative active | 1, sinon 0 | probable 4 |
| `E187` ; `3055` | Rapport cyclique du signal pilote. En alternatif, le courant annoncé par la borne est le rapport cyclique x 0,6 A (IEC 61851-1) ; environ 5 % en charge rapide | brut / 100, % ; % entier | identifié 5, un seul calibre de borne vu |
| `502C` | Puissance fournie par la borne ou par le secteur | brut / 20, kW | identifié 5 |
| `5023` ; `3049` | Courant fourni par la borne rapide | (brut - 20 000) / 10, A ; A entiers | identifié 5 |
| `304E`, `3052` | Tension et courant du secteur | V entiers, A entiers | identifié 5 |
| `3048` | Puissance de charge prévue ou permise, **pas la puissance reçue** | kW entiers | identifié 5 |
| `F4B3` | Puissance de charge qui entre dans la batterie | octets 2-3, u16 / 20, kW | identifié 4, autres champs non contrôlés |
| `502D` | Puissance disponible pour la charge | brut / 20, kW | probable 4 |
| `502E` | Limite de charge réglée par le conducteur, en pour cent affichés | % entier | identifié 4 |
| `3186` | Limite de décharge du V2L réglée par le conducteur | % entier | identifié 4 |
| `305F` ; `3061` | Énergie chargée, depuis la dernière remise à zéro et totale | kWh entiers ; brut - 0x80000000, kWh | identifié 5 |
| `304C`, `501E`, `501F` ; `5025` à `5027` | Température de la prise alternative ; de la prise rapide | brut - 40, °C | probable 4 |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/charging-dark.svg">
  <img alt="Grille : DIDs 3058, 305A, 304B, 3050 et 30A2 du superviseur, trappe ouverte, prise alternative en attente et en charge, prise rapide en charge et finie." src="figures/charging-light.svg" width="400">
</picture>

`3048` a d'abord été publié ici comme la puissance de charge reçue, ce qui est faux. En charge rapide, c'est la partie entière de la puissance que la batterie admet (`DB` `9018`), même quand la batterie reçoit moins. En charge alternative, il est fixé avant que le courant passe, bien en dessous de cette limite. Pour savoir ce que la batterie reçoit, multiplier sa tension par son courant.

Aucun DID lu à ce jour ne donne le temps restant : `5009` garde seulement la durée estimée au départ.

### Historique des dix dernières charges

Le superviseur garde dix charges, la plus récente en premier. Chaque DID rend une liste de dix valeurs, une par charge. Pendant une charge, la première valeur des listes écrites au début (`01C5`, `01C7`, `01CE`, `01D0`, `01D5`, `01DB`, `5009`) est celle de cette charge, et la première valeur des listes écrites à la fin celle de la précédente.

- **Quand :** début `3063`, fin `3070` (minutes de l'horloge de la voiture, lue en direct en `F0D3` et `015A` : `F0D3` moins la valeur donne l'ancienneté de la charge), durée `3064`, odomètre `306E` ; odomètre au début `01DB`, plus fin, mais certaines entrées lisent zéro ou une valeur proche.
- **Combien :** charge utilisateur au début `3065` et à la fin `306D`, type de prise `30C4` (1 alternative, 2 rapide, 0 quand la voiture alimente un appareil, V2L).
- **À quelle puissance :** disponible au maximum `306B` et en moyenne `306C` ; fournie `5005` et admise par la batterie `5006`, en moyenne.
- **Dans quelles conditions :** sonde la plus chaude de la batterie au début `3068`, point le plus chaud de la prise `3069`, durée estimée au départ `5009`.
- **Depuis la charge précédente :** énergie de traction `01D0`, énergie récupérée `01CE`.
- **Pourquoi elle s'est arrêtée :** `308D`, une hypothèse tirée de peu de cas.

Ces listes racontent les habitudes du propriétaire : ne jamais publier leur contenu.

### Compteurs d'usage

Plusieurs compteurs vont par paires : une valeur récente, qui peut repartir de zéro, et un total. La définition de la conduite en ville et la liste des durées correspondent en partie aux données d'usage du règlement californien 13 CCR 1962.5 ; rien ne dit que ce règlement s'applique à cette voiture.

| DIDs (récent, total) | Compteur | Décodage | Statut |
|---|---|---|---|
| `011C`, `011D` | Temps prête à rouler | brut x 2, s, deux bits de tête masqués | probable 4 |
| `011A`, `011B` | Temps prête et à l'arrêt | brut x 2, s, deux bits de tête masqués | probable 4 |
| `0118`, `0119` | Temps en ville, entre 1,6 et 60 km/h environ | brut x 2, s, deux bits de tête masqués | probable 4 |
| `01E5`, `01E6` | Distance | (brut - 0x80000000) / 1652, km | identifié 5 |
| `305F`, `3061` | Énergie chargée | kWh entiers ; brut - 0x80000000, kWh | identifié 5 |

Hors des paires : `30CF` compte les charges rapides commencées, `30D3` les charges de plus de cinq minutes, `31D8` les mises en route, `016F` les réveils après un sommeil complet, `0432` les secondes passées en traction, et `30BD` range les kilomètres par tranche de vitesse.

### Circuit thermique et réseau 12 V

| DIDs | Grandeur | Décodage | Statut |
|---|---|---|---|
| `F446` ; `02BD` | Température extérieure | brut - 40, °C ; brut x 265 / 65 535 - 60, °C | identifié 5 ; probable 4 |
| `038E` | Pression atmosphérique | brut, hPa | identifié 5, contrôlé à l'arrêt, lit quelques hPa trop bas sur la route |
| `31B3` | Puissance du compresseur de climatisation | brut x 10, W | identifié 5, contrôlé à puissance modérée |
| `30B7` | Puissance du circuit thermique, compresseur et chauffage de la batterie | brut x 0,24, W | probable 4 |
| `31D3` ; `31D6` ; `31D4` | Énergie du compresseur ; du chauffage de la batterie ; du convertisseur 14 V | brut - 0x80000000, J, zéro supposé | probable 4 ; probable 4 ; identifié 5 |
| `31D5` | Énergie du chauffage de l'habitacle ? | brut - 0x80000000, J, zéro supposé | probable 1 |
| `F442` ; `0129`, `0159` | Tension 12 V | brut / 1000, V ; brut / 100, V | identifié 5 ; 5 et 4 |
| `012B`, `012D`, `0138` | Consigne de tension du convertisseur 14 V | brut / 100, V | identifié 5 |
| `013C` ; `0326` | Courant du réseau 14 V ; du convertisseur côté haute tension | A entiers ; brut / 100, A | identifié 5 |
| `0259`, `30BA` | Température de l'électronique de puissance | brut - 40, °C | identifié 5, étage non établi |
| `0401`, `3072`, `E157` | Climatisation en marche, en froid ou en chaud | 40 ; 245 ; 9599, sinon une autre valeur | probable 4 |

Voiture prête, à l'arrêt et hors charge, les compteurs d'énergie du superviseur expliquent ce que débite la batterie à 1 % près environ.

### Les valeurs qui changent de palier avec la vitesse

Quelques DIDs passent d'un palier fixe à un autre quand la voiture accélère ou ralentit. Leur comportement est mesuré ; leur rôle n'est pas établi.

- `10D4` et ses copies (`308C`, `30BC`, `E10D`) : un palier à basse vitesse, un autre au-dessus de 31 km/h environ, retour en dessous de 28 km/h environ. D'autres paliers appartiennent à la charge.
- `E111`, `30EE` (le même divisé par 100) et `025D` : changent à peu près aux mêmes vitesses.
- `E14D`, `E150` : 1 à l'arrêt et à petite vitesse, 0 au-dessus de 20 à 26 km/h environ, retour à 1 vers 10 km/h ; 0 aussi pendant que passe le courant d'une charge rapide.
- `308B` suit `10D4` : 15 sur les deux paliers de roulage, 0 sur les paliers qui appartiennent à la charge.

`10D4` et `E111` sont sans doute des limites du circuit thermique, par exemple le régime d'un compresseur ou d'un ventilateur, abaissé à basse vitesse pour le bruit. L'avertisseur sonore pour les piétons a été examiné comme autre explication et ne convient pas : aucune de ces valeurs n'a de palier propre à la plage de vitesse où ce son est exigé, et cet avertisseur a son propre calculateur (`73F`).

### La même grandeur en Mode 01, sur le superviseur et sur le calculateur source

Une même grandeur se lit souvent à trois endroits. Plusieurs relevés les ont lus dans le même cycle d'interrogation. La référence est le calculateur qui produit la valeur ; l'autre lecture lui est comparée quand les deux sont lues à moins d'une seconde et que la référence est stable. Le retard est le décalage de temps qui donne le meilleur accord, au quart de seconde.

| Grandeur | Référence | Autre lecture | Accord sur les tronçons stables | Retard |
|---|---|---|---|---|
| Charge utilisateur | `DB` `9002` | `DA` `026F` | à 0,05 point près | jusqu'à 0,5 s |
| | | `DA` `01B9` ; `F45B` | arrondie au pour cent ; à 1/255 | |
| | | Mode 01 `5B`, `DB` `F45B` | tronquée au pour cent, puis à 1/255 : jusqu'à 1,3 point trop bas | jusqu'à 1,25 s |
| Charge réelle | `DB` `9001` | `DA` `3011` | arrondie au pour cent (son unité est le demi-point, mais seuls des pour cent entiers ont été lus) | |
| Tension du pack | `DB` `9005` | `DB` `9006` | la même tension, plus fine | aucun |
| | | `DA` `02C1` | à 0,3 V près | non mesurable |
| | | `DA` `F49A` ; Mode 01 `9A` | à 0,3 V près | 0,4 à 1 s ; 0,6 à 1 s |
| Courant du pack | `DB` `9284` | `DA` `F49A` ; Mode 01 `9A` | à environ 1,5 A près, résolution 0,1 A | 0,4 à 1 s ; 0,6 à 1 s |
| | | `DA` `03DB` | la même valeur à l'arrêt et en charge, résolution 0,06 A | non mesuré sur route |
| Vitesse du véhicule | `2D` `4B04` | `DA` `01F0` | la même valeur, sans biais, résolution 0,01 km/h | aucun |
| | | `DA` `F40D` ; Mode 01 `0D` | km/h entiers, tronqués : un demi-km/h trop bas en moyenne | aucun |
| Odomètre | `DB` `925F` | `DA` `F4A6` | la même valeur, à 0,2 km près (résolution 0,1 km) | |
| Températures de la batterie | `DB` `9012`, `9013`, `9014` | `DA` `3093`, `30B4`, `30B3`, `F4B7` | degré entier contre 1/16 de degré | |
| Liquide de la batterie | `DB` `91CD` | `DA` `30B6`, `3145` | degré entier | |
| Puissance de charge admise par la batterie | `DB` `9018` | `DA` `30A5` | kW entiers, arrondis | |
| Énergie chargée, total | `DB` `9243` | `DA` `3061` | kWh entiers contre 1 Wh ; les deux montent ensemble, mais leurs totaux diffèrent d'une constante inexpliquée | |
| État de santé | `DB` `9003` | `DA` `F4B2`, Mode 01 `B2` | pas de 0,4 % contre 0,01 % | |
| Pédale d'accélérateur | `DA` `F449` | Mode 01 `49` | la même valeur | aucun |
| Frein de parking | `DA` `0296` | `2D` `4D11`, `4D12` | le même état ; le calculateur de frein répond mal pendant les charges | |

Ce qui en découle :

- Plus on s'approche de la source, plus la valeur est fine et fraîche. Le Mode 01 n'est jamais meilleur que les deux autres, et souvent moins bon.
- Courant du pack : le lire sur le BMS, juste à côté de la tension. `F49A` et le PID `9A` montrent le même échantillon, renouvelé environ une fois par seconde. Sur route, la puissance tirée de `F49A` s'écarte de plusieurs kW une fois sur dix, et l'énergie d'un trajet était juste dans un relevé et trop basse d'un quart dans un autre : c'est un repli, pas un équivalent.
- `03DB` est le seul autre courant du pack trouvé sur le superviseur. Son échelle est contrôlée à l'arrêt et en charge, pas sur route.
- Vitesse, tension, état de charge, odomètre et températures de la batterie peuvent se lire sur le seul superviseur si le degré entier suffit. L'énergie disponible, un état de santé fin et un courant sans retard n'existent que sur le BMS.
- Le coût d'une lecture ne départage pas le BMS, le superviseur et le chargeur : environ 45 ms chacun, et à peu près autant de plus quand la lecture suivante va à un autre calculateur. Le calculateur de frein demande environ 60 ms. Une requête Mode 01 prend environ 65 ms parmi d'autres du même genre, et 150 à 300 ms entre deux requêtes du service `22`.
- Énergie en charge rapide : le compteur du BMS `9243` monte d'environ 98 % de l'énergie comptée par la borne ; un peu plus de la moitié de l'écart a servi à chauffer la batterie dans les premières minutes. En charge alternative monophasée, il monte d'environ 90 % de l'énergie comptée par le boîtier de charge. Une charge de chaque type a été mesurée ; les premières minutes d'une autre charge alternative donnent à peu près la même part, face à la puissance mesurée par le chargeur.
- Traction : la puissance de la batterie suit le couple multiplié par le régime du moteur à quelques pour cent près, plus les auxiliaires.

### Lectures antérieures corrigées

Des sens publiés ici avant l'analyse croisée de décembre 2026, ou repris d'un autre modèle, que les relevés contredisent. Ils sont gardés parce que les mêmes pièges en attraperont d'autres.

| DIDs | Lecture antérieure | Ce que montrent les relevés |
|---|---|---|
| `DA` `3048` | puissance de charge reçue | puissance prévue ou permise : suit la limite de la batterie en charge rapide |
| `DA` `01B9` | charge affichée, et avant cela une température | charge utilisateur, arrondie au pour cent |
| `DA` `02C5` | contact mis | contact mis avec le régulateur ou le limiteur sélectionné |
| `DA` `0319` | prête à rouler | prête à rouler, ou charge active |
| `DA` `3058` | système de charge éveillé ou charge en cours | trappe de charge ouverte |
| `DA` `3083`, `3089` | session de charge | prise branchée, quel que soit son type |
| `DA` `30A4` | portes verrouillées | portes verrouillées récemment |
| `DA` `0259`, `30BA` | tension 12 V | température de l'électronique de puissance |
| `DA` `1153`, `01A1` ; `DD` `3002`, `5008` | tension de la batterie | tension après les contacteurs, proche de zéro quand ils s'ouvrent |
| `DA` `0324` | température | énergie utilisable à 100 % |
| `DA` `306B`, `306C` | puissance reçue pendant une charge | puissance disponible |
| `DA` `5029`, `502D` | courants de la charge rapide | puissances, par pas de 50 W ; `5029`, une limite, reste une hypothèse |
| `DA` `10D4`, `308C`, `30BC`, `E10D` | seuil lié au roulage | grandeurs à paliers, sans doute du circuit thermique (rôle non établi) |
| `DA` `3042` | courant du pack, dans des listes pour d'autres modèles Renault | autre chose |
| `DA` `E179`, `E17C`, `E17E`, `0196`, `015D` | tension 12 V | aucun ne suit le réseau 12 V |
| `DA` `E14D`, `E150` | véhicule immobile | arrêt et petite vitesse, avec hystérésis |
| `DA` `032F` | frein et sélecteur | champ de bits : neutre, pédale de frein, régulateur ou limiteur sélectionné |
| `DA` `0116` | état simple de la chaîne de traction | charge active dans le premier octet, champ de bits dans le second |
| `DA` `30D3` | nombre de cellules | charges de plus de cinq minutes |
| `DA` et `DF` `F0D3` | « Display_Temperature » dans une autre base | compteur de minutes, le temps absolu de `015A` |
| `DA` `012F`, `0265`, `032D`, `032E`, `03E2` à `03E4`, `03E7`, `03FA`, `0408` | propres à la charge alternative | huit d'entre eux disent que le superviseur est endormi ; `0265` ne suit sa veille qu'en partie ; `012F` n'a pas bougé pendant la charge rapide |
| `DB` `9215` | nombre de charges partielles | compteur lié aux charges, règle non établie |
| `DD` `3005` | 0,1 A par unité | 0,05 A par unité |
| `DD` `3022` | température avec un décalage de 40 | décalage de 52 |
| `DD` `3006`, `3011`, `3024` | puissance du convertisseur, tension 12 V, température du convertisseur | aucun des trois ; `3006` est une tension |
| `DD` `5015`, `5020`, `5001` | charge en cours | secteur présent : aveugles à la charge rapide |
| `2D` `4D1E` | km/h entiers | 0,01 km/h par unité |
| `2D` `4B0E` | pression non signée | signée |
| `DF` `FD80` | masque de DIDs servis | autre chose |

Une valeur qui tombe dans la plage du 12 V, un octet qui égale par hasard le nombre de cellules, un état qui s'accorde avec « véhicule immobile » cinq fois sur six : une seule lecture statique, ou un seul relevé, produit des noms convaincants mais faux.

### Non trouvé sur `DA`

Niveau de régénération, One Pedal, auto hold, angle du volant, feux de croisement, essuie-glaces automatiques, mode de conduite : aucun DID ne suit les actions annoncées, sur route ou à l'arrêt avec une action à la fois. Seule la réponse du groupe motopropulseur du mode de conduite s'y trouve (`0299`, `0442`). Le niveau de régénération se devine par le couple demandé pied levé (`3066`). Les autres calculateurs n'ont presque pas été lus pendant ces essais : le résultat ne vaut donc que pour le superviseur.

Introuvables aussi : le pourcentage du tableau de bord (il se calcule), le temps restant d'une charge, l'autonomie annoncée au conducteur, et une position de stationnement (la voiture n'en a pas ; le frein de parking est l'état le plus proche).

La plupart des DIDs qui restent inconnus n'ont changé dans aucun relevé. Ce sont peut-être des réglages, ou des fonctions que cette voiture n'a pas : rien ne le prouve. Quelques-uns changent sans explication, par exemple `0174`, `01C8`, `0293`, `1243` et `E107`.

## Chargeur et DC/DC `DD`

Sa famille n'est pas celle du chargeur de la Zoe : la plupart des noms publiés sont contredits et aucun n'est confirmé. Le décodage ci-dessous vient des relevés de deux charges alternatives, d'une charge rapide, d'un trajet et d'essais à l'arrêt.

| DIDs | Grandeur | Décodage | Statut |
|---|---|---|---|
| `5000`, `5002` | Tension du secteur, zéro sans secteur | brut / 10, V | identifié 5 |
| `5005` ; `5006` | Courant tiré du secteur, deux mesures | (brut - 32 768) / 50, A | identifié 5 ; probable 4 |
| `5011` ; `5010` | Puissance tirée du secteur, deux lectures | brut - 30 000, W ; brut / 2, W | identifié 5 ; probable 4 |
| `5024` | Fréquence du secteur, zéro sans secteur | brut / 10, Hz | identifié 4 |
| `5032` | Courant maximal annoncé par le signal pilote | brut / 10, A | probable 4 |
| `5009` | Courant de sortie haute tension, valable en charge alternative seulement | brut / 100, A | identifié 5 |
| `3002`, `5008` | Réseau haute tension, après les contacteurs | brut / 10, V | identifié 5 |
| `3032`, `5036` | Haute tension, côté batterie des contacteurs | brut / 10, V | identifié 5 |
| `3004` ; `3005` ; `3013` | Convertisseur 14 V : tension de sortie, courant, puissance | brut / 1000, V ; brut / 20, A ; brut, W | identifié 5 |
| `3010`, `3023` | Tension 12 V, deux autres mesures | brut / 1000, V | identifié 5 |
| `3022`, `3036` | Température d'un étage de l'électronique de puissance | brut / 10 - 52, °C | identifié 5, étage non établi |
| `3020` ; `3021` | Charge active, alternative ou rapide | 132 ; 133 | probable 4 |
| `5001` | État du chargeur | 130 ou 131 secteur présent, 133 ou 134 sinon | probable 4 |
| `5015`, `5020`, `5030` ; `500B` | Secteur présent : aveugles à la charge rapide | 1, sinon 0 (4 pour `5030`) ; 5, sinon 3 | probable 4 |

Dans la seule charge alternative suivie avec le BMS en parallèle, environ 94 % de la puissance tirée du secteur ressort du chargeur côté haute tension ; le convertisseur 14 V prend sa part avant la batterie. Le superviseur et le chargeur s'accordent sur la tension et le courant du secteur, le réseau 14 V, la tension du pack et la puissance de charge.

`5017` et `5025` sont des valeurs nominales, pas des mesures : elles ne changent pas quand le câble est débranché. Aucun DID du chargeur ne réagit à la trappe de charge.

## Onduleur `DF`

Seule la vitesse du véhicule (`F40D`) a été suivie sans interruption. Quelques DIDs ont été lus deux fois dans une session Pelican du 24 décembre, et 41 ont été relus le 25 décembre, à l'arrêt, batterie pleine. Tout le reste vient du scan statique :

- 138 DIDs sont des masques qui listent les DIDs servis.
- Parmi les 135 numéros de DID qu'il partage avec la Zoe Ph2, plus de la moitié ont une autre longueur : les noms de la Zoe ne se transposent pas.
- Les réponses de 4 octets du bloc `E1xx` se lisent souvent comme des flottants IEEE 754 gros-boutistes. `E136` et `E137` décodés ainsi, comme `7091` et `7092` en dixièmes de volt, suivent à deux volts près environ la haute tension lue ailleurs, à mi-charge et batterie pleine ; de quel côté de l'onduleur n'est pas établi. Une partie du bloc au moins est donc déjà en unités physiques.
- `7091` (brut / 10, V) reste un peu en dessous de la tension du pack à trois niveaux de charge éloignés : sans doute la haute tension vue par l'onduleur. `7079`, `707E` et `7082` ont baissé dans les minutes qui ont suivi l'arrêt, comme des températures (vu une fois).
- `015A`, `015B` et `F0D3` contiennent le même temps absolu que sur le superviseur, `F0D0` et `F4A6` le même odomètre, contrôlés dans deux sondages.
- Deux suppositions tirées du seul balayage statique n'ont pas tenu : `FD21` n'est pas la charge utilisateur, et `1009` n'est pas une température.
- Les meilleurs candidats pour un premier relevé en roulant sont les DIDs qui bougeaient déjà entre deux lectures à l'arrêt : des entiers signés de 4 octets qui oscillent autour de zéro, en `7038`, `7039`, `703C` à `703E`, `7049`, `7054` et `7087` à `7089` (courants de phase, couple ou régime). Pour la planification de trajet, le superviseur donne déjà le couple, le régime et la puissance mécanique.

## Système de freinage `2D`

Même famille que le calculateur de frein de la Zoe Ph2 : 93 % des DIDs qu'ils partagent ont la même longueur. Ses noms se transposent avec prudence. Quinze DIDs ont été suivis en direct, dont quatre sur quelques lectures, et treize autres ont été comparés dans deux sondages, avant et après un étalonnage de la surveillance des pneus.

- **Confirmés :** les quatre vitesses de roue `4B00` à `4B03` et la vitesse du véhicule `4B04` (brut / 100, km/h) ; le frein de parking `4D11`, `4D12` (2 serré, 3 desserré) et son témoin `4D1F` ; la vitesse de référence du frein de parking `4D1E` (brut / 100, km/h, et non des km/h entiers) ; la distance depuis le dernier étalonnage de la surveillance des pneus `4C21` (km).
- **Probables :** l'odomètre `4B06`, égal à celui du BMS dans deux sondages ; le temps depuis le dernier étalonnage de la surveillance des pneus `4C20` (jours), et les enregistrements des étalonnages passés (`4C08` à `4C0B`, `4C10` à `4C13`, `4C18` à `4C1A`), qui sont descendus d'une place avec le nouveau ; l'accélération longitudinale `4B07`, un accéléromètre qui voit aussi la pente, dont l'échelle est contrôlée contre la vitesse et dont le zéro ne tombe pas sur le 127 de la source ; la pression de freinage `4B0E`, une valeur signée dont l'échelle en bars vient de la source seule ; la pédale de frein `4B11` (1 enfoncée) ; la force de serrage du frein de parking `4D0B`, `4D0C`, zéro desserré, unité supposée.
- **Écartées :** la formule de la Zoe pour la vitesse de lacet `4B0C`, qui donne une valeur impossible à l'arrêt, et l'échelle de `4C2C`, une part de temps qui dépasserait 100 %.
- **Non mesurés :** les quelque 120 autres noms, qui reposent sur la source seule. Pour 47 d'entre eux, la source donne une liste d'états, et la valeur du balayage complet en fait partie. Dans deux sondages, les alertes de pneus `4C00` à `4C07` ne lisent ni 0 ni 1, et `4C04` à `4C07`, les alertes de fuite lente de la source, ont changé de l'un à l'autre : leur sens n'est pas établi. Les cases d'historique de ces alertes (`4C0C` à `4C0F`, `4C14` à `4C17`, `4C1C` à `4C1F`) portent une valeur de remplissage. Ne prendre aucun de ces DIDs pour une alerte. Le partage entre freinage régénératif et freinage par friction et l'auto hold n'ont pas été cherchés.

Ce calculateur ne répond qu'à une partie des demandes pendant les charges, jusqu'à une sur cinq en charge rapide : ne pas bâtir un affichage de charge dessus.

## Second calculateur thermique `98` et passerelle `D4`

- `98` : 82 DIDs, rôle non établi (pompe à chaleur, circuit thermique de la batterie). Aucune source ouverte ne décrit ce calculateur. Quelques réponses se lisent comme des températures plausibles. L'une d'elles, `301B`, égale la température du liquide lue par le BMS (`DB` `91CD`) à moins d'un degré dans un relevé : sans doute le liquide de la batterie. Aucun autre sens n'a été confirmé en direct.
- `D4` : 118 DIDs. Il est parent de la passerelle sécurisée de la Zoe, qui partage 32 numéros de DID avec lui, mais les longueurs diffèrent souvent et aucun nom n'a été vérifié. Soixante-six de ses réponses longues ont été tronquées pendant le balayage. Aucune mesure attendue.

## Réponses tronquées

Quatre-vingt-dix réponses longues ont été coupées par l'adaptateur pendant le balayage : 66 sur `D4`, 20 sur `DA`, 2 sur `DF`, 2 sur `98`. Pour presque toutes, le début et la fin ont pu être réunis à partir des journaux bruts ; le milieu manque toujours. Le CSV donne la longueur annoncée. Ce qui a pu être lu ne contient rien d'utile à la planification de trajet : la plupart sont presque vides, et le contenu des blocs de 256 octets d'aspect aléatoire n'a pas été examiné.

## Calculateurs 11 bits

L'identification a été lue sur chaque calculateur. Deux ont été balayés, l'un en entier et l'autre en partie, quinze DIDs connus ont été essayés sur un troisième, et rien n'a été suivi en direct. Voir [02-ecus.md](02-ecus.md) et [03-11-bit-bus.md](03-11-bit-bus.md).

## Ce que valent les sources ouvertes sur cette voiture

Presque tout ce qui est publié sur ces calculateurs remonte à une seule source, les définitions de la Zoe Ph2, que CanZE publie et que OBDb, OVMS, WiCAN et les listes d'ABRP réécrivent en partie. Un accord entre ces projets compte pour un seul témoin. Le courant du pack `9284`, absent de CanZE, est l'exception notable.

| ECU | Numéros de DID communs avec la Zoe Ph2 | Même longueur | Verdict |
|---|---|---|---|
| `DB` | 322 | 97 % | même famille |
| `2D` | 160 | 93 % | même famille |
| `DC` | 67 | 91 % | même famille |
| `D4` | 32 | 56 % | parente, noms non vérifiés |
| `DA` | 163 | 52 % | autre famille |
| `DF` | 135 | 43 % | autre famille |
| `DD` | 49 | 39 % | autre famille |
| `98` | 0 | | aucune source |

## Limites de ces résultats

- Une voiture, un niveau de logiciel, trois jours de relevés d'un hiver doux, plus quelques relevés des 24 et 25 décembre (limite du V2L, batterie basse et début d'une charge alternative, deux sessions Pelican, fin d'une charge complète). Les relevés de ces trois jours couvrent des états de charge moyens. Près du vide et batterie pleine, tout a été lu à l'arrêt : dans le premier cas, environ 600 DIDs du superviseur, les tensions des cellules et quelques autres DIDs du BMS ; dans le second, les DIDs du fichier de capteurs complet, en deux lectures courtes. Rien n'a été lu par grand froid, ni à 7 ou 11 kW en alternatif.
- Quatre charges ont été suivies, deux alternatives et deux rapides, dont deux seulement avec le BMS lu en parallèle ; les premières minutes de deux autres charges alternatives ont été lues avec lui le 24 décembre, et la fin de l'une, jusqu'à la batterie pleine, le 25 décembre. Un seul calibre de borne a été vu.
- L'état de santé n'a jamais bougé : son échelle vient d'une source, pas d'une mesure.
- `DC` et `D4` n'ont pas été suivis en direct : quatre DIDs du premier et un du second ont seulement été comparés dans deux sondages. L'onduleur, `98` et le calculateur de frein n'ont été suivis que sur dix, un et 28 DIDs, dont la plupart dans ces deux sondages.
- Chaque DID a été contrôlé contre les relevés qui le contiennent, et un échantillon des conclusions a été rejugé sans accès à celles-ci. Une erreur contenue dans les relevés eux-mêmes échapperait aux deux.
