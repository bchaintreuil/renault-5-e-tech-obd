# Scripts d'analyse

Version anglaise : [README.md](README.md)

Scripts qui indexent des relevés privés, les confrontent aux sources ouvertes et notent ce qu'on sait de chaque DID. Ils n'envoient rien à une voiture : ils ne font que lire des fichiers déjà enregistrés. Méthode : [docs/fr/01-method.md](../../docs/fr/01-method.md).

| Fichier | Lit | Écrit |
|---|---|---|
| `inventory_recordings.py` | Les relevés Car Scanner (`.csv`) et les listes de capteurs (`.csp`) qui les ont produits | Une ligne par relevé, par série de capteur et par requête, et une table de couverture : quel DID a été lu dans quel relevé |
| `pelican_dids.py` | Les journaux Pelican (`db.sqlite` d'un balayage `.pidinvestigation` ou d'un export de session) | Une ligne par calculateur et par identifiant, avec réassemblage ISO-TP ; avec `--readings`, chaque réponse positive avec son heure |
| `init_status.py` | `data/pids-29bit.csv` et les tables écrites par les deux scripts ci-dessus | La table de statut de départ d'une analyse croisée : une ligne par DID, le statut publié, la façon dont le DID a été observé, et des colonnes vides pour l'analyse |
| `open_sources.py` | Les fichiers de définitions publics d'autres projets pour la même famille de calculateurs (signal sets OBDb, CanZE, WiCAN, ABRP), copiés hors du dépôt, et la table de statut | Une ligne par DID et par source : noms, découpage, longueur face à celle que la voiture répond, formule face à celle qui est publiée ; et les DIDs que ces sources définissent et auxquels la voiture ne répond pas |
| `did_profile.py` | L'index des lectures Pelican et la table de couverture | Une ligne par DID d'un calculateur : comment il a été lu (sondage horodaté, balayage, relevé en direct), si sa réponse a changé et quels octets changent |
| `bms_checks.py` | L'index des lectures Pelican et les relevés Car Scanner | Des contrôles physiques sur le système de gestion de la batterie (sommes, extrêmes, rangs, bilans d'énergie entre lectures qui ne dépendent pas l'une de l'autre) : une ligne par contrôle avec ses chiffres et un verdict, et les contrôles qui concernent chaque DID |
| `compare_ecus.py` | L'index des lectures Pelican et une table de correspondances écrite à la main | Pour chaque DID d'un calculateur, si un autre calculateur répond au même identifiant avec le même contenu : doublon, propre ou indéterminé |
| `grade_dids.py` | Les tables des scripts ci-dessus et une table d'affirmations écrite à la main | Une note de confiance ou une nature pour chaque DID d'un calculateur, selon un seul jeu de règles fixes, avec la règle appliquée |
| `update_status.py` | La table de statut et une table de mises à jour | La table de statut avec les mises à jour appliquées, après qu'une copie de son état précédent a été gardée à côté |

Règles qu'ils suivent :

1. **Rien de privé dans le dépôt.** Les relevés et les journaux contiennent des valeurs lues sur une voiture, des positions, le VIN et des numéros de série. Les tables produites contiennent aussi des valeurs : chaque script refuse donc d'écrire dans un arbre git. Donner à `--out` un chemin hors du dépôt.
2. **Masqué par défaut.** `pelican_dids.py` remplace par `(masked)` les charges utiles qui portent le VIN, un numéro de série ou un numéro d'identification de la batterie. `inventory_recordings.py` ne copie jamais les positions : il compte seulement les lignes qui en ont une.
3. **Fonctionne sans donnée.** Chaque script a une option `--self-test` qui travaille sur des valeurs inventées.
4. **Bibliothèque standard seulement**, Python 3.
5. **Le jugement reste dans des tables écrites à la main.** Ce qu'un script ne peut pas décider (ce qu'on affirme exactement d'un DID, quels sont les deux DIDs qui portent la même grandeur) est lu dans un petit CSV écrit à la main. Les règles sont alors les mêmes pour tous les DIDs, et le jugement se relit ligne par ligne.

Ce que ces scripts nous ont appris, utile avant d'écrire les vôtres :

- Un relevé Car Scanner contient le résultat de la formule de chaque capteur, pas les octets de la réponse : seuls les octets cités dans la formule sont connus.
- Car Scanner peut écrire des lignes GPS longtemps après la dernière lecture OBD. L'étendue d'un relevé est celle de ses capteurs OBD ; ne jamais couper un relevé à une heure fixe.
- Un balayage Pelican demande chaque identifiant deux fois, la seconde en disant à l'adaptateur de s'arrêter après une trame. Une réponse longue revient donc une fois entière et une fois coupée : compter les identifiants, pas les commandes, et ne comparer que des réponses entières entre elles.
- `metadata.json` d'une archive `.pidinvestigation` contient le VIN, comme la table `ZSESSION` du journal.
- Les sources ouvertes d'une même famille de calculateurs recopient souvent une seule origine. Leur accord compte pour une source, pas pour un recoupement.
- Un numéro de DID ne se transpose pas d'un calculateur à l'autre, même entre deux processeurs du même boîtier : comparer d'abord les longueurs et les contenus.
- Un balayage lit deux calculateurs à plusieurs minutes d'intervalle. Comparer leurs réponses en tenant compte du temps écoulé ; un compteur qui a gagné ce que ce temps prédit est le meilleur témoin.
- Intégrer tension fois courant sur des lectures espacées sous-estime les flux bruts d'énergie quand le courant change de signe entre deux lectures ; seul le bilan net est sans biais. Juger un compteur d'énergie là où le courant est régulier.

Licence : MIT.
