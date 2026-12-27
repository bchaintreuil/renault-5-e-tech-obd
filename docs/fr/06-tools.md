# Outils

English version: [../en/06-tools.md](../en/06-tools.md)

Tout a été fait avec un téléphone, un adaptateur OBD Bluetooth et quelques scripts. Aucun outil de concession, aucune prise CAN derrière la passerelle.

| Outil | Usage |
|---|---|
| Adaptateur vLinker (jeu de commandes ELM327 v2.3, Bluetooth LE) | Tout l'accès à la prise OBD |
| Pelican (iOS), PID Detector | Balayage exhaustif du service `22` sur chaque calculateur |
| Car Scanner (iOS) | Premier inventaire des calculateurs ; relevés en direct avec des capteurs personnalisés |
| Scripts Python | Sondage 11 bits, analyse des journaux, génération des listes de capteurs et des fiches par calculateur |
| A Better Routeplanner (ABRP) | Usage final : télémétrie en direct pour la planification de trajet, voir [07-abrp.md](07-abrp.md) |

## PID Detector de Pelican

- Balaie un service sur une plage de DIDs, sur les calculateurs qu'il découvre ou sur ceux qu'on sélectionne. Le balayage 29 bits complet (découverte, services `21` et `22` de `0000` à `FFFF`, huit calculateurs) a pris environ sept heures.
- Export : un fichier `.pidinvestigation`, un zip qui contient `configuration.json`, `metadata.json` (liste des balayages), `results.ecumap` (le condensé) et `db.sqlite` (le journal brut).
- **Compter à partir de `db.sqlite`, pas de `results.ecumap`.** Le condensé omet les DIDs dont la réponse longue a été tronquée. Le calculateur envoie quand même la suite d'une telle réponse : ses dernières trames sont journalisées sous la requête suivante, si bien que seul le milieu est perdu. `tools/analysis/pelican_dids.py --tails` réunit les deux bouts. Dans le journal brut, la table `ZCOMMANDRESPONSE` a une ligne par échange ; trier par `ZTIMESTAMP`, pas par clé primaire.
- Pièges de lecture : la commande journalisée porte un chiffre final qui est le nombre de trames attendu (`22F1901`), et une réponse peut commencer par `7F 22 78` (réponse en attente) avant la vraie réponse. Les réponses sur plusieurs trames sont à réassembler (ISO-TP).
- **Vie privée : la table `ZSESSION` et le fichier `metadata.json` contiennent le VIN**, et plusieurs DIDs renvoient des numéros de série ou d'autres numéros propres à une voiture. Outre le VIN (`F190`, `F802`) et le numéro de série (`F18C`), le BMS renvoie des numéros d'identification de la batterie (`DB` `901B`, `901C`, `901D`), la traçabilité de sa carte (`9282` sur `DB` et `DC`) et un identifiant du véhicule (`DB` `925E`) ; le calculateur thermique renvoie un enregistrement qui contient le VIN (`98` `FE08`, et `FE0A`, à côté, est traité de la même façon) ; le calculateur de frein a un enregistrement que les définitions publiées pour la Zoe nomment traçabilité d'un capteur (`2D` `4B3A`) ; la passerelle garde des kilométrages de la voiture (`D4` `0112` et `F1F0`), une trame réseau enregistrée (`0901`), un nombre de nature inconnue (`F1F3`) et treize autres blocs opaques (`1215`, `1220`, `1230`, `1235`, `1240`, `FD10` à `FD16`, `FD20`) ; l'historique d'usage se trouve dans `DB` `91D1`, `91D2`, `91FF` et `926E` à `9278`, dans `2D` `4BA0` à `4BA3` et dans les tables de charge de `DA` ; `DD` `5070` à `5075` sont peut-être propres à une voiture ; et sur la plupart des calculateurs balayés, certains des DIDs `FD00` à `FD04` renvoient 256 octets d'allure aléatoire (clés, signatures ou certificats ?). Les outils masquent tout cela par défaut, sauf les tables de charge de `DA`. Ne jamais publier un fichier d'investigation brut.
- Les sessions de scan s'exportent dans le même schéma (`sessions.scanlogs/db.sqlite`).
- Cadence observée : les commandes placées sous un filtre de débogage pour l'année-modèle du véhicule sont lues par salves toutes les 30 s, quelle que soit la fréquence demandée.

### Signalsets personnalisés : chargés depuis un fork

