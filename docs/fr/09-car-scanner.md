# Fichiers de capteurs pour Car Scanner

Version anglaise : [../en/09-car-scanner.md](../en/09-car-scanner.md)

Quatre fichiers de capteurs pour l'application [Car Scanner](https://www.carscanner.info/), fabriqués à partir des décodages de ce dépôt. Lecture seule : chaque capteur envoie une requête UDS `22`, et rien avant ni après.

Les décodages viennent d'une seule voiture : année-modèle 2026, construite avant la mise à jour de gamme annoncée fin août 2026, avec la batterie de 52 kWh à 92 cellules. Avec une autre batterie (40 kWh, ou 36,5 kWh à cellules LFP) ou sur une voiture d'une autre année, certains capteurs peuvent rester vides ou montrer des valeurs fausses.

**Ces fichiers ont été essayés dans l'application le 25 décembre 2026**, sur la voiture étudiée, à l'arrêt, avec un iPhone : tous les capteurs ont répondu. Sur Android, un contributeur rapporte que le fichier essentiel aux noms français s'importe ; rien n'a encore été rapporté sur ce que ses capteurs y lisent. Les fichiers n'ont pas été essayés en roulant, ni leurs lectures sur une autre voiture, voir « Ce qui a été contrôlé, et ce qui ne l'a pas été ». Si vous les essayez sur votre voiture, dites-nous avec des mots ce que vous voyez, sans aucune valeur lue sur elle. Les fichiers montrent l'odomètre, les dernières charges et des compteurs de défauts, et un enregistrement de l'application peut aussi contenir des positions : ne publiez ni enregistrement, ni capture d'écran qui montre de telles données (voir [CONTRIBUTING.fr.md](../../CONTRIBUTING.fr.md)).

## Quel fichier choisir

| Fichier | Contenu | Usage |
|---|---|---|
| [`r5-essential-fr.csp`](../../data/carscanner/r5-essential-fr.csp) | 201 capteurs : 97 grandeurs, une lecture pour chacune, plus les 92 cellules et les 12 températures de module | Tableaux de bord, usage courant |
| [`r5-full-fr.csp`](../../data/carscanner/r5-full-fr.csp) | 938 capteurs tirés de 842 DIDs : presque toutes les lectures connues que l'application peut afficher comme un nombre, copies comprises | Regarder toute la voiture |
| [`r5-essential-en.csp`](../../data/carscanner/r5-essential-en.csp), [`r5-full-en.csp`](../../data/carscanner/r5-full-en.csp) | Les mêmes capteurs, noms en anglais | |

Les listes plus anciennes `r5-da-raw.csp` et `r5-dd-raw.csp` donnent des valeurs brutes sans nom, pour le travail de décodage (voir [06-tools.md](06-tools.md)).

## Importer un fichier

1. Faire d'abord une sauvegarde des réglages de l'application.
2. Télécharger le fichier : ouvrir son lien ci-dessus, puis utiliser le bouton « Download raw file » de GitHub. Enregistrer la page elle-même donne une page web, pas les capteurs. Si le téléphone ajoute `.txt` à son nom, l'enlever : le nom doit finir par `.csp`.
3. Si des données partent déjà de Car Scanner vers ABRP, couper cette intégration pour le moment (voir « Rôles ABRP »).
4. L'importer depuis l'écran des capteurs personnalisés de l'application. N'importer qu'un seul fichier : le fichier complet contient tous les capteurs de l'essentiel, et les deux langues contiennent les mêmes capteurs.
5. Désactiver le profil de la voiture pour un rythme plus rapide que celui mesuré plus bas : dans nos relevés, l'application continuait de le lire aussi, et avec le fichier essentiel il prenait près de la moitié du temps de lecture.
6. Filtrer la liste sur un préfixe (`BAT`, `CHG`...) pour ne lire qu'une partie des capteurs. Dans nos relevés, l'application lisait tous les capteurs qui passaient le filtre, affichés à l'écran ou non. Le filtre peut aussi garder des noms qui contiennent les mêmes lettres ailleurs, comme « batterie » pour `BAT`.

Ne pas renommer ni supprimer `CEL Tension de la cellule la plus haute` (`CEL Tension de la cellule la plus haute [DB 9007]` dans le fichier complet) : le capteur de l'écart entre cellules l'appelle par son nom exact.

