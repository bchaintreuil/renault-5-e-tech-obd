# Scripts d'analyse

Version anglaise : [README.md](README.md)

Scripts qui indexent des relevés privés avant leur analyse. Ils n'envoient rien à une voiture : ils ne font que lire des fichiers déjà enregistrés. Méthode : [docs/fr/01-method.md](../../docs/fr/01-method.md).

| Fichier | Lit | Écrit |
|---|---|---|
| `inventory_recordings.py` | Les relevés Car Scanner (`.csv`) et les listes de capteurs (`.csp`) qui les ont produits | Une ligne par relevé, par série de capteur et par requête, et une table de couverture : quel DID a été lu dans quel relevé |
| `pelican_dids.py` | Les journaux Pelican (`db.sqlite` d'un balayage `.pidinvestigation` ou d'un export de session) | Une ligne par calculateur et par identifiant, avec réassemblage ISO-TP ; avec `--readings`, chaque réponse positive avec son heure |
| `init_status.py` | `data/pids-29bit.csv` et les tables écrites par les deux scripts ci-dessus | La table de statut de départ d'une analyse croisée : une ligne par DID, le statut publié, la façon dont le DID a été observé, et des colonnes vides pour l'analyse |

Règles qu'ils suivent :

1. **Rien de privé dans le dépôt.** Les relevés et les journaux contiennent des valeurs lues sur une voiture, des positions, le VIN et des numéros de série. Les tables produites contiennent aussi des valeurs : chaque script refuse donc d'écrire dans un arbre git. Donner à `--out` un chemin hors du dépôt.
2. **Masqué par défaut.** `pelican_dids.py` remplace par `(masked)` les charges utiles qui portent le VIN ou un numéro de série. `inventory_recordings.py` ne copie jamais les positions : il compte seulement les lignes qui en ont une.
3. **Fonctionne sans donnée.** Chaque script a une option `--self-test` qui travaille sur des valeurs inventées.
4. **Bibliothèque standard seulement**, Python 3.

Ce que ces scripts nous ont appris, utile avant d'écrire les vôtres :

- Un relevé Car Scanner contient le résultat de la formule de chaque capteur, pas les octets de la réponse : seuls les octets cités dans la formule sont connus.
- Car Scanner peut écrire des lignes GPS longtemps après la dernière lecture OBD. L'étendue d'un relevé est celle de ses capteurs OBD ; ne jamais couper un relevé à une heure fixe.
- Un balayage Pelican demande chaque identifiant deux fois, la seconde en disant à l'adaptateur de s'arrêter après une trame. Une réponse longue revient donc une fois entière et une fois coupée : compter les identifiants, pas les commandes, et ne comparer que des réponses entières entre elles.
- `metadata.json` d'une archive `.pidinvestigation` contient le VIN, comme la table `ZSESSION` du journal.

Licence : MIT.
