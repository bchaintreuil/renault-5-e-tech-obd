# Bus 11 bits : trouver les calculateurs

English version: [../en/03-11-bit-bus.md](../en/03-11-bit-bus.md)

Le bus 29 bits s'énumère facilement : 256 adresses cibles, une adresse de réponse pour chacune. Le bus 11 bits non, parce que l'identifiant de réponse d'un calculateur ne se déduit pas de son identifiant de requête. Cette page explique comment les 16 calculateurs 11 bits identifiés, et un répondeur non identifié, ont été trouvés, quelles adresses ont été essayées, et ce qui reste. L'inventaire qui en résulte est dans [02-ecus.md](02-ecus.md).

## Point de départ

Car Scanner essaie une liste interne de 68 paires requête/réponse à 500 kbit/s. Treize répondent sur cette voiture (les 55 muettes sont en annexe). Le PID Detector de Pelican, avec les mêmes treize paires, lit sans difficulté leurs DIDs d'identification (`22 F180` à `F1A0`).

## Tables de référence

1. La table d'adressage Renault de ddt4all (`projects.json`) : environ 140 entrées 11 bits pour le projet X1316 « Renault R5 (EV) », presque toutes communes à tous les projets Renault. Elle donne, pour chaque adresse fonctionnelle Renault, les identifiants de requête et de réponse et un sigle.
2. Les fichiers `_Ecus.csv` de CanZE (Zoe, Zoe Ph2, Twingo 3 Ph2).
3. Les en-têtes utilisés dans les dépôts OBDb voisins (Zoe, Mégane E-Tech, Dacia Spring, Clio, Twingo, Leaf).

Les sigles Renault de ces tables sont plus fiables que les noms Car Scanner, mais ils décrivent ce à quoi une adresse est réservée, pas ce qui est monté. Seule l'identification du calculateur lui-même tranche.

Convention observée : réponse = requête + `0x20` pour la plupart des adresses de `700`-`75F` et `780`-`79F`, requête + `8` pour `7E0`-`7E7`, et des paires irrégulières ailleurs (`70C`/`700`, `723`/`735`, `73F`/`761`, `7CA`/`7DA`, `7DC`/`7DD`).

## Paires candidates

Construites en prenant les tables de référence, en retirant les 68 paires que Car Scanner avait essayées, et en retirant les paires dont un identifiant est sous `0x700` (entrées Daimler/Smart de la table, hors de la plage de diagnostic Renault). Nous déconseillons d'émettre sous `0x700` : ces identifiants peuvent être ceux de trames fonctionnelles.

### Lot 1 : jamais essayées, plausibles sur cette voiture

| Requête | Réponse | Sigle Renault | Fonction attendue | Résultat |
|---|---|---|---|---|
| `7C5` | `7C4` | e-shifter | Sélecteur de marche sur la colonne de direction | muette |
| `786` | `7A6` | DMS | Sélecteur de modes de conduite | muette |
| `7D8` | `7C8` | PLC-PLGW | Modem CPL de charge | **trouvée** |
| `746` | `726` | SCCM | Module de colonne de direction (commodos). Car Scanner a essayé `746` en écoutant `783` | muette |
| `7AA` | `7AD` | WCGS | Chargeur de téléphone à induction | **trouvée** (second passage seulement) |
| `714` | `734` | MIU | Unité multimédia | **trouvée** |
| `708` | `728` | DIU-MID | Afficheur du conducteur | muette |
| `756` | `776` | Supervisor-DCDC | Alias 11 bits du chargeur/DCDC vu en `DD` | muette |
| `719` | `739` | VCCU | Contrôleur de charge du véhicule | muette |
| `75A` | `77E` | PEB | Alias 11 bits de l'onduleur `DF` | muette |
| `785` | `7A5` | INSULATOR | Passerelle CAN1-CAN2 | muette |
| `78A` | `7D7` | CSHV | Sécurité haute tension à l'arrêt | muette |
| `788` | `7A8` | SR | Enregistreur de données d'évènement | muette |
| `7C7` | `7D3` | SIB | Boîtier d'interface sécurisé | muette |
| `70B` | `72B` | DDR | Enregistreur de données de diagnostic | muette |

