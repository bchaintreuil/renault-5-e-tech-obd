# A Better Routeplanner (ABRP)

English version: [../en/07-abrp.md](../en/07-abrp.md)

Une configuration fonctionnelle de l'« OBD PID editor » d'ABRP pour la Renault 5 E-Tech (52 kWh, année-modèle 2026), construite à partir des décodages de ce dépôt. Lecture seule (service UDS `22`). Toutes les clés ont été lues dans l'application, voiture à l'arrêt, d'abord hors charge, puis au début d'une charge AC, `soc` avec une équation qui a changé depuis (voir « Comportement de l'application »). Ce que l'application affiche avec cette version en roulant, pendant une charge DC et à la fin d'une charge n'a pas encore été contrôlé (voir « Reste à vérifier »).

## Ce que propose l'éditeur

- La version du protocole OBD (`7`), une commande de maintien, des commandes d'initialisation envoyées une fois à l'adaptateur ELM327, et des commandes de données envoyées en boucle, dans l'ordre.
- Chaque commande de données a une clé de télémétrie, une équation et un type. Un `Number` a aussi un minimum et un maximum ; un `Boolean` n'a ni l'un ni l'autre, et son équation est une condition comme `A==1`. Aucun champ ne désigne le calculateur.
- Un bouton d'essai et un bouton « soumettre la configuration ».

### Clés de télémétrie

D'après la documentation de l'API Telemetry d'ABRP :

| Clé | Unité | Description d'ABRP |
|---|---|---|
| `soc` | % | État de charge, de préférence celui du tableau de bord |
| `power` | kW | Puissance instantanée, positive en sortie de batterie, négative en charge |
| `speed` | km/h | Vitesse du véhicule |
| `is_charging` | 0 ou 1 | 1 pendant la charge |
| `is_dcfc` | 0 ou 1 | 1 pour une charge rapide DC |
| `is_parked` | 0 ou 1 | 1 si P est engagé ou si le conducteur est parti |
| `capacity` | kWh | Capacité utilisable estimée |
| `soe` | kWh | Énergie dans la batterie |
| `soh` | % | État de santé |
| `ext_temp` | °C | Température extérieure |
| `batt_temp` | °C | Température de la batterie |
| `voltage` | V | Tension du pack |
| `current` | A | Courant du pack, même signe que `power` |
| `odometer` | km | Odomètre |

`kwh_charged`, `soc_bms`, `soc_factor`, `batt_temp_min`, `batt_temp_max` et `vehicle_reported_speed` sont proposées par le sélecteur de l'application mais absentes de cette documentation.

Pour son calibrage de la consommation, ABRP demande `speed`, `power` et `is_charging` au moins toutes les 10 s et recommande 5 s. La boucle doit rester courte.

### Équations

`A`, `B`, `C`... sont les octets de données, `A` étant le premier octet après l'écho `62 xx xx`. Une équation ne lit qu'une seule commande. La syntaxe de l'application diffère de celle du README du dépôt de PIDs d'ABRP : l'application utilise `INT16(A:B)`, `INT24(A:B:C)` et `INT32(SIGNED(A):B:C:D)` avec des deux-points.

### Plusieurs calculateurs : des commandes AT dans la boucle

L'en-tête n'est pas un champ de la commande. La liste officielle de la Zoe Ph2 d'ABRP interroge pourtant deux calculateurs en plaçant des commandes AT dans la boucle, et l'éditeur les y accepte sans clé ni équation. L'en-tête, le filtre de réception et l'en-tête de contrôle de flux doivent tous être basculés à chaque changement.

L'adressage fonctionnel avec un filtre de réception large n'a pas été retenu : plusieurs DIDs existent sur plusieurs calculateurs, et rien ne dit qu'ABRP trie les réponses par émetteur.

## Configuration

Protocole : `7`. Commande de maintien : laissée vide.

Initialisation : `ATZ`, `ATE0`, `ATAL`, `ATCP18`, `ATSP7`, `ATFCSD300000`, `ATFCSM1`.

Boucle :

| Commande | Clé | Type | Équation | Min | Max |
|---|---|---|---|---|---|
| `ATSHDADBF1`, `ATCRA18DAF1DB`, `ATFCSH18DADBF1` | | | | | |
| `2291C8` | `soe` | `Number` | `INT24(A:B:C)` | 0 | 60000 |
| `229003` | `soh` | `Number` | `0.01*INT16(A:B)` | 50 | 105 |
| `229012` | `batt_temp` | `Number` | `INT16(A:B)/16-40` | -40 | 80 |
| `229013` | `batt_temp_min` | `Number` | `INT16(A:B)/16-40` | -40 | 80 |
| `229014` | `batt_temp_max` | `Number` | `INT16(A:B)/16-40` | -40 | 80 |
| `229006` | `voltage` | `Number` | `0.0009765625*INT32(A:B:C:D)` | 230 | 420 |
| `229284` | `current` | `Number` | `0.001*INT32(SIGNED(A):B:C:D)*-1` | -400 | 600 |
| `229002` | `soc` | `Number` | `0.01*INT16(A:B)` | -5 | 105 |
| `229243` | `kwh_charged` | `Number` | `0.001*INT32(A:B:C:D)` | 0 | 1000000 |
| `229001` | `soc_bms` | `Number` | `0.01*INT16(A:B)-3` | -5 | 105 |
| `ATSHDADAF1`, `ATCRA18DAF1DA`, `ATFCSH18DADAF1` | | | | | |
| `22F4A6` | `odometer` | `Number` | `0.1*INT32(A:B:C:D)` | 0 | 1000000 |
| `2201F0` | `vehicle_reported_speed` | `Number` | `0.01*INT16(A:B)` | 0 | 200 |
| `22F446` | `ext_temp` | `Number` | `A-40` | -40 | 80 |
| `223050` | `is_charging` | `Boolean` | `A==1` | | |
| `223088` | `is_dcfc` | `Boolean` | `A==1` | | |
| `220296` | `is_parked` | `Boolean` | `A==1` | | |

Notes :

- **`soe` en Wh.** La documentation de l'API dit kWh, mais avec une équation en kWh l'application affiche zéro. Rester en Wh.
- **Les bornes** viennent des caractéristiques publiées du pack (92 cellules NMC en série, moteur de 110 kW, charge DC de 100 kW), avec des marges. Ce ne sont pas des seuils du constructeur. La borne haute de la tension est large exprès : aucune charge complète n'a encore été relevée.
- **Signe.** `SIGNED` n'est utilisé que pour le courant. La tension et l'odomètre sont non signés.
- **`soc`** reçoit la charge utilisateur du BMS (`9002`), sans correction. Ce n'est pas le pourcentage du tableau de bord, qu'ABRP demande de préférence : aucun des DIDs lus jusqu'ici ne le contient. Sur la voiture étudiée, `9002` donne environ 3 points de plus que le tableau de bord près du vide, reste à un point près environ au milieu de l'échelle (entre 45 et 70 % à peu près), et donne environ 2 points de moins près du plein, où la comparaison est indirecte. ABRP peut donc indiquer qu'il reste quelques pour cent alors que le tableau de bord est proche de 0 : en tenir compte en choisissant le niveau de charge à l'arrivée. La valeur est envoyée telle quelle parce que l'écart n'a été mesuré que sur une voiture, et qu'il peut changer avec la version, l'état de santé, la température ou le logiciel.
- **Pourcentage du tableau de bord, expérimental.** Il peut se calculer à partir de `9002`, et une version antérieure de cette page le faisait. La formule n'a été calée que sur une voiture et elle est en cours de révision : elle n'est donc plus recommandée ici. Ce qu'on en sait est dans [04-findings.md](04-findings.md), sous « Charge affichée (expérimental) ».
- **`soc_bms`** reçoit la charge réelle (`9001`). Le rôle de cette clé n'est pas documenté, et l'application affiche `soc`, pas `soc_bms`. Elle peut être omise.
- **`kwh_charged`** reçoit un total qui ne fait que croître : l'énergie qui entre dans la batterie pendant ses charges. Sa hausse a été contrôlée, pas sa valeur absolue. ABRP ne documente pas s'il attend un total ou l'énergie de la session ; un commentaire dans un client tiers, [saic-java-client](https://github.com/SAIC-iSmart-API/saic-java-client), dit « typically a cumulative total, but also supports individual sessions » (en général un total cumulé, mais les sessions sont acceptées). L'énergie ajoutée que l'application affiche pour une charge ne semblait pas en venir dans la seule charge vue avec cette clé (voir « Comportement de l'application »), et aucun autre usage n'est connu. Elle peut être omise.
- **`is_charging`, `is_dcfc`** sont utiles. ABRP demande la première pour calibrer la consommation, même si l'application a montré une charge AC sans elle ; qu'elle distingue la charge DC sans la seconde n'est que déduit. Replis : `DA` `3185` pour la première (1 ou 2), `DA` `305A` égal à 2 pour la seconde. Ne pas utiliser `304B` ni `3048`, qui commencent avant la charge, ni `DD` `5015`, aveugle à la charge DC.
- **`is_parked`** est une approximation : la voiture n'a pas de position P, la liste lit donc le frein de parking. Il vaut 0 à un arrêt court, pied sur le frein, et il a lu une fois 0 frein serré, pendant une longue veille avant la mise du contact ; il lisait 1 dans les trois autres relevés où la voiture dormait. La position du sélecteur est une autre possibilité : `22020D`, équation `A==3` (N, la position de repos de cette voiture). Elle a lu N dans tous les relevés voiture coupée, endormie ou en charge, et D ou R en roulant et aux arrêts en prise. Mais elle prend tout passage par N pour une voiture garée : dans un relevé, elle a lu N pendant quelques secondes au milieu d'une manœuvre, frein de parking desserré. Elle n'a pas été essayée dans l'application, la liste garde donc le frein de parking. La clé peut aussi être omise.
- **`odometer`** est lu sur le superviseur. `DB` `925F` (brut / 100) donne la même valeur et sert de repli. Ne pas utiliser `DB` `91CF` : c'est le kilométrage gardé en mémoire par la batterie, réécrit par paliers et donc en retard sur l'odomètre d'un écart qui varie.
- **`vehicle_reported_speed` plutôt que `speed` :** c'est la clé que les listes Renault d'ABRP utilisent pour la vitesse lue sur la prise. `speed` est alimentée par le GPS du téléphone.

