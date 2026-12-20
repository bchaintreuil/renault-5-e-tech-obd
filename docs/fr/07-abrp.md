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
- **`soc`** utilise l'état de charge utilisateur (`9002`), proche du tableau de bord, pas le SOC réel (`9001`), qui lit quelques points de plus.
- **`odometer`** est lu sur le superviseur. `DB` `925F` (brut / 100) donne la même valeur et sert de repli. Ne pas utiliser `DB` `91CF` : c'est le kilométrage du pack, en retard sur l'odomètre d'un écart constant.
- **`vehicle_reported_speed` plutôt que `speed` :** c'est la clé que les listes Renault d'ABRP utilisent pour la vitesse lue sur la prise. `speed` est alimentée par le GPS du téléphone.

### État de chaque clé

| Clé | DID | État |
|---|---|---|
| `soe`, `soh`, `batt_temp`, `batt_temp_min`, `batt_temp_max` | `DB` `91C8`, `9003`, `9012` à `9014` | Répondent sur la voiture 2026, valeurs cohérentes avec l'affichage et avec d'autres applications |
| `voltage` | `DB` `9006` | Cohérente avec la tension du pack du Mode 01 et avec le superviseur |
| `current` | `DB` `9284` | Signe confirmé en roulant ; en charge AC et DC il est confirmé indirectement par le courant du Mode 01 |
| `soc` | `DB` `9002` | Cohérent avec l'état de charge affiché |
| `odometer` | `DA` `F4A6` | Confirmé sur trois trajets |
| `vehicle_reported_speed` | `DA` `F40D` | Confirmée face à la vitesse du calculateur de frein, résolution de 1 km/h ; comparaison au compteur du tableau de bord encore à faire |
| `ext_temp` | `DA` `F446` | Plausible ; pas encore comparée au tableau de bord au même moment |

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
| `is_charging` | `DA` `3050`, équation `A` | Probable : 1 tant que le courant de charge circule sur deux charges DC et deux charges AC, 0 câble branché en attente d'un départ programmé. Pas `304B`, déjà à 1 en attente. Utile mais pas nécessaire, l'application détecte déjà la charge |
| `is_dcfc` | `DA` `305A`, bit 1 | Hypothèse : une seule charge rapide observée |
| `is_parked` | `DA` `0296` (frein de parking) | La voiture n'a pas de position P : le frein de parking n'est qu'une approximation de « garé ». À n'utiliser que comme contournement explicite |
| `kwh_charged` | `DB` `9243` | Énergie chargée cumulée, recoupée avec le compteur du superviseur `DA` `3061`. Ce qui est compté exactement (énergie prise voiture branchée hors session ?) reste ouvert |
| `power`, `speed`, `capacity` | aucun | Calculées ou fournies par ABRP |
| `soc_bms`, `soc_factor` | aucun | Présentes dans l'éditeur, dans aucune liste officielle ; rôle inconnu |

## Sources comparées sur route

La configuration ci-dessus est antérieure à un relevé sur route qui a comparé chaque grandeur sur le superviseur, sur le calculateur qui la produit et en Mode 01 ([04-findings.md](04-findings.md)). Elle n'a pas encore été révisée. En bref : vitesse, tension du pack, état de charge, kilométrage et température batterie se lisent de la même façon sur le superviseur que sur le BMS, donc le BMS n'est nécessaire que pour le courant, l'énergie et l'état de santé ; `01F0` donne la vitesse à 0,01 km/h là où `F40D` donne des km/h entiers. Un relevé de charge rapide et un relevé de charge alternative ont ensuite tranché les candidats ci-dessous pour `is_charging` (`3050` vaut 1 tant que le courant circule et 0 en attente d'un départ programmé), `is_dcfc` (`305A` vaut 2 du branchement au débranchement) et `kwh_charged` (`9243` compte l'énergie qui entre dans la batterie).

## Reste à vérifier

1. `vehicle_reported_speed` face au compteur à vitesse stabilisée.
2. `ext_temp` face au tableau de bord, à deux moments d'une journée.
3. Une charge complète : tension du pack à 100 %, compteurs de charge avant et après.
4. Le comportement de l'application pendant une charge rapide DC.

## Sources

- Aide d'ABRP, « OBD PID editor » : https://abrp.featurebase.app/en/help/articles/2478825-obd-pid-editor
- Listes de PIDs d'ABRP, `renault/zoe2.json` comme modèle : https://github.com/iternio/ev-obd-pids
- API Telemetry d'ABRP : https://documenter.getpostman.com/view/7396339/SWTK5a8w
