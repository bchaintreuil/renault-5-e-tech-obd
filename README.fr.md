# Renault 5 E-Tech : ce que dit la prise OBD

*English version: [README.md](README.md)*

Une investigation ouverte des bus de diagnostic de la Renault 5 E-Tech électrique (plateforme AmpR Small, année-modèle 2026, 52 kWh) : quels calculateurs répondent sur la prise OBD, quels identifiants ils laissent lire, et ce que ces identifiants signifient.

Le but est d'aider les propriétaires et les développeurs à comprendre la voiture et de leur fournir un inventaire des paramètres lisibles (PIDs) des huit calculateurs du bus 29 bits, pour des usages comme la planification de trajet, le suivi de la batterie ou des tableaux de bord. Tout ce qui est ici a été obtenu en lecture seule, avec un téléphone et un adaptateur Bluetooth.

## Véhicule étudié

| | |
|---|---|
| Modèle | Renault 5 E-Tech électrique (plateforme AmpR Small) |
| Année-modèle | 2026, avant la mise à jour de gamme annoncée fin août 2026 (appelée « 26a » ici) |
| Finition | techno |
| Batterie et moteur | autonomie confort 52 kWh - 150 ch (110 kW) |
| Marché | France |

La désignation suit l'appellation de Renault (en anglais : « Renault 5 E-Tech electric techno comfort range 52 kWh - 150 hp »). Le niveau de logiciel de chaque calculateur est donné par les références de l'[inventaire des calculateurs](docs/fr/02-ecus.md). La mise à jour de la mi-2026 a apporté plus d'autonomie, que Renault attribue en partie à une optimisation de l'électronique de la batterie : les voitures produites après elle peuvent porter d'autres références de logiciel et répondre différemment. Les autres finitions, les batteries plus petites (autonomie urbaine 40 kWh, et celle de 36,5 kWh à cellules LFP arrivée avec cette mise à jour), les autres marchés et les autres niveaux de logiciel peuvent différer aussi.

## Ce qu'on trouve ici

| | |
|---|---|
| **24 calculateurs** | 8 sur le bus 29 bits, 16 sur le bus 11 bits, avec fonction, fournisseur, références de pièce et de logiciel. Une dix-septième adresse 11 bits répond sans se nommer |
| **2 761 identifiants lisibles, bus 29 bits seulement** | Tous les DIDs qui répondent au service UDS `22` sur les huit calculateurs 29 bits. Les 16 calculateurs du bus 11 bits sont identifiés, mais aucun inventaire de PIDs n'est publié pour eux : un a été balayé en entier et un autre en partie, à l'arrêt seulement |
| **805 identifiés, 518 probables** | Chacun avec son décodage, un indice de certitude et la preuve. 1 438 sont encore inconnus. « Identifié » ne veut pas dire « mesuré » : 532 DIDs ont été suivis en direct ou dans un sondage répété et se comportent comme leur sens le dit, et les remarques signalent un sens qui repose sur une source ou une norme seule |
| **Une méthode** | Comment trouver les calculateurs, balayer les identifiants, et confirmer leur signification par des relevés en roulant et en charge |
| **Des fichiers prêts à l'emploi** | Fichiers de capteurs Car Scanner (essayés sur la voiture étudiée, à l'arrêt), une configuration A Better Routeplanner, un script de sondage du bus 11 bits |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/fr/figures/car-dark.svg">
  <img alt="Petite voiture vue de côté : dix organes numérotés et les adresses des calculateurs liés, listées dans l'inventaire." src="docs/fr/figures/car-light.svg" width="400">
</picture>

## Par où commencer