Pour remplacer un fichier par une version plus récente, supprimer d'abord les capteurs de l'ancien, sinon ils sont en double. La corbeille de l'écran des capteurs personnalisés les supprime tous, dit-on, les vôtres compris.

## Lire un nom

`BAT ? Santé, variante 1 [DB 9363]` se lit : thème, marque, sens, calculateur et DID. Le fichier essentiel laisse de côté le calculateur et le DID. Un DID est le numéro d'une lecture. Les calculateurs sont `DA` superviseur (groupe motopropulseur), `DB` batterie (BMS), `DC` seconde entité du BMS, `DD` chargeur et convertisseur 12 V, `DF` onduleur du moteur, `2D` freins, `98` second calculateur thermique et `D4` passerelle.

| Préfixe | Thème |
|---|---|
| `BAT` | Batterie de traction : charge, santé, tension, courant, température |
| `CEL` | Cellules et modules |
| `CHG` | Charge, V2L |
| `MOT` | Moteur, accélérateur, limites de couple et de puissance |
| `CND` | Conduite : vitesse, sélecteur, aides à la conduite, portes, états de la voiture |
| `FRN` | Freins et vitesses des roues |
| `THM` | Air extérieur, climatisation, températures de l'électronique |
| `12V` | Réseau 12 V et son convertisseur |
| `PNE` | Surveillance de la pression des pneus |
| `HIS` | Les dix dernières charges, `01` étant la dernière terminée. Dans le fichier complet, l'entrée `01` de `01C5`, `01C7`, `01CE`, `01D0`, `01D5`, `01DB` et `5009` est écrite au début d'une charge : pendant une charge, elle décrit celle qui est en cours. Huit tables donnent les dix entrées, les autres seulement la plus récente |
| `CPT` | Odomètres, compteurs d'énergie et de temps |
| `DIA` | Diagnostic et configuration |

- **Sans marque :** la valeur a été suivie en direct sur la voiture, ou dans deux sondages à plusieurs jours d'écart, et se comporte comme son nom le dit (198 capteurs du fichier essentiel, 594 du complet).
- **`(source)` :** connue par un projet ouvert ou une norme, jamais vérifiée ici, ou sur trop peu de lectures (2 et 242 capteurs).
- **`?` :** le sens est supposé, même quand la valeur elle-même a été suivie (1 et 102 capteurs).
- **Une unité entre parenthèses,** comme `(mΩ)` : l'application n'a pas cette unité, donc le nom la porte. Cela ne concerne que mΩ, N et une pente en % de g. L'application affiche les accélérations en g, et les convertit elle-même.
- **Des nombres entre parenthèses,** comme `(2 R, 3 N, 4 D)` : les états de la valeur. « 0 = aucun, sinon somme des octets » veut dire qu'un nombre autre que 0 ne dit pas quel élément est concerné.

Les marques résument l'inventaire. Le statut et les remarques de chaque DID sont dans [sa fiche](pids/).

## Choix à connaître

- **État de charge.** La charge utilisateur (`DB` `9002`) est la valeur recommandée. Ce n'est pas le pourcentage du tableau de bord, qu'aucun DID ne donne. Sur la voiture étudiée, elle est plus haute que le tableau de bord quand la batterie est basse, d'environ trois points près du vide, et plus basse quand elle est presque pleine, de trois points au plus : se fier au tableau de bord en fin de trajet. Les fichiers ne calculent pas le pourcentage du tableau de bord, car la loi décrite dans [04-findings.md](04-findings.md) vient d'une seule voiture.
- **Les limites réglées par le conducteur** (charge, V2L) portent `(affichée)` : elles sont à l'échelle du tableau de bord.
- **La puissance de la batterie** vient d'une seule lecture du superviseur (`DA` `F49A`), un peu moins d'une seconde derrière le BMS : juste sur les paliers, fausse de plusieurs kW dans les à-coups. L'énergie d'un trajet calculée avec elle était juste dans un relevé et trop basse d'un quart dans un autre. Tension fois courant du BMS est meilleur, mais demande deux lectures.
- **Laissés de côté :** 481 DIDs connus. La plupart sont des masques de disponibilité, des références de pièces ou de logiciels, des tableaux et des listes de bits, que l'application ne peut pas afficher comme un seul nombre. Les autres sont des identifiants privés, des emplacements que cette batterie n'emploie pas, comme les cellules 93 à 96, et quelques compteurs du superviseur dont les réponses contiennent plusieurs nombres (`DA` `F816` à `F81D`, `F88B`, `F896`).