Pelican peut prendre ses définitions de signaux dans un fork d'un dépôt OBDb (Parameters, Change source), sur la branche par défaut du fork. Le 24 décembre 2026, il a chargé le nôtre : un nouveau fork qui garde le nom du dépôt d'origine, lu par Pelican 5.3. Ce que montrent les exports de deux sessions de scan :

- **Preuve du chargement :** la table `ZSESSIONEVENT` de l'export contient un évènement de type 16 qui nomme le dépôt, le fichier et le commit utilisés. Les requêtes `22` suivent alors le fork. Un mot repère dans le nom d'un signal montre la même chose à l'écran.
- Le fichier contenait 298 commandes, aucune sous un filtre de débogage pour l'année de la voiture. Dans la session la plus longue, chacune a reçu au moins une réponse positive.
- Tout n'est pas lu en permanence. Les 96 commandes des tensions de cellules et la plupart des signaux liés à une métrique de l'application ont été lus en boucle, 108 commandes en tout, à trois cadences : quelques-unes chaque seconde (tension et courant du pack, vitesse, sélecteur), quelques-unes toutes les cinq secondes, les cellules en un bloc une fois par minute. Les autres n'ont été lus que de temps en temps, sans doute pendant qu'ils étaient à l'écran. Une métrique ne garantit rien : bien que lié à la métrique de l'état de charge, `DB` `9002` (charge utilisateur) est resté hors de la boucle, et l'application a continué de lire le PID `5B` du Mode 01. Pour enregistrer un signal sans interruption, le garder à l'écran, et vérifier dans l'export qu'il a été lu.
- Cadence : environ huit lectures par seconde. Pendant la lecture du bloc des cellules, la tension et le courant du pack ne sont pas lus : un trou d'une dizaine de secondes au plus chaque minute, à compter quand on intègre une énergie sur ces relevés.

Un premier essai, le 19 décembre, avait échoué avec un autre fork : ni évènement de chargement ni requête `22` Renault, avec la liste complète de signaux provisoires (environ 1 000 commandes), avec une liste de 23, avec le fichier d'origine plus un seul signal, et avec une branche identique à l'origine. La cause n'a pas été trouvée. Ce fork portait un autre nom que le dépôt d'origine, et `raw.githubusercontent.com` peut servir la version précédente d'un fichier pendant une à quelques minutes après un push, ce qui rend les tests rapides trompeurs. Chercher l'évènement de chargement avant de se fier à un relevé.

## Car Scanner

### Scan des calculateurs

Essaie une liste interne d'adresses (37 en 29 bits et 68 en 11 bits sur ce profil) et nomme ce qui répond. Les noms viennent d'une table interne, souvent héritée de Nissan, et sont faux ou trompeurs pour cinq des treize calculateurs 11 bits. Se fier plutôt à l'identification du calculateur lui-même. Le scan envoie des demandes de session et des services de lecture de défauts en plus des lectures.

### Capteurs personnalisés

L'application importe et exporte les capteurs personnalisés dans un fichier `.csp`, un tableau JSON avec un objet par capteur. Champs qui comptent :

| Champ | Signification |
|---|---|
| `NM`, `SNM` | Nom et nom court |
| `HDR` | En-tête : `DADAF1` adresse le superviseur en 29 bits (octet de priorité `18` implicite) |
| `CMD` | Commande, par exemple `22F449` |
| `FR` | Formule sur les octets de données `A`, `B`, `C`, `D`... |
| `UN` | Code d'unité, de `0` (aucune) à `72`, lu sur l'écran de l'application avec un capteur par code : `1` km/h, `3` km, `6` tr/min, `7` °, `10` V, `13` Nm, `14` %, `15` °C, `17` s, `18` min, `19` mA, `20` m, `26` Ω, `27` kΩ, `28` MΩ, `30` Hz, `36` mm, `42` g (accélération), `43` m/s² (affiché en g), `44` ms, `46` kW, `48` bar, `49` mV, `53` W, `54` h, `57` jours, `59` A, `60` kWh, `61` Wh, `62` Ah, `69` hPa, `71` °/s. Les autres codes sont surtout des unités de moteurs thermiques, des unités impériales et des doublons. Il n'y en a pas pour mΩ, N ni J |
| `MIN`, `MAX` | Bornes d'affichage |
| `SkipCycles` | N - 1 pour la priorité 1/N affichée dans l'éditeur |
| `Id` | Identifiant ; l'import les renumérote |
| `ABRPRole` | Rôle du capteur pour A Better Routeplanner, `0` pour aucun : voir [09-car-scanner.md](09-car-scanner.md) |

Les autres champs ont été recopiés tels quels depuis un capteur exporté par l'application.