- Vous voulez voir comment les calculateurs s'organisent : [les schémas](docs/fr/10-architecture.md).
- Vous voulez les valeurs de batterie, de vitesse ou de charge pour une application : les [résultats](docs/fr/04-findings.md), puis la fiche du calculateur dans [docs/fr/pids/](docs/fr/pids/).
- Vous utilisez A Better Routeplanner : [la configuration, pas à pas](docs/fr/07-abrp.md#pas-à-pas), et [un modèle de véhicule à importer](docs/fr/07-abrp.md#modèle-de-véhicule), qui ne demande pas d'adaptateur OBD.
- Vous utilisez Car Scanner : [les fichiers de capteurs](docs/fr/09-car-scanner.md).
- Vous voulez aider, ou décoder une lecture sur votre propre voiture : [le guide du contributeur, étape par étape](docs/fr/11-contributor-guide.md).
- Vous voulez aller plus loin : [méthode](docs/fr/01-method.md), [protocole d'essais](docs/fr/05-test-protocol.md), [outils](docs/fr/06-tools.md), [questions ouvertes](docs/fr/08-open-questions.md).

## Contenu

| Chemin | Contenu |
|---|---|
| [docs/fr/01-method.md](docs/fr/01-method.md) | Périmètre, règles, statuts et indice de certitude, pièges |
| [docs/fr/02-ecus.md](docs/fr/02-ecus.md) | Inventaire des calculateurs des deux bus |
| [docs/fr/03-11-bit-bus.md](docs/fr/03-11-bit-bus.md) | Comment les calculateurs 11 bits ont été trouvés, adresses essayées, calculateurs à ne pas balayer |
| [docs/fr/04-findings.md](docs/fr/04-findings.md) | Ce qui est compris, calculateur par calculateur |
| [docs/fr/05-test-protocol.md](docs/fr/05-test-protocol.md) | Essais à l'arrêt, en charge et sur route |
| [docs/fr/06-tools.md](docs/fr/06-tools.md) | Pelican, Car Scanner, scripts : formats et pièges |
| [docs/fr/07-abrp.md](docs/fr/07-abrp.md) | A Better Routeplanner : mise en place pas à pas avec captures d'écran, configuration, comportement de l'application, modèle de véhicule à importer |
| [docs/fr/08-open-questions.md](docs/fr/08-open-questions.md) | Ce qui reste à faire |
| [docs/fr/09-car-scanner.md](docs/fr/09-car-scanner.md) | Fichiers de capteurs pour Car Scanner : noms, marques, rôles ABRP, ce qui n'a pas été contrôlé |
| [docs/fr/10-architecture.md](docs/fr/10-architecture.md) | Les calculateurs en dessins : par fonction, selon la question, autour du superviseur, le long du chemin de l'énergie |
| [docs/fr/11-contributor-guide.md](docs/fr/11-contributor-guide.md) | Comment trouver, enregistrer, décoder et confirmer une lecture sur votre propre voiture, et par où commencer |
| [docs/fr/history.md](docs/fr/history.md) | Ordre des évènements |
| [docs/fr/pids/](docs/fr/pids/) | Une fiche par calculateur 29 bits, générée à partir du CSV. Aucune fiche pour les calculateurs 11 bits |
| [docs/fr/figures/](docs/fr/figures/) | Les images de ces pages, générées à partir des fichiers CSV |
| [docs/images/abrp/](docs/images/abrp/) | Les captures d'écran de la page ABRP, les mêmes pour les deux langues |
| [docs/en/](docs/en/) | Les mêmes documents en anglais |
| [data/pids-29bit.csv](data/pids-29bit.csv) | L'inventaire des DIDs des huit calculateurs 29 bits (rien pour les calculateurs 11 bits), seule source de leurs statuts |
| [data/ecus.csv](data/ecus.csv) | L'inventaire des calculateurs |
| [data/carscanner/](data/carscanner/) | Fichiers de capteurs pour Car Scanner : capteurs nommés (générés) et valeurs brutes |
| [tools/](tools/) | Scripts de sondage 11 bits, générateurs des fiches, des fichiers de capteurs et des images, scripts d'analyse, contrôle de confidentialité |
| [CONTRIBUTING.fr.md](CONTRIBUTING.fr.md), [AGENTS.md](AGENTS.md) | Comment contribuer ; consignes pour les assistants de programmation IA |

### Colonnes de `data/pids-29bit.csv`

`ecu` (adresse cible), `request_id` (identifiant CAN de la requête), `did`, `length_bytes` (longueur des données de la réponse ; pour les 90 réponses tronquées, la longueur annoncée par le calculateur), `status` (`identified`, `probable`, `unknown`), `confidence` (1 à 5), `evidence` (`measured`, mesuré, `source` ou `hypothesis`, hypothèse, vide quand le sens est inconnu), `meaning_en`, `meaning_fr`, `decoding_en`, `decoding_fr`, `example`, `notes_en`, `notes_fr`. La notation des décodages est expliquée dans la [méthode](docs/fr/01-method.md).

Après une modification du CSV, régénérer les fiches avec `python3 tools/build_sheets.py`, les fichiers Car Scanner avec `python3 tools/build_carscanner.py` et les images avec `python3 tools/build_figures.py`.

## Aucune donnée de la voiture

Ce dépôt décrit un modèle, pas un véhicule. Rien de ce qui a été lu sur la voiture étudiée n'est publié, sauf la plus haute tension de son pack, arrondie, qui décrit la batterie du modèle :

- ni VIN, ni numéro de série, ni position, ni kilométrage, ni compteur, ni historique de charge, ni échantillon de mesure, ni code défaut ;
- la colonne `example` et les exemples des documents utilisent des **valeurs inventées**, choisies seulement pour illustrer une formule ;
- les références de pièces et de logiciels, les codes fournisseurs et les noms réseau des calculateurs sont conservés : ils décrivent le modèle et son niveau de logiciel, et ils aident les autres à vérifier si leur voiture correspond.

Si vous contribuez, appliquez la même règle. Les fichiers de scan bruts et les enregistrements des applications contiennent le VIN, des numéros de série et parfois des positions GPS : ne jamais les committer.

## Lecture seule, à vos risques

La méthode n'envoie que des requêtes de lecture (UDS `22`, `3E 00`, modes OBD-II `01` et `09`). Vous branchez malgré tout un appareil sur votre propre voiture sous votre propre responsabilité. Ne manipulez pas un téléphone en conduisant, et retirez l'adaptateur après chaque séance. Rien ici n'est approuvé par Renault ni par un fournisseur. Les résultats viennent d'une seule voiture et d'un seul niveau de logiciel, et beaucoup d'entrées sont des hypothèses : vérifiez le statut et l'indice de certitude avant de vous fier à une valeur.

## Remerciements

Ce travail s'appuie sur des projets ouverts :

- [OBDb](https://github.com/OBDb), en particulier le signalset Renault R 5 E-Tech, et l'application Pelican de Clutch Engineering. Si vous construisez une application, un outil ou un service à partir de données OBDb, OBDb vous demande de prendre contact avant de publier (par courriel à obdb@clutch.engineering et sur le Discord de Pelican).
- [CanZE](https://github.com/fesch/CanZE), pour les définitions de la Zoe Ph2.
- [ddt4all](https://github.com/cedricp/ddt4all), pour la table d'adressage Renault.
- Les [listes de PIDs d'ABRP](https://github.com/iternio/ev-obd-pids).
- [OVMS](https://github.com/openvehicles/Open-Vehicle-Monitoring-System-3) et [WiCAN](https://github.com/meatpiHQ/wican-fw), dont les définitions Renault ont été comparées aux réponses de cette voiture.
- Car Scanner, pour ses capteurs personnalisés et ses enregistrements CSV.

## Licence

Documentation et données : [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0.txt). Scripts : [MIT](LICENSE-MIT.txt). Voir [LICENSE](LICENSE).

## Contribuer

Les corrections, les confirmations sur d'autres voitures (autres finitions, batteries de 40 et 36,5 kWh, autres niveaux de logiciel) et les nouveaux décodages sont bienvenus par des issues et des pull requests. Lisez d'abord [CONTRIBUTING.fr.md](CONTRIBUTING.fr.md) : il explique la règle de confidentialité, les preuves attendues et la façon de modifier l'inventaire. Le [guide du contributeur](docs/fr/11-contributor-guide.md) montre ensuite comment faire, étape par étape.