### État de chaque clé

Ce que nos relevés disent de chaque lecture, quoi que l'application en fasse.

| Clé | DID | État |
|---|---|---|
| `soe`, `batt_temp`, `batt_temp_min`, `batt_temp_max` | `DB` `91C8`, `9012` à `9014` | Confirmées : l'énergie suit ce que la batterie échange, les températures égalent la moyenne et les extrêmes des douze sondes |
| `soh` | `DB` `9003` | N'a jamais changé dans nos relevés : son échelle repose donc sur les sources ouvertes |
| `voltage` | `DB` `9006` | Confirmée : égale à la somme des tensions des 92 cellules. `9005` donne la même tension en deux octets |
| `current` | `DB` `9284` | Signe et échelle confirmés par les compteurs d'énergie, en roulant et dans les deux types de charge |
| `soc` | `DB` `9002` | Confirmée comme charge utilisateur, que le superviseur et le Mode 01 recopient. Le tableau de bord suit une autre échelle |
| `kwh_charged` | `DB` `9243` | Sa hausse est confirmée : elle compte l'énergie qui entre dans la batterie pendant une charge, et le compteur du superviseur `DA` `3061` monte avec elle. Sa valeur absolue n'a pas été contrôlée |
| `soc_bms` | `DB` `9001` | Confirmée comme charge réelle : le superviseur publie la même valeur (`DA` `3011`) |
| `odometer` | `DA` `F4A6` | Confirmé : même valeur que `DB` `925F`, et le tableau de bord en montre la partie entière |
| `vehicle_reported_speed` | `DA` `01F0` | Confirmée : égale à la vitesse du calculateur de frein, à 0,01 km/h près. `F40D` n'en est que la partie entière, donc un demi-km/h trop bas en moyenne, pour le même temps de requête |
| `ext_temp` | `DA` `F446` | Confirmée : égale au tableau de bord à un degré près |
| `is_charging` | `DA` `3050` | Confirmée : 1 pendant deux charges DC et deux charges AC, et pendant les premières minutes de deux autres charges AC, 0 quand le câble est branché en attente d'un départ programmé. Dans le balayage statique, fait avec une charge AC à sa limite et la prise encore branchée, elle était encore à 1 (jamais relevé en direct) : ABRP pourrait donc croire que la charge continue |
| `is_dcfc` | `DA` `3088` | Confirmée sur deux charges rapides : 1 seulement pendant la charge rapide active. `305A` vaut 2 du branchement au débranchement |
| `is_parked` | `DA` `0296` | Confirmée comme état du frein de parking, ce qui n'est pas tout à fait « garé » |