Comportement observé :

- Les en-têtes 29 bits fonctionnent. Tous les capteurs importés sont lus, pas seulement ceux visibles à l'écran, à 14 à 22 lectures par seconde dans nos premiers relevés, et à 12 environ en moyenne avec les fichiers nommés, le profil de la voiture étant actif.
- Le profil de base du véhicule continue d'être lu en parallèle tant qu'il n'est pas désactivé ; il prenait l'essentiel de chaque cycle.
- Priorités : nos listes ont utilisé 1/1, 1/4, 1/10, 1/15, 1/25, 1/50, 1/75 et 1/100.
- L'enregistrement est un CSV avec une ligne par lecture ; la colonne de temps est en secondes depuis minuit, heure locale. L'horloge avance sur l'heure vraie d'un écart fixe dans un relevé, de zéro à une minute environ.
- Une ligne contient le résultat de la formule du capteur, pas la réponse : seuls les octets nommés dans la formule sont connus.
- Dans nos fichiers, la réponse à un capteur du profil de base apparaît aussi sous tous les capteurs personnalisés qui ont la même commande, quel que soit leur en-tête. Un capteur personnalisé `010D` envoyé à un calculateur peut donc montrer la réponse d'un autre. Les capteurs du service `22` ne sont pas concernés.
- Deux calculateurs répondent au PID `9A`, `DA` et `DB` ; les valeurs que l'application garde ressemblent à celles du BMS.
- `OBD Module Voltage` est mesuré par l'adaptateur à la prise. Ce n'est pas une réponse de la voiture.
- Les enregistrements peuvent inclure la latitude et la longitude, parfois dans des lignes écrites longtemps après la dernière lecture OBD. Les retirer avant de partager.

Des fichiers aux capteurs nommés, en unités réelles, sont décrits dans [09-car-scanner.md](09-car-scanner.md). Ils ont été essayés dans l'application le 25 décembre 2026, à l'arrêt.

Deux listes de valeurs brutes, pour le travail de décodage, sont aussi fournies dans [`data/carscanner/`](../../data/carscanner/) : `r5-da-raw.csp` (1 028 DIDs du superviseur, plus trois repères du frein) et `r5-dd-raw.csp` (127 DIDs du chargeur). Toutes deux renvoient des valeurs brutes non signées, sur les quatre premiers octets au plus : dans une réponse plus longue, un changement plus loin ne se voit pas (voir la question 12 de [08-open-questions.md](08-open-questions.md)). Elles laissent de côté le VIN (`F190`, `F802`), le numéro de série (`F18C`), l'empreinte de programmation (`F010`, qui contient une partie d'un numéro de série sur le chargeur) et les blocs opaques `FD00` à `FD04`. Il manque aussi à la liste du superviseur la vitesse `F40D`, la température extérieure `F446` et l'odomètre `F4A6`, qui sont dans le fichier nommé complet. Les capteurs s'appellent `ECUDA <DID>` et `ECUDD <DID>`.

## Scripts d'identification 11 bits

[`tools/identify_ecus_11bit/`](../../tools/identify_ecus_11bit/) contient deux versions du même sondage en lecture seule, décrit dans [03-11-bit-bus.md](03-11-bit-bus.md) :

- une version pour ordinateur (Python 3 avec `bleak`, testée sur macOS) ;
- une version iPhone pour Pythonista.

Toutes deux trouvent l'adaptateur en Bluetooth LE, sondent `700`-`7FF`, lisent les DIDs d'identification, puis lisent les PIDs normalisés du Mode 01 en adresse diffusée (`7DF` en 11 bits, puis `18DB33F1` en 29 bits) en notant quel calculateur répond à chacun. Elles écrivent un résumé, trois fichiers CSV et le journal ELM brut. La passe Mode 01 a été ajoutée après le premier passage sur la voiture ; la version iPhone l'a faite depuis, et le superviseur, le BMS et le chargeur ont répondu sur le bus 29 bits. Le VIN et les numéros de série sont masqués par défaut. Les messages et les noms d'options sont en français.

Notes d'écriture :

- Le vLinker expose un port série ELM327 en BLE sur le service `18F0` (notification `2AF0`, écriture `2AF1`). Les scripts essaient d'abord les paires ELM327 connues, puis toutes les autres caractéristiques, jusqu'à ce que `ATI` réponde.
- Un adaptateur déjà connecté à une autre application ne s'annonce plus : fermer d'abord les autres applications.
- Dans la version de Pythonista que nous avons utilisée, `cb.write_characteristic_value` échoue (problème connu, corrigé seulement dans la bêta), donc la version iPhone parle directement à CoreBluetooth par `objc_util`, le module `cb` étant gardé en secours.
- Seule la version iPhone a tourné sur la vraie voiture. La version pour ordinateur n'a été testée qu'en simulation.