### Lot 2 : jamais essayées, peu probables

`705`/`725` DDCM, `706`/`726` PDCM, `711`/`731` chauffage additionnel, `712`/`732` audio, `716`/`736` LDCM, `717`/`737` RDCM, `750`/`770` HFCK, `751`/`771` HLS, `780`/`7A0` C-Box, `78B`/`7AB` AFBCU, `79F`/`7A7` commandes au volant, `7C6`/`7D1` WSU, `7CD`/`7CF` ingénierie, `7D6`/`7D2` AAM/BAC, `7E2`/`7EA` LNG.

Cinq paires de plus réutilisent une adresse de requête avec une autre adresse de réponse : `711`/`701` Nav2/AMP, `714`/`704` tuner, `7C6`/`7C7` boîte-pont, `79C`/`79D` tachygraphe, `74F`/`757` capteur de batterie 12 V. Pelican accepte une seule adresse de réponse par adresse de requête, il leur faut donc un passage séparé.

### Lot 3 : muettes pour Car Scanner, à réessayer dans un autre état du véhicule

`792`/`793` BCB (chargeur), `79B`/`7BB` LBC (EV), `7E4`/`7EC` EVC. Leurs équivalents 29 bits répondent (`DA`, `DB`, `DC`, `DD`, `DF`), donc ces alias 11 bits sont peu probables.

### Lot 4 : trous, par la convention + `0x20`

`702`/`722`, `70D`/`72D`, `71B`/`73B`, `71C`/`73C`, `71D`/`73D`, `71E`/`73E`, `757`/`777`, `75F`/`77F`, `789`/`7A9`, `79E`/`7BE`.

## Sondage exhaustif : écouter toutes les réponses

Deviner l'adresse de réponse est la vraie limite. Un terminal ELM327 la supprime en acceptant n'importe quelle réponse `7xx` :

```
ATSP6            CAN 11 bits, 500 kbit/s
ATH1             affiche l'identifiant des trames reçues
ATCF 700         filtre de réception ...
ATCM 700         ... et masque : tout identifiant 700-7FF
ATSH 700         adresse de requête
3E00
ATSH 701
3E00
...
```

Toute réponse positive ou tout refus révèle un calculateur, et l'identifiant de la trame reçue est son adresse de réponse. 256 requêtes couvrent `700`-`7FF` en deux à trois minutes. Le script de [`tools/identify_ecus_11bit/`](../../tools/identify_ecus_11bit/) fait cela, puis lit les DIDs d'identification de chaque paire trouvée (`F011`, `F18A`, `F187`, `F188`, `F191`, `F194`, `F195`, `F197`, `F1A0`, ainsi que `F190` et `F18C`, le VIN et le numéro de série, masqués par défaut).

### Résultat du premier passage (contact mis, à l'arrêt, hors charge, une passe, `3E 00` seul)

- 14 paires ont répondu : 12 des 13 connues, plus `714`/`734` (unité multimédia, Visteon) et `7D8`/`7C8` (modem CPL de charge, LG Innotek).
- Toutes les autres adresses de requête de `700` à `7FF` sont restées muettes, ce qui couvre les lots 1 à 4 dans cet état du véhicule.
- Le calculateur d'airbag `752`/`772` n'a pas répondu à `3E 00`, alors qu'il sert les lectures `22`. Un sondage fondé sur `3E 00` seul manque donc certains calculateurs. Le script envoie désormais `3E 00` puis `22 F1A0` à chaque adresse.
- `7D8` répond `7F 3E 21` (occupé) à `3E 00` : pour la découverte, un refus vaut une réponse.
- `F197` (nom du système) est refusé par tous les calculateurs 11 bits ; `F011` est lisible sur tous ceux qui ont répondu.