## Comportement de l'application

Constaté avec la liste ci-dessus, sauf mention contraire. L'équation de `soc` calculait alors le pourcentage du tableau de bord ; la charge utilisateur (`9002`) sans correction n'a servi dans l'application qu'avec la première version de la liste :

- Les commandes AT sont acceptées dans la boucle et la bascule de `DB` vers `DA` fonctionne.
- À l'arrêt et hors charge, le bouton d'essai obtient une valeur pour chacune des seize clés, et les trois clés `Boolean` lisent ce qui est attendu (garée, pas en charge).
- Au début d'une charge AC, le bouton d'essai obtient de nouveau une valeur pour chaque clé : `is_charging` et `is_parked` lisent 1, `is_dcfc` lit 0, et `kwh_charged` avait augmenté depuis le début de la charge. L'application affichait son écran de recharge, mais cet écran avait commencé avant que l'adaptateur soit connecté à l'application, à partir d'une autre source de données : ce que `is_charging` déclenche n'est pas connu.
- L'application affiche `soc`, pas `soc_bms`. Le pourcentage calculé par la formule alors présente dans la liste, celle qui est en cours de révision, était à moins d'un point du tableau de bord dans les deux comparaisons faites : à un niveau de charge moyen, où la charge utilisateur (`9002`) sans correction l'aurait été aussi, et près du vide, à l'arrivée d'un long trajet, où elle aurait été trop haute d'environ 3 points.
- `soe` ne change pas la capacité que l'application affiche.
- `power` s'affiche sans être attribuée : l'application calcule la tension multipliée par le courant.
- Dans l'historique de l'application, où presque toutes les charges sont antérieures à cette liste, l'énergie ajoutée par une charge est, pour la plupart d'entre elles, la hausse du niveau de charge que l'application a reçu, multipliée par la capacité qu'elle retient pour la voiture, pas une énergie comptée. Une charge a été vue avec `kwh_charged`, alors qu'elle était encore en cours : la valeur affichée était bien inférieure à l'énergie entrée dans la batterie, et correspond mieux à une hausse partielle du niveau de charge qu'au compteur. C'est un indice, pas une preuve.
- Avec la première version de la liste, qui n'avait pas `is_charging`, un graphique de « recharge » est apparu pendant une charge AC, et pas à l'arrêt avec une petite consommation.
- Avec cette même version, la régénération en roulant n'a pas été comptée comme une recharge.

