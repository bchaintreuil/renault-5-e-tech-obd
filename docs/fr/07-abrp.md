# A Better Routeplanner (ABRP)

English version: [../en/07-abrp.md](../en/07-abrp.md)

Une configuration fonctionnelle de l'« OBD PID editor » d'ABRP pour la Renault 5 E-Tech (52 kWh, année-modèle 2026), construite à partir des décodages de ce dépôt. Lecture seule (service UDS `22`). Toutes les clés ont été lues dans l'application, voiture à l'arrêt, d'abord hors charge, puis au début d'une charge AC, `soc` avec une équation qui a changé depuis (voir « Comportement de l'application »). Ce que l'application affiche avec cette version en roulant, pendant une charge DC et à la fin d'une charge n'a pas encore été contrôlé (voir « Reste à vérifier »). Pour la saisir dans l'application, suivre [Pas à pas](#pas-à-pas).

## Pas à pas

Comment saisir la [configuration](#configuration) de cette page dans l'application. Les captures ont été prises sur un iPhone en décembre 2026, avec l'application en français : les noms lus à l'écran sont entre guillemets. Les numéros orange sont ceux des étapes. L'heure du téléphone, les identifiants, une autre connexion du véhicule et les valeurs lues sur la voiture sont coupés ou masqués, sauf deux vitesses qui indiquent 0 à l'arrêt. L'interface montrée appartient à la société qui publie ABRP.

### Avant de commencer

- **Un adaptateur Bluetooth Low Energy (BLE).** ABRP ne prend pas en charge le Bluetooth classique et donne [une liste d'adaptateurs](https://abrp.featurebase.app/en/help/articles/7457755-choosing-an-obd-device).
- **La voiture à l'arrêt et allumée,** le téléphone à côté, et l'adaptateur libre : si une autre application comme Car Scanner y est connectée, ABRP ne peut pas s'en servir.
- **La [configuration](#configuration) sous la main.** Copier et coller plutôt que taper : un seul caractère faux suffit à faire échouer une ligne, ou à envoyer une autre requête que celle voulue.
- **Seulement des requêtes de lecture.** L'éditeur prévient que de mauvaises commandes peuvent abîmer la voiture. Dans cette liste, chaque ligne envoyée à la voiture commence par `22`, une requête de lecture ; les lignes qui commencent par `AT` règlent seulement l'adaptateur. Ne pas ajouter une commande que l'on ne comprend pas.

### Connecter l'adaptateur

1. **Ajouter l'adaptateur OBD.** Le brancher sur la prise OBD. Dans ABRP, ouvrir les réglages, choisir le véhicule, puis ses connexions (`Settings`, puis `Edit Connections`, dans l'aide d'ABRP en anglais). Sur la ligne « Adaptateur OBD », toucher « Connecter » et suivre l'application. La ligne doit finir sous « Connexions ajoutées », comme ci-dessous.
2. **Ouvrir « Éditeur OBD PID »,** plus bas sur le même écran, sous « Commandes OBD avancées ».

<img alt="Écran des connexions. 1 : adaptateur OBD, sous les connexions ajoutées. 2 : éditeur OBD PID, sous les commandes OBD avancées." src="../images/abrp/01-connections.png" width="280" align="top">

### Saisir les commandes

3. **« Version du protocole OBD » :** choisir `7`.
4. **« Commande de maintien en direct » :** laisser le champ vide.
5. **« Commandes d'initialisation » :** ajouter les sept lignes de la [configuration](#configuration), dans son ordre, avec « Ajouter une commande ». Si la liste contient déjà d'autres commandes, en faire une capture d'écran, puis les supprimer : « Supprimer la commande » est en bas de chaque fiche.
6. **« Commandes de récupération de données » :** vider la liste de la même façon si elle n'est pas vide, puis ajouter les lignes du tableau placé sous « Boucle » dans la [configuration](#configuration), dans son ordre, comme expliqué plus bas.

<img alt="Écran de l'éditeur, avec les quatre réglages à remplir, numérotés de 3 à 6, et le test, numéroté 7." src="../images/abrp/02-editor.png" width="280" align="top"> <img alt="Deux écrans : le choix du protocole, avec 7 coché parmi 6, 7 et générique, et le champ vide de la commande de maintien." src="../images/abrp/03-protocol-and-keep-alive.png" width="280" align="top"> <img alt="Les sept commandes d'initialisation, de ATZ à ATFCSM1." src="../images/abrp/04-init-commands.png" width="280" align="top">

Le tableau placé sous « Boucle » donne vingt-deux lignes, car chacune de ses deux rangées de commandes `AT` en contient trois, à saisir une par une. L'ordre compte : les lignes `AT` choisissent le calculateur qui répond aux lignes suivantes. Chaque ligne a sa propre fiche, où « Commande OBD » contient la commande :

| Champ de la fiche | Commande `AT` | Commande `22`, type `Number` | Commande `22`, type `Boolean` |
|---|---|---|---|
| Clé de télémétrie | Vide | Colonne « Clé » | Colonne « Clé » |
| Équation | Vide | Colonne « Équation » | Colonne « Équation » |
| Type de données | `Number` | `Number` | `Boolean` |
| Minimum, Maximum | Vides | Colonnes « Min » et « Max » | Absents |
| Associations | 0 | 0 | 0 |

<img alt="Fiche d'une commande AT : seule la commande ATSHDADBF1 est remplie." src="../images/abrp/05-command-at.png" width="280" align="top"> <img alt="Fiche de la commande 2291C8 : clé soe, équation INT24(A:B:C), type Number, minimum 0, maximum 60000." src="../images/abrp/06-command-number.png" width="280" align="top"> <img alt="Fiche de la commande 223050 : clé is_charging, équation A==1, type Boolean, pas de bornes, 0 association." src="../images/abrp/07-command-boolean.png" width="280" align="top">

Aucun bouton ne valide une fiche : revenir à la liste avec la flèche en haut à gauche, et l'application garde ce qui a été saisi. [L'aide d'ABRP](https://abrp.featurebase.app/en/help/articles/2478825-obd-pid-editor) parle d'un bouton « update » (mettre à jour), que l'application utilisée ici en décembre 2026 n'a pas. La configuration entière se sauvegarde à l'étape 10, sur l'écran de test.

Une fois tout saisi, la liste se lit comme ci-dessous (les deux captures se recouvrent), et l'écran de l'éditeur compte 7 commandes d'initialisation et 22 commandes de données.

<img alt="Commandes de données, première partie : de ATSHDADBF1 à ATCRA18DAF1DA." src="../images/abrp/08-data-commands-1.png" width="280" align="top"> <img alt="Commandes de données, seconde partie : de 229284 à 220296, la dernière." src="../images/abrp/09-data-commands-2.png" width="280" align="top">

### Tester, puis sauvegarder

7. **« Identifiant du paramètre de test »** (traduction maladroite de « test PIDs », tester les PIDs), sur l'écran de l'éditeur : le toucher pour ouvrir l'écran de test, « Tester les PID ».
8. **« Démarrer » :** l'application se connecte à l'adaptateur, envoie les commandes d'initialisation, puis les commandes de données. Si la connexion échoue, voir [Si quelque chose ne marche pas](#si-quelque-chose-ne-marche-pas).
9. **Lire le résultat.** Les commandes d'initialisation et de récupération de données doivent indiquer « Réussi ». La commande de maintien indique « Inutile », ce qui est normal puisqu'elle est vide. Faire ensuite défiler « Données TLM analysées » : chacune des seize clés du tableau doit avoir une valeur. L'application ajoute elle-même `power` et `speed`. Comparer `odometer`, `ext_temp` et `soc` avec le tableau de bord ; pour `soc`, un écart d'environ 3 points est normal près du vide et près du plein (voir les notes de la configuration).
10. **« Sauvegarder »,** une fois le test réussi.

<img alt="Écran de test : résultat des trois groupes de commandes (9), journal, valeurs lues, bouton Sauvegarder (10), bouton Démarrer (8). Les identifiants et la tension sont masqués." src="../images/abrp/10-test.png" width="280" align="top">

Ensuite :

- Dans « Données temps réel » du véhicule, les valeurs lues par cette liste doivent porter la mention « OBD », avec un âge récent. D'autres, comme l'autonomie ou la capacité, peuvent venir d'une autre source, et cet écran ne montre pas toutes les clés de la liste.
- « Soumettre la configuration » et « Réinitialiser la configuration » ne sont pas nécessaires.
- La liste est [enregistrée sur le téléphone](https://abrp.featurebase.app/p/enable-obd-pid-editor-in-web-interface-for-protocol-porting), selon l'équipe d'ABRP : s'attendre à la saisir de nouveau sur un autre téléphone.
- Ne pas publier telle quelle une capture du test : son journal montre l'identifiant de l'adaptateur et un numéro de véhicule, et ses valeurs comprennent l'odomètre.
- Retirer l'adaptateur en quittant la voiture. ABRP [prévient](https://abrp.featurebase.app/en/help/articles/8378485-link-your-vehicle-via-an-obd-device) que tous les adaptateurs BLE qu'il connaît acceptent à certains moments la connexion de n'importe quelle personne à proximité.

### Si quelque chose ne marche pas

| Ce que l'on voit | Ce qu'il faut vérifier |
|---|---|
| « Adaptateur OBD » n'est pas proposé | Le véhicule choisi dans ABRP : sans cette ligne, ABRP ne prend pas en charge l'OBD pour lui. L'équipe d'ABRP a [annoncé](https://abrp.featurebase.app/p/obd-support-for-renault-5-e-tech) cette prise en charge pour la Renault 5 en juillet 2025, sans nommer les versions. Sur la voiture étudiée, l'OBD a servi avec un modèle personnalisé, tiré de la Renault 5 E-Tech 52 kWh d'ABRP. L'autre voie est Car Scanner, voir [09-car-scanner.md](09-car-scanner.md) |
| L'adaptateur n'est pas trouvé, ou l'initialisation échoue | La voiture est allumée, l'adaptateur est un modèle BLE, le téléphone autorise ABRP à utiliser le Bluetooth, et aucune autre application n'est connectée à l'adaptateur |
| Le test indique que l'adaptateur n'est pas connecté, alors que « Données temps réel » le montre connecté, avec ses valeurs | Un bug de l'application, vu avec la version 8.0.3 sur un iPhone et [signalé à ABRP](https://abrp.featurebase.app/en/p/obd-pid-editor-unable-to-test-and-save-custom-pids) (un message que les autres utilisateurs ne voyaient pas encore en décembre 2026). L'application semble continuer à lire l'adaptateur en arrière-plan. Débrancher l'adaptateur de la prise OBD, le rebrancher et toucher aussitôt « Démarrer ». Recommencer si nécessaire, jusqu'à ce que le test réussisse : la configuration peut alors être sauvegardée |
| Toutes les valeurs d'un calculateur manquent | Les trois lignes `AT` placées avant elles, et leur ordre |
| Une seule valeur manque | La commande, la clé et l'équation de cette ligne, puis ses bornes |
| L'énergie restante affiche 0 | L'équation de `soe` doit donner des Wh, pas des kWh |
| Les données temps réel suivent encore une équation que l'on a changée | Sauvegarder de nouveau, fermer l'application, la rouvrir et regarder l'équation dans l'éditeur. Cela peut ne pas suffire : [un autre utilisateur](https://abrp.featurebase.app/p/obd-pid-editor-custom-soc-equation-not-applied-during-live) l'a fait, le test montrait la nouvelle équation, et les données temps réel gardaient l'ancienne. Ce signalement n'avait pas de solution en décembre 2026 |

Les deux premières lignes suivent les réponses de l'équipe d'ABRP et [son aide](https://abrp.featurebase.app/en/help/articles/8256644-i-cannot-seem-to-link-my-vehicle-via-obd-what). L'échec de connexion, son contournement et l'énergie à zéro ont été vus sur la voiture étudiée. La dernière ligne suit le signalement vers lequel elle renvoie, et n'a pas été vue sur la voiture étudiée. Les autres lignes se déduisent du fonctionnement de la liste.

## Ce que propose l'éditeur

- La version du protocole OBD (`7`), une commande de maintien, des commandes d'initialisation envoyées une fois à l'adaptateur ELM327, et des commandes de données envoyées en boucle, dans l'ordre.
- Chaque commande de données a une clé de télémétrie, une équation et un type. Un `Number` a aussi un minimum et un maximum ; un `Boolean` n'a ni l'un ni l'autre, et son équation est une condition comme `A==1`. Aucun champ ne désigne le calculateur. Les « associations » remplacent certains résultats de l'équation par une autre valeur ; cette configuration n'en utilise aucune.
- Un bouton d'essai, un bouton « soumettre la configuration » et un bouton « réinitialiser la configuration ». Le bouton pour sauvegarder est sur l'écran de test.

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
- **Les bornes** viennent des caractéristiques publiées du pack (92 cellules NMC en série, moteur de 110 kW, charge DC de 100 kW), avec des marges. Ce ne sont pas des seuils du constructeur. La borne haute de la tension est large exprès : à la fin de la seule charge complète relevée, le pack a atteint environ 396 V, ce qui est une observation, pas une limite publiée par le constructeur.
- **Signe.** `SIGNED` n'est utilisé que pour le courant. La tension et l'odomètre sont non signés.
- **`soc`** reçoit la charge utilisateur du BMS (`9002`), sans correction. Ce n'est pas le pourcentage du tableau de bord, qu'ABRP demande de préférence : aucun des DIDs lus jusqu'ici ne le contient. Sur la voiture étudiée, `9002` donne environ 3 points de plus que le tableau de bord près du vide, reste à un point près environ au milieu de l'échelle (entre 45 et 70 % à peu près), et donne environ 3 points de moins près du plein. ABRP peut donc indiquer qu'il reste quelques pour cent alors que le tableau de bord est proche de 0 : en tenir compte en choisissant le niveau de charge à l'arrivée. La valeur est envoyée telle quelle parce que l'écart n'a été mesuré que sur une voiture, et qu'il peut changer avec la version, l'état de santé, la température ou le logiciel.
- **Pourcentage du tableau de bord, expérimental.** Il peut se calculer à partir de `9002`, et une version antérieure de cette page le faisait. La formule n'a été calée que sur une voiture : elle n'est donc plus recommandée ici. Ce qu'on en sait est dans [04-findings.md](04-findings.md), sous « Charge affichée (expérimental) ».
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
| `is_charging` | `DA` `3050` | Confirmée : 1 pendant deux charges DC et deux charges AC, et pendant les premières minutes de deux autres charges AC, 0 quand le câble est branché en attente d'un départ programmé. Retour à 0 à la fin d'une charge AC, prise encore branchée, à la limite du conducteur comme batterie pleine. Seul le balayage statique, fait avec une charge AC à sa limite et le secteur alimentant encore la voiture, y a lu 1 |
| `is_dcfc` | `DA` `3088` | Confirmée sur deux charges rapides : 1 seulement pendant la charge rapide active. `305A` vaut 2 du branchement au débranchement |
| `is_parked` | `DA` `0296` | Confirmée comme état du frein de parking, ce qui n'est pas tout à fait « garé » |

## Comportement de l'application

Constaté avec la liste ci-dessus, sauf mention contraire. L'équation de `soc` calculait alors le pourcentage du tableau de bord ; la charge utilisateur (`9002`) sans correction n'a servi dans l'application qu'avec la première version de la liste :

- Les commandes AT sont acceptées dans la boucle et la bascule de `DB` vers `DA` fonctionne.
- À l'arrêt et hors charge, le bouton d'essai obtient une valeur pour chacune des seize clés, et les trois clés `Boolean` lisent ce qui est attendu (garée, pas en charge).
- Au début d'une charge AC, le bouton d'essai obtient de nouveau une valeur pour chaque clé : `is_charging` et `is_parked` lisent 1, `is_dcfc` lit 0, et `kwh_charged` avait augmenté depuis le début de la charge. L'application affichait son écran de recharge, mais cet écran avait commencé avant que l'adaptateur soit connecté à l'application, à partir d'une autre source de données : ce que `is_charging` déclenche n'est pas connu.
- L'application affiche `soc`, pas `soc_bms`. Le pourcentage calculé par la formule alors présente dans la liste, révisée depuis, était à moins d'un point du tableau de bord dans les deux comparaisons faites : à un niveau de charge moyen, où la charge utilisateur (`9002`) sans correction l'aurait été aussi, et près du vide, à l'arrivée d'un long trajet, où elle aurait été trop haute d'environ 3 points.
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
4. La formule expérimentale du pourcentage affiché : à d'autres températures, avec d'autres niveaux logiciels et sur d'autres voitures.
5. Le rôle de `soc_bms` et `soc_factor` dans l'application.

## Sources

- Aide d'ABRP, « OBD PID editor » : https://abrp.featurebase.app/en/help/articles/2478825-obd-pid-editor
- Aide d'ABRP, « Link your vehicle via an OBD device » : https://abrp.featurebase.app/en/help/articles/8378485-link-your-vehicle-via-an-obd-device
- Aide d'ABRP, « I cannot seem to link my vehicle via OBD » : https://abrp.featurebase.app/en/help/articles/8256644-i-cannot-seem-to-link-my-vehicle-via-obd-what
- Listes de PIDs d'ABRP, `renault/zoe2.json` comme modèle : https://github.com/iternio/ev-obd-pids
- API Telemetry d'ABRP : https://documenter.getpostman.com/view/7396339/SWTK5a8w