### Résultat du second passage (contact mis, à l'arrêt, une passe, `3E 00` puis `22 F1A0`)

- 17 paires ont répondu : les 14 du premier passage avec une identification identique, plus `752`/`772`, `7AA`/`7AD` et `7F1`/`7F9`.
- `752`/`772` (airbag) a répondu à `3E 00` cette fois. Son silence précédent n'était donc pas un refus du service.
- `7AA`/`7AD` (chargeur de téléphone à induction, Forvia) était resté muet au premier passage : un calculateur peut manquer à une passe et répondre à la suivante. Une seule passe ne clôt pas la liste.
- `7F1`/`7F9` ne figure dans aucune des tables de référence. Il refuse `3E 00` (`7F 3E 12`) et `22 F1A0` (`7F 22 31`), ce qui suffit à le révéler, et ne sert que la lecture du VIN. Non identifié.
- Aucune adresse n'a été révélée par `22 F1A0` seul : chaque paire trouvée a aussi réagi à `3E 00`, positivement ou par un refus.
- `7D8` a répondu positivement à `3E 00` cette fois ; `7CA` a répondu `7F 3E 78` (réponse en attente).
- La requête fonctionnelle 11 bits `7DF` n'obtient aucune réponse au mode `01` de l'OBD-II. Le mode `01` n'est servi que sur le bus 29 bits.

## Ce qui a été lu jusqu'ici

| Calculateur | Ce qui a été demandé | DIDs trouvés |
|---|---|---|
| `70C` | toute la plage, de `0000` à `FFFF` | 264 |
| `723` | de `0000` à `ACB1`, environ les deux tiers de la plage | 37 |
| `743` | quinze DIDs connus par d'autres modèles | 13 |
| les autres calculateurs identifiés | les DIDs d'identification seulement | |

- Tout a été lu à l'arrêt et rien n'a été suivi en direct : aucun nom de grandeur n'est donc contrôlé. Aucun inventaire de DIDs 11 bits n'est publié ici.
- `70C` se décrit lui-même : dix-sept DIDs en `DFxx` contiennent un bit par DID servi, et ils annoncent à eux tous exactement les 264 DIDs que le balayage a trouvés. Beaucoup de ses réponses ressemblent à une valeur suivie d'un masque de même taille. Les noms que CanZE donne à la même paire sur la Zoe ne se transposent pas.
- `743` : `020C` et `020D` vont avec les noms de CanZE, un intervalle d'entretien en km et en jours ; les noms des signalsets OBDb ne vont pas. `0207`, souvent appelé l'odomètre, se lit à zéro : utiliser plutôt `DA` `F4A6`. Le pourcentage du tableau de bord n'est dans aucun de ces treize DIDs.
- Rien de ce qui a été trouvé sur ces calculateurs n'aide à la planification de trajet : aucun autre balayage n'est donc prévu.

## Données privées : trois calculateurs à ne pas balayer

D'après les listes publiques écrites pour la Zoe, certains calculateurs 11 bits servent des données personnelles :

- le calculateur habitacle `745` et le module mains libres `799` : numéro du véhicule, identifiants des cartes d'accès et des capteurs de pneus, codes de sécurité ;
- le boîtier télématique `7CA` : identifiants du boîtier et de sa carte SIM, numéro de téléphone, codes, position ;
- le chargeur à induction `7AA`, dans un DID (`0106`) : identifiant du téléphone posé dessus.

À part les DIDs d'identification, dont le VIN et le numéro de série font partie, rien de cela n'a été demandé à la R5, et nous déconseillons de le vérifier. Ne pas balayer `745`, `799` et `7CA`, ne pas lire `0106` sur `7AA`, et ne jamais partager un journal qui contient leurs réponses. Le radar `723` rend aussi des valeurs d'alignement propres à une voiture.

## Limites

