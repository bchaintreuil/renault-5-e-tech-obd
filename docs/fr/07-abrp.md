# A Better Routeplanner (ABRP)

English version: [../en/07-abrp.md](../en/07-abrp.md)

Une configuration fonctionnelle de l'« OBD PID editor » d'ABRP pour la Renault 5 E-Tech (52 kWh, année-modèle 2026), construite à partir des décodages de ce dépôt. Lecture seule (service UDS `22`).

## Ce que propose l'éditeur

- La version du protocole OBD (`7`), une commande de maintien, des commandes d'initialisation envoyées une fois à l'adaptateur ELM327, et des commandes de données envoyées en boucle, dans l'ordre.
- Chaque commande de données a une clé de télémétrie, une équation, un type (`Number` ou `Boolean`), un minimum et un maximum. Aucun champ ne désigne le calculateur.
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

Initialisation : `ATZ`, `ATE0`, `ATAL`, `ATCP18`, `ATSP7`, `ATFCSD300000`, `ATFCSM1`.

Boucle :

| Commande | Clé | Équation | Min | Max |
|---|---|---|---|---|
| `ATSHDADBF1`, `ATCRA18DAF1DB`, `ATFCSH18DADBF1` | | | | |
| `2291C8` | `soe` | `INT24(A:B:C)` | 0 | 60000 |
| `229003` | `soh` | `0.01*INT16(A:B)` | 50 | 105 |
| `229012` | `batt_temp` | `INT16(A:B)/16-40` | -40 | 80 |
| `229013` | `batt_temp_min` | `INT16(A:B)/16-40` | -40 | 80 |
| `229014` | `batt_temp_max` | `INT16(A:B)/16-40` | -40 | 80 |
| `229006` | `voltage` | `0.0009765625*INT32(A:B:C:D)` | 230 | 400 |
| `229284` | `current` | `0.001*INT32(SIGNED(A):B:C:D)*-1` | -400 | 600 |
| `229002` | `soc` | `0.01*INT16(A:B)` | -5 | 105 |
| `ATSHDADAF1`, `ATCRA18DAF1DA`, `ATFCSH18DADAF1` | | | | |
| `22F4A6` | `odometer` | `0.1*INT32(A:B:C:D)` | 0 | 1000000 |
| `22F40D` | `vehicle_reported_speed` | `A` | 0 | 255 |
| `22F446` | `ext_temp` | `A-40` | -40 | 80 |

Notes :

- **`soe` en Wh.** La documentation de l'API dit kWh, mais avec une équation en kWh l'application affiche zéro. Rester en Wh.
- **Les bornes** viennent des caractéristiques publiées du pack (92 cellules NMC en série, moteur de 110 kW, charge DC de 100 kW), avec des marges. Ce ne sont pas des seuils du constructeur.
- **Signe.** `SIGNED` n'est utilisé que pour le courant. La tension et l'odomètre sont non signés.
- **`soc`** utilise la charge utilisateur (`9002`), pas la charge réelle (`9001`). Ce n'est pas non plus le pourcentage du tableau de bord : la voiture garde une marge de sûreté des deux côtés, environ 3 points en bas et 2 en haut, si bien que le tableau de bord affiche un peu moins près du vide et un peu plus près du plein. ABRP demande de préférence le chiffre du tableau de bord. Aucun DID ne le donne, mais il se calcule : affichée = (utilisateur - 2,9) / 0,95, contrôlé jusqu'à 10 % affichés environ (voir [04-findings.md](04-findings.md)). Une équation bâtie sur cette loi n'a pas encore été essayée dans l'application.
- **`odometer`** est lu sur le superviseur. `DB` `925F` (brut / 100) donne la même valeur et sert de repli. Ne pas utiliser `DB` `91CF` : c'est le kilométrage gardé en mémoire par la batterie, réécrit par paliers et donc en retard sur l'odomètre d'un écart qui varie.
- **`vehicle_reported_speed` plutôt que `speed` :** c'est la clé que les listes Renault d'ABRP utilisent pour la vitesse lue sur la prise. `speed` est alimentée par le GPS du téléphone.

### État de chaque clé

| Clé | DID | État |
|---|---|---|
| `soe`, `batt_temp`, `batt_temp_min`, `batt_temp_max` | `DB` `91C8`, `9012` à `9014` | Confirmées : l'énergie suit ce que la batterie échange, les températures égalent la moyenne et les extrêmes des douze sondes |
| `soh` | `DB` `9003` | N'a jamais changé dans nos relevés : son échelle repose donc sur les sources ouvertes |
| `voltage` | `DB` `9006` | Confirmée : égale à la somme des tensions des 92 cellules. `9005` donne la même tension en deux octets |
| `current` | `DB` `9284` | Signe et échelle confirmés par les compteurs d'énergie, en roulant et dans les deux types de charge |
| `soc` | `DB` `9002` | Confirmée comme charge utilisateur, que le superviseur et le Mode 01 recopient ; le pourcentage affiché s'en déduit par le calcul |
| `odometer` | `DA` `F4A6` | Confirmé : même valeur que `DB` `925F`, et le tableau de bord en montre la partie entière |
| `vehicle_reported_speed` | `DA` `F40D` | Confirmée comme partie entière de la vitesse du calculateur de frein, donc un demi-km/h trop bas en moyenne. `DA` `01F0` donne la même vitesse à 0,01 km/h près pour le même temps de requête |
| `ext_temp` | `DA` `F446` | Confirmée : égale au tableau de bord à un degré près |

