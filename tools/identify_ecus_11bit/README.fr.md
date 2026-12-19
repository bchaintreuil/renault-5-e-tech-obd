# Identification des calculateurs 11 bits

`identifier_ecus_11bits.py` cherche les calculateurs qui répondent sur le bus CAN 11 bits (500 kbit/s) puis lit leurs données d'identification. Il ne fait que des lectures : Tester Present (`3E 00`) et ReadDataByIdentifier (`22`). Aucune écriture, aucune ouverture de session, aucune routine, aucun effacement de défauts.

## Préparation (une seule fois)

1. Installer `bleak` :

   ```
   python3 -m pip install --user bleak
   ```

   Le Python fourni avec macOS (3.9) suffit, il installera une version plus ancienne de `bleak` qui convient. Sans `pip`, installer d'abord Python depuis python.org ou avec `brew install python`.

2. Autoriser le Bluetooth pour l'application qui lance le script : Réglages Système, Confidentialité et sécurité, Bluetooth, puis activer Terminal (ou iTerm). Au premier lancement, macOS peut afficher la demande lui-même : accepter puis relancer.

## Lancement

1. Brancher l'adaptateur vLinker, mettre le contact, garder le Mac à portée.
2. Fermer complètement Car Scanner et Pelican sur l'iPhone (les balayer hors du sélecteur d'apps) et sur le Mac. Un adaptateur déjà connecté ne s'annonce plus, le script s'arrête alors avec un message clair. Ne pas appairer l'adaptateur dans les réglages Bluetooth de macOS.
3. Lancer :

   ```
   python3 identifier_ecus_11bits.py
   ```

Le script ne pose aucune question. Durée attendue : deux à trois minutes pour le sondage, environ une minute pour l'identification.

Pour vérifier l'installation sans voiture : `python3 identifier_ecus_11bits.py --simulation` (calculateurs fictifs, pas de Bluetooth).

## Ce que fait le script

1. Recherche l'adaptateur par son nom Bluetooth (contient « vlink »), s'y connecte, et trouve lui-même la caractéristique de notification et celle d'écriture : les paires connues des ELM327 sont essayées d'abord, puis toutes les autres, jusqu'à obtenir une réponse à `ATI`.
2. Sondage : `ATZ ATE0 ATL0 ATS1 ATH1 ATSP6 ATCAF1 ATAT0 ATST19`, écoute large `ATCF700` + `ATCM700`, puis `ATSH xxx`, `3E00` puis `22F1A0` pour chaque adresse de 700 à 7FF (un calculateur peut ignorer `3E00`, comme l'airbag). Toute réponse positive ou tout refus révèle un calculateur, et l'identifiant de la trame donne son adresse de réponse. Si une requête fait répondre plusieurs identifiants, ils sont tous gardés.
3. Identification de chaque paire (`ATSH` requête, `ATCRA` réponse, contrôle de flux `ATFCSH`/`ATFCSD300000`/`ATFCSM1`) : lecture de F011, F18A, F187, F188, F191, F194, F195, F197, F1A0, F190, F18C, avec réassemblage des réponses sur plusieurs trames et décodage ASCII. Une réponse « en attente » (`7F 22 78`) déclenche une relecture avec un délai d'écoute long.
4. Remise de l'adaptateur dans son état par défaut (`ATFCSM0`, `ATCRA`, `ATD`) et déconnexion.

## Résultats

Dans le dossier `resultats/` à côté du script, quatre fichiers horodatés :

- `…-resume.txt` : résumé lisible (aussi affiché à l'écran), avec les paires nouvelles et les calculateurs connus restés muets ;
- `….csv` : une ligne par calculateur et par DID (statut, code de refus, hexadécimal, texte) ;
- `…-sondage.csv` : les paires requête/réponse trouvées ;
- `…-journal-elm.log` : tous les échanges bruts avec l'adaptateur.

Le VIN (F190) et le numéro de série (F18C) sont masqués par défaut dans les quatre fichiers. `--montrer-prives` les écrit en clair : ne pas publier ni committer ces fichiers-là.

## Options utiles

| Option | Effet |
|---|---|
| `--passes 2` | sonde deux fois la plage et garde l'union des réponses |
| `--debut 740 --fin 77F` | restreint la plage sondée |
| `--nom TEXTE` | autre fragment du nom Bluetooth de l'adaptateur |
| `--duree-scan 20` | recherche Bluetooth plus longue |
| `--sortie DOSSIER` | autre dossier de résultats |
| `--forcer` | continue même si l'adaptateur semble utilisé par une autre application |
| `--aide` | toutes les options |

Codes de sortie : 0 terminé, 2 adaptateur introuvable ou occupé, 3 erreur Bluetooth ou ELM, 4 bus CAN muet (contact coupé ?), 5 interrompu. Même en cas d'arrêt, les résultats partiels sont écrits.