- Deux passages, tous deux contact mis à l'arrêt, et ils n'ont pas rendu la même liste. Les calculateurs liés à la charge (`719`, `756`, `792`) ou à la conduite peuvent se réveiller dans d'autres états : branchée et en charge, prête à rouler.
- Les noms des DIDs 11 bits reposent sur des sources ouvertes et sur une seule lecture statique. Un balayage, sur une voiture, dit quels DIDs existent, pas ce qu'ils veulent dire.
- Dans le `results.ecumap` de Pelican, les réponses sur plusieurs trames du bus 11 bits contiennent encore les en-têtes des trames suivantes mêlés aux données. Réassembler à partir du journal brut avant de décoder des DIDs longs.

## Réglages Pelican pour un balayage 11 bits

- 500 kbit/s, service `22` seul (le service `21` est refusé partout).
- Pour la découverte, une plage courte suffit : `F180` à `F1A0`. Ne lancer un balayage complet que sur les adresses qui répondent, jamais sur `745`, `799` ni `7CA`, et laisser `0106` de côté sur `7AA` (voir plus haut).
- Délai par défaut, sauf `7CA`, qui répond d'abord `7F 22 78` (réponse en attente) et a eu besoin de 125 ms.
- `configuration.json` stocke les adresses en décimal, dans une section `generic11bit` : `selectedECUs` liste les adresses de requête, et `addressing` alterne chaque adresse de requête avec `{"receiveAddress": <réponse>, "flowControl": {}}`.

## Annexe : paires essayées par Car Scanner sans réponse

`6FA`/`49F`, `701`/`721`, `704`/`724`, `707`/`727`, `709`/`729`, `70A`/`72A`, `70E`/`70F`, `710`/`730`, `713`/`733`, `718`/`738`, `71A`/`73A`, `73D`/`73E`, `740`/`760`, `746`/`783`, `747`/`767`, `748`/`768`, `749`/`74A`, `74B`/`76B`, `74C`/`76C`, `74F`/`76F`, `753`/`773`, `754`/`774`, `755`/`775`, `758`/`778`, `759`/`779`, `75B`/`77B`, `75C`/`77C`, `75D`/`77D`, `781`/`7C2`, `782`/`7A2`, `784`/`78C`, `78E`/`78F`, `790`/`791`, `792`/`793`, `795`/`7B5`, `796`/`7B6`, `797`/`79A`, `798`/`794`, `79B`/`7BB`, `79C`/`7BC`, `79D`/`7BD`, `7A1`/`7A9`, `7A4`/`7AC`, `7B0`/`7B8`, `7B7`/`7BA`, `7C3`/`7C9`, `7D4`/`7D5`, `7D9`/`7DB`, `7E0`/`7E8`, `7E1`/`7E9`, `7E3`/`7EB`, `7E4`/`7EC`, `7E5`/`7ED`, `7E6`/`7EE`, `7E7`/`7EF`.

Ce scan a été fait voiture branchée, charge terminée.

## Sources

- ddt4all, `src/ddt4all/resources/projects.json` : https://github.com/cedricp/ddt4all
- CanZE, `app/src/main/assets/*/_Ecus.csv` et `ZOE_Ph2/IDM_Fields.csv` : https://github.com/fesch/CanZE
- Dépôts OBDb pour Renault, Dacia et Nissan : https://github.com/OBDb
- Communiqué de Forvia sur la Renault 5 (chargeur à induction) : https://forvia.com/en/press/forvias-innovative-and-eco-responsible-technologies-equip-future-renault-5-e-tech
- Résumé de démontage MarkLines du chargeur et convertisseur DC/DC de la Renault 5 (EVTECH) : https://www.marklines.com/statics/teardown/ltec_pdf_231.pdf
- L'Embarqué sur Ampere et E2-CAD : https://lembarque.com/article/electronique-de-puissance-dans-lautomobile-ampere-groupe-renault-acquiert-40-de2-cad-pour-se-renforcer-dans-les-systemes-embarques
- Scan public d'un autre modèle Renault montrant le même code fournisseur d'airbag : https://github.com/cedricp/ddt4all/issues/124