Déduit, non vérifié :

- ABRP détecte la charge par le signe de la puissance, probablement croisé avec la vitesse.
- ABRP distingue la charge AC de la charge DC par la puissance, comparée aux limites du modèle de véhicule.
- `capacity` vient du modèle de véhicule, ou de l'application ABRP installée dans la voiture.

## Clés laissées sans attribution

| Clé | Avis |
|---|---|
| `power`, `speed`, `capacity` | Calculées ou fournies par ABRP |
| `soc_factor` | Présente dans l'éditeur, dans aucune liste officielle ; rôle inconnu |

## Sources comparées dans les relevés

Chaque grandeur a ensuite été comparée sur le superviseur, sur le calculateur qui la produit et en Mode 01, sur la précision, la fiabilité et la rapidité (mesures dans [04-findings.md](04-findings.md)). La configuration ci-dessus en suit le résultat. Le seul choix que cette comparaison a changé est la vitesse, lue maintenant sur `01F0` ; la première version de cette page utilisait `F40D`.

- **Courant, énergie, état de santé, températures de la batterie :** le BMS est la seule source fine. `F49A` sur le superviseur et le PID `9A` du Mode 01 donnent un courant renouvelé une fois par seconde et en retard d'à peu près autant : un repli, pas un équivalent.
- **Charge, tension du pack, odomètre :** plusieurs lectures donnent la même valeur. La plus proche de sa source est la plus fine, pour le même temps de requête.
- **Le Mode 01** n'est jamais le meilleur choix : valeurs tronquées, plus de retard, et 150 à 300 ms par requête quand il alterne avec le service `22`.
- **Coût :** environ 45 ms par lecture et autant à chaque changement de calculateur. La liste ci-dessus demande un changement par boucle dans chaque sens, et prend environ deux secondes dans ABRP, d'après les horodatages d'une seule boucle : il faut à ABRP environ deux fois plus de temps par commande qu'à Car Scanner. C'est moins que les 5 s qu'il recommande.

## Reste à vérifier

1. Dans l'application, une charge DC et la fin d'une charge : `is_charging`, `is_dcfc`, et si ABRP se sert de `kwh_charged` pour quoi que ce soit.
2. Dans l'application, la charge utilisateur (`9002`) sans correction à côté du tableau de bord, près du vide et près du plein, et l'effet de l'écart sur la prévision à l'arrivée.
3. Dans l'application, la vitesse lue sur `01F0` et `is_parked` en roulant, et le sélecteur `020D` à la place du frein de parking pour `is_parked`. Ces DIDs ont été suivis sur route, mais dans Car Scanner et Pelican.
4. La formule expérimentale du pourcentage affiché : sa révision, puis un contrôle près du vide et près du plein, à d'autres températures, avec d'autres niveaux logiciels et sur d'autres voitures.
5. Un relevé de charge complète : la borne de tension de la configuration doit laisser de la place au-dessus de la tension d'un pack plein.
6. Le rôle de `soc_bms` et `soc_factor` dans l'application.

## Sources

- Aide d'ABRP, « OBD PID editor » : https://abrp.featurebase.app/en/help/articles/2478825-obd-pid-editor
- Listes de PIDs d'ABRP, `renault/zoe2.json` comme modèle : https://github.com/iternio/ev-obd-pids
- API Telemetry d'ABRP : https://documenter.getpostman.com/view/7396339/SWTK5a8w