## Scripts d'analyse

[`tools/analysis/`](../../tools/analysis/) contient les scripts de l'analyse croisée : ils indexent les relevés Car Scanner et les journaux Pelican, essaient les définitions des sources ouvertes sur les réponses, comparent les calculateurs entre eux et notent ce que l'on sait de chaque DID. Ils ne lisent que des fichiers déjà enregistrés, masquent les réponses privées, refusent d'écrire dans le dépôt et tournent sur des données inventées avec `--self-test`. Leur [README](../../tools/analysis/README.fr.md) dit ce que fait chacun et ce qu'il nous a appris.

## Générateur de fiches

[`tools/build_sheets.py`](../../tools/build_sheets.py) lit `data/pids-29bit.csv` et écrit les seize pages par calculateur (anglais et français). Bibliothèque standard seulement. Modifier le CSV, jamais les pages générées.

## Générateur des fichiers Car Scanner

[`tools/build_carscanner.py`](../../tools/build_carscanner.py) écrit les quatre fichiers de capteurs nommés de `data/carscanner/` à partir du même CSV et des tables de `data/carscanner/tables/`. Bibliothèque standard seulement. Le lancer après toute modification du CSV ou des tables, voir [09-car-scanner.md](09-car-scanner.md).

## Générateur d'images

[`tools/build_figures.py`](../../tools/build_figures.py) écrit les images SVG de `docs/en/figures/` et `docs/fr/figures/`, en version claire et sombre, à partir de `data/pids-29bit.csv` et de `data/ecus.csv`. Bibliothèque standard seulement. Le lancer après toute modification de ces deux fichiers, ou de la section sur les trois charges de [04-findings.md](04-findings.md). Il s'arrête quand une adresse, un total ou l'exemple de la question ne leur correspond plus, ou quand la loi de la charge affichée change dans cette section (version anglaise). Les noms des calculateurs, la grille sur la recharge et, pour les trois charges, l'écart entre réelle et utilisateur, ses zones et les marges sont écrits dans le script : les contrôler à la main.

## Contrôle de confidentialité

[`tools/check_privacy.py`](../../tools/check_privacy.py) lit des fichiers, des modifications indexées ou des commits et refuse ce qui ressemble à des données d'une voiture. Bibliothèque standard seulement, avec une option `--self-test` qui travaille sur des valeurs inventées.

- Sans aucune donnée privée, il reconnaît les mots en forme de VIN (y compris écrits en octets hexadécimaux), les réponses aux identifiants cités plus haut comme privés, les plaques d'immatriculation françaises, les coordonnées et les adresses électroniques. Une plaque en minuscules n'est reconnue que si elle est écrite avec des tirets. Les mots en forme de code défaut et les fichiers binaires sont signalés pour relecture.
- Avec `--patterns`, il cherche aussi ce que vous listez dans un fichier privé gardé hors du dépôt : votre VIN, vos numéros de série, votre plaque, des noms, des lieux et des valeurs lues sur votre voiture. `--harvest` construit un tel fichier à partir des tables écrites par les scripts d'analyse.
- `--staged` lit ce que vous vous apprêtez à committer, `--range main..HEAD` lit les messages de commit et les lignes ajoutées, `--rev` lit une révision entière. Le texte trouvé est masqué dans le rapport, sauf avec `--show`.
- C'est un filet, pas une preuve. Une valeur courte, arrondie ou reformulée passe au travers, et un exemple inventé peut tomber par hasard sur une valeur réellement lue. Relisez aussi votre diff.

## Références ouvertes utilisées

- Signalsets OBDb : https://github.com/OBDb (Renault R 5 E-Tech, Zoe, Megane E-Tech, Captur, Scenic, Nissan Ariya, Qashqai, Leaf)
- CanZE : https://github.com/fesch/CanZE
- ddt4all : https://github.com/cedricp/ddt4all
- Listes de PIDs d'ABRP : https://github.com/iternio/ev-obd-pids
- OVMS, module de la Zoe Ph2 : https://github.com/openvehicles/Open-Vehicle-Monitoring-System-3
- Profils de véhicules WiCAN : https://github.com/meatpiHQ/wican-fw
- ISO 14229 (UDS), ISO 15765-2 (ISO-TP), SAE J1979 (OBD-II)