## Comportement de l'application

Constaté :

- Les commandes AT sont acceptées dans la boucle et la bascule de `DB` vers `DA` fonctionne.
- `power` s'affiche sans être attribuée : l'application calcule la tension multipliée par le courant.
- Un graphique de « recharge » apparaît pendant une charge AC sans aucune clé `is_charging`, et n'apparaît pas à l'arrêt avec une petite consommation.
- La régénération en roulant n'est pas comptée comme une recharge.

Déduit, non vérifié :

- ABRP détecte la charge par le signe de la puissance, probablement croisé avec la vitesse.
- ABRP distingue la charge AC de la charge DC par la puissance, comparée aux limites du modèle de véhicule.
- `capacity` vient du modèle de véhicule.

## Clés laissées sans attribution

| Clé | Candidat | Avis |
|---|---|---|
| `is_charging` | `DA` `3050`, équation `A` ; à défaut `DA` `3185` (1 ou 2) | Confirmé : 1 pendant deux charges DC et deux charges AC, 0 câble branché en attente d'un départ programmé. Il reste à 1 quand la batterie a atteint sa limite et que la prise est encore branchée : ABRP pourrait donc croire que la charge continue. Pas `304B` ni `3048`, qui commencent avant la charge, ni `DD` `5015`, aveugle à la charge DC. Utile mais pas nécessaire, l'application détecte déjà la charge |
| `is_dcfc` | `DA` `3088`, équation `A` ; à défaut `305A` égal à 2 | Confirmé sur deux charges rapides : `3088` ne vaut 1 que pendant la charge rapide active, `305A` vaut 2 du branchement au débranchement |
| `is_parked` | `DA` `0296` (frein de parking) | La voiture n'a pas de position P : le frein de parking n'est qu'une approximation de « garé », et vaut 0 à un arrêt court, pied sur le frein. À n'utiliser que comme contournement explicite |
| `kwh_charged` | `DB` `9243` | Énergie chargée cumulée, recoupée avec le compteur du superviseur `DA` `3061` : elle compte l'énergie qui entre dans la batterie pendant une charge. Ce qu'ABRP attend n'est pas documenté, un total ou l'énergie de la session : laissée vide |
| `power`, `speed`, `capacity` | aucun | Calculées ou fournies par ABRP |
| `soc_bms`, `soc_factor` | aucun | Présentes dans l'éditeur, dans aucune liste officielle ; rôle inconnu |

## Sources comparées dans les relevés

Chaque grandeur a ensuite été comparée sur le superviseur, sur le calculateur qui la produit et en Mode 01, sur la précision, la fiabilité et la rapidité (mesures dans [04-findings.md](04-findings.md)). Les choix de la configuration ci-dessus tiennent, avec une exception : pour la vitesse, `01F0` avec l'équation `0.01*INT16(A:B)` vaut mieux que `F40D`. La configuration n'a pas été modifiée, parce que la nouvelle ligne n'a pas été essayée dans l'application.

- **Courant, énergie, état de santé, températures de la batterie :** le BMS est la seule source fine. `F49A` sur le superviseur et le PID `9A` du Mode 01 donnent un courant renouvelé une fois par seconde et en retard d'à peu près autant : un repli, pas un équivalent.
- **Charge, tension du pack, odomètre :** plusieurs lectures donnent la même valeur. La plus proche de sa source est la plus fine, pour le même temps de requête.
- **Le Mode 01** n'est jamais le meilleur choix : valeurs tronquées, plus de retard, et 150 à 300 ms par requête quand il alterne avec le service `22`.
- **Coût :** environ 45 ms par lecture et autant à chaque changement de calculateur. La liste ci-dessus demande un changement par boucle dans chaque sens, et devrait prendre bien moins d'une seconde : une estimation tirée des relevés Car Scanner, pas une mesure dans ABRP.

## Reste à vérifier

1. Dans l'application, la vitesse lue sur `01F0` et le pourcentage affiché calculé à partir de `9002`.
2. La loi du pourcentage affiché sous 10 % environ.
3. Un relevé de charge complète : la borne de tension de la configuration doit laisser de la place au-dessus de la tension d'un pack plein.
4. Le rôle de `soc_bms`, `soc_factor` et `kwh_charged` dans l'application.

## Sources

- Aide d'ABRP, « OBD PID editor » : https://abrp.featurebase.app/en/help/articles/2478825-obd-pid-editor
- Listes de PIDs d'ABRP, `renault/zoe2.json` comme modèle : https://github.com/iternio/ev-obd-pids
- API Telemetry d'ABRP : https://documenter.getpostman.com/view/7396339/SWTK5a8w