## Rythme de lecture

`SkipCycles` règle la fréquence de lecture d'un capteur. Les valeurs ont été choisies selon la nature de chaque grandeur, pour garder une boucle courte en roulant, et n'ont pas été ajustées dans l'application.

| Priorité | Essentiel | Complet | Ce qui est lu à ce rythme |
|---|---|---|---|
| 1/1 | 11 | 122 | Ce qui bouge en roulant : vitesse, courant, tension, puissance, couple, pédales |
| 1/4 | 36 | 36 | Charge utilisateur, cellules la plus haute et la plus basse, états de la charge, limites, réseau 12 V, vitesses des roues |
| 1/10 | 20 | 169 | Températures, énergie restante, états plus lents |
| 1/25 | 19 | 19 | Températures des modules, résistance interne, compteurs d'énergie |
| 1/50 | 7 | 484 | Réglages, odomètre. Dans le fichier complet, aussi tout ce qui n'a pas été mesuré, l'historique, les compteurs, les étalonnages des pneus et le diagnostic |
| 1/100 | 108 | 108 | Les 92 cellules, l'état de santé, la dernière charge |

L'application lit tous les capteurs d'une même priorité dans le même cycle. À 12 à 22 lectures par seconde, le rythme mesuré dans nos relevés, les 108 capteurs de la dernière priorité, cellules comprises, prennent 5 à 9 secondes, pendant lesquelles rien d'autre n'est lu.

Mesuré à l'arrêt, le profil de la voiture encore actif : le fichier essentiel a été lu une fois en entier en 17 secondes, puis ses capteurs les plus rapides sont revenus toutes les 2,3 secondes, ceux à 1/4 toutes les 11 secondes et ceux à 1/10 toutes les 25 secondes. À ce rythme, les cellules devraient revenir toutes les 4 minutes environ. Le premier tour complet du fichier complet a pris entre une et deux minutes ; ses cycles suivants, qui ne lisaient que les capteurs les plus rapides, ont pris 7 à 15 secondes chacun, vitesse et courant compris (quatre cycles seulement) : le filtrer, ou prendre le fichier essentiel en roulant et pour alimenter ABRP.

## Rôles ABRP

Dix capteurs portent un « ABRP role override », pour ceux qui envoient les données en direct de Car Scanner à A Better Routeplanner. Rien n'est envoyé tant que cette intégration n'est pas activée dans l'application.

| Rôle | Code | Capteur | Attendu par ABRP |
|---|---|---|---|
| `soc` | 15 | `DB` `9002`, charge utilisateur | %, de préférence celui du tableau de bord |
| `soe` | 16 | `DB` `91C8`, énergie disponible | kWh |
| `soh` | 17 | `DB` `9003`, état de santé | % |
| `voltage` | 19 | `DB` `9005` | V |
| `current` | 21 | `DB` `9284` | A, positif en sortie de batterie, négatif en charge |
| `power` | 14 | `DA` `F49A` | kW, même signe que le courant |
| `batteryTemperature` | 2 | `DB` `9012`, moyenne | °C |
| `externalTemperature` | 9 | `DA` `F446` | °C |
| `speed` | 18 | `DA` `01F0` | km/h |
| `odometer` | 13 | `DA` `F4A6` | km |

