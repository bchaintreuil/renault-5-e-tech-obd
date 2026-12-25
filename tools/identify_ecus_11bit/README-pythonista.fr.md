# Identification des calculateurs 11 bits depuis l'iPhone (Pythonista)

`identifier_ecus_11bits_pythonista.py` fait la même chose que la version Mac, en appelant Core Bluetooth par `objc_util`, fourni avec Pythonista : rien à installer. (Le module `cb` de Pythonista 3.4 plante à chaque écriture avec « PY_SSIZE_T_CLEAN macro must be defined », il n'est gardé qu'en secours.) Il ne fait que des lectures : Tester Present (`3E 00`), ReadDataByIdentifier (`22`) et les données courantes de l'OBD-II (Mode `01`). Aucune écriture, aucune session, aucune routine, aucun effacement de défauts.

## Copier le script dans Pythonista

Au choix :

- **Par l'app Fichiers** : télécharger `identifier_ecus_11bits_pythonista.py` sur l'iPhone, puis dans Fichiers le déplacer dans « Sur mon iPhone », dossier « Pythonista 3 ». Il apparaît alors dans la bibliothèque de Pythonista.
- **Par le partage** : sur le fichier téléchargé, Partager, puis « Pythonista » ou « Run Pythonista Script », puis « Import File ».
- **Par copier-coller** : dans Pythonista, « + », « Empty Script », coller tout le contenu du fichier.

## Lancer

1. Brancher l'adaptateur vLinker et mettre le contact.
2. Fermer complètement Car Scanner et Pelican (les balayer hors du sélecteur d'apps). Un adaptateur déjà connecté à une app ne s'annonce plus, et le script s'arrête alors avec « Adaptateur introuvable ».
3. Ouvrir le script dans Pythonista et appuyer sur ▶. À la première fois, accepter la demande d'accès au Bluetooth (sinon : Réglages, Pythonista, Bluetooth).
4. Laisser Pythonista au premier plan, écran allumé, jusqu'à « Terminé ». Le script empêche la mise en veille, mais iOS coupe le Bluetooth d'une app passée en arrière-plan.

Le script ne pose aucune question. Durée attendue : quatre à cinq minutes. Chaque adresse reçoit deux requêtes, `3E00` puis `22F1A0`, car un calculateur peut rester muet à la première (l'airbag l'a fait lors d'un passage). La progression s'affiche dans la console.

## Récupérer les résultats

À la fin, la feuille de partage d'iOS s'ouvre sur un fichier `identification-11bits-AAAAMMJJ-HHMMSS.zip` : choisir « Enregistrer dans Fichiers ».

Si la feuille de partage ne s'ouvre pas, les fichiers sont dans le dossier `resultats-11bits` créé à côté du script : dans Fichiers, « Sur mon iPhone », « Pythonista 3 », `resultats-11bits`. Le zip contient :

- `…-resume.txt` : résumé lisible (aussi affiché dans la console) ;
- `….csv` : une ligne par calculateur et par DID ;
- `…-sondage.csv` : les paires requête/réponse trouvées ;
- `…-mode01.csv` : les PIDs normalisés (OBD-II, Mode 01), avec le calculateur qui répond et les octets bruts ;
- `…-journal-elm.log` : tous les échanges bruts avec l'adaptateur, utile si quelque chose se passe mal.

Le VIN (F190) et le numéro de série (F18C) sont masqués dans tous ces fichiers, journal compris. Le résumé, le fichier Mode 01 et le journal contiennent en revanche des valeurs lues sur la voiture (vitesse, kilométrage…) : ne publier aucun des trois.

## Réglages

Ils sont en haut du script, à modifier directement :

| Réglage | Défaut | Effet |
|---|---|---|
| `NOMS_ADAPTATEUR` | `["vlink"]` | fragments du nom Bluetooth cherché |
| `DUREE_SCAN` | 15 | secondes de recherche Bluetooth |
| `DEBUT`, `FIN` | `0x700`, `0x7FF` | plage sondée |
| `PASSES` | 1 | 2 pour sonder deux fois et garder l'union |
| `MODE01` | `True` | étape finale : masques de support du Mode 01 (`01 00`, `01 20`…) en adresse diffusée, en 11 bits (`7DF`) puis en 29 bits (`18DB33F1`), puis lecture de chaque PID annoncé. Environ 30 s |
| `MONTRER_PRIVES` | `False` | `True` écrit le VIN et les numéros de série en clair : ne pas publier ces fichiers |
| `FORCER` | `False` | `True` continue même si une autre app semble utiliser l'adaptateur |
| `SIMULATION` | `False` | `True` pour un essai sans voiture (calculateurs fictifs) |
| `TRANSPORT` | `"objc"` | `"cb"` pour repasser par le module `cb` (en panne sous Pythonista 3.4) |
| `PARTAGER` | `True` | ouvre la feuille de partage à la fin |

## En cas de souci

- « Adaptateur introuvable » : une autre app le tient, le Bluetooth est coupé, ou Pythonista n'a pas l'autorisation. Le message liste les appareils Bluetooth vus, ce qui aide à repérer un nom différent de « IOS-Vlink ».
- « Le bus CAN ne répond pas » : contact coupé ou adaptateur mal enfoncé.
- Tout autre arrêt : les résultats partiels et le journal sont quand même écrits. Le journal dit où ça a bloqué. Ne pas publier le zip : décrire le message d'erreur avec des mots.