- **Les codes sont en partie déduits.** Un code est le rang du rôle dans le menu de l'application. Les codes 0 (aucun) et 12 (`location`) ont été lus dans un export, et un capteur importé avec 21 indique `current` : les codes entre eux suivent l'ordre du menu. Le menu de votre version de l'application peut différer. Avant d'activer l'intégration, ouvrir le capteur `BAT Courant du pack (+ sort de la batterie)` (suivi de `[DB 9284]` dans le fichier complet) et vérifier que son rôle indique `current`. S'il indique autre chose, les autres codes sont faux aussi : laisser l'intégration coupée.
- **Unités et signes** suivent la [documentation de l'API de télémétrie d'ABRP](https://documenter.getpostman.com/view/7396339/SWTK5a8w). Ce que Car Scanner envoie pour chaque rôle n'est pas documenté : comparer avec les données en direct qu'ABRP affiche, `soe` et `power` d'abord. Dans l'éditeur de PIDs d'ABRP, `soe` affichait zéro en kWh et a dû être donné en Wh (voir [07-abrp.md](07-abrp.md)). S'il affiche zéro ici aussi, remettre le rôle de ce capteur sur `None`.
- **État de charge envoyé.** ABRP préfère le pourcentage du tableau de bord et reçoit la charge utilisateur, plus haute d'environ trois points près du vide sur la voiture étudiée : garder une marge en tête pour la charge prévue à l'arrivée, et comparer avec son propre tableau de bord.
- **Sans rôle, exprès :** `batteryCapacity`, car ABRP y attend la capacité utilisable, aucun capteur ne la donne de façon sûre (`DA` `0324` change avec la température de la batterie), et une valeur fausse gênerait ses planifications ; les rôles qui disent si une charge est en cours (`chargingState` et ses variantes), car les valeurs qu'ils attendent ne sont pas documentées (`DA` `3050` et `3088` sont des candidats) ; l'énergie ajoutée par une charge, car rien ne dit si un total ou l'énergie de la session est attendu.
- **Doublons.** Les capteurs du profil de la voiture peuvent avoir leurs propres rôles. Si ABRP reçoit un autre état de charge que la charge utilisateur, essayer le rôle `UNDEFINED` sur le capteur qui l'envoie : son nom laisse penser que rien n'est envoyé alors, mais nous ne l'avons pas essayé.

La configuration de [07-abrp.md](07-abrp.md) est une autre voie, sans Car Scanner : ABRP lit lui-même la voiture.

## Ce qui a été contrôlé, et ce qui ne l'a pas été

Contrôlé par script :

- chaque formule, calculée sur les réponses enregistrées sur la voiture, donne une valeur dans les bornes de sa jauge ;
- aucune autre commande que `22`, aucun identifiant privé, aucun nom en double, aucun octet au-delà de la longueur de la réponse ;
- les noms, les marques et les formules suivent l'inventaire.

Contrôlé dans l'application, le 25 décembre 2026, sur un iPhone et à l'arrêt (contact coupé, voiture éveillée) :

- les deux fichiers aux noms français s'importent, et tous leurs capteurs ont répondu. Le fichier complet avait alors 940 capteurs : deux ont été retirés depuis, car leur valeur était absurde (`DF` `FD21` et `1009`), quelques noms et rythmes ont changé, et un capteur du fichier essentiel (alimentation) lit maintenant un autre DID ;
- chaque capteur du fichier complet affiche l'unité qui y est écrite (le fichier essentiel, qui emploie les mêmes codes, a été essayé juste avant leur ajout) ;
- les parties de la syntaxe des formules que l'application documente et que nous n'avions pas encore employées donnent les bons résultats : masques de bits (`@&`), `FLOAT32`, octets au-delà du dixième, et valeur d'un autre capteur appelé par son nom ;
- un capteur importé avec le code de rôle 21 indique le rôle `current`.

Pas contrôlé :

- ces fichiers en roulant : leur rythme, et les capteurs qui lisent zéro à l'arrêt ;
- les fichiers aux noms anglais, qui ne diffèrent que par les noms ;
- sur Android, tout sauf l'import : un contributeur rapporte que `r5-essential-fr.csp` s'y importe, et rien encore sur ses lectures ;
- ce que l'application envoie à ABRP pour chaque rôle ;
- une autre voiture, une autre batterie, un autre niveau de logiciel.

## Refabriquer les fichiers

[`tools/build_carscanner.py`](../../tools/build_carscanner.py) écrit les quatre fichiers à partir de `data/pids-29bit.csv` et des tables de [`data/carscanner/tables/`](../../data/carscanner/tables/) : noms, états, thèmes, bornes de jauge, capteurs essentiels avec leur rythme, historique des charges, lectures laissées de côté, rôles ABRP. Bibliothèque standard seule. Modifier le CSV ou les tables, jamais les fichiers `.csp` :

```
python3 tools/build_carscanner.py
```

Le script s'arrête quand une entrée d'une table ne correspond plus à un capteur, et il refuse les identifiants privés. Avec `--left-out`, il liste les DIDs connus qui ne sont pas dans les fichiers, avec la raison.

Beaucoup de noms, marqués `(source)` ou non, viennent de CanZE et d'OBDb, dont les définitions restent sous leurs propres licences (voir [LICENSE](../../LICENSE)).
