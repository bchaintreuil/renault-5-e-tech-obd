# Protocole d'essais

English version: [../en/05-test-protocol.md](../en/05-test-protocol.md)

But : changer une seule chose à la fois sur la voiture, enregistrer ce que répondent les calculateurs, et en déduire la signification des identifiants encore inconnus. C'est l'étape 4 de la [méthode](01-method.md).

J'ai écrit le protocole avant tout essai en direct. La partie que j'ai réellement menée, et ce qu'elle m'a appris, est dans la dernière section.

## 1. Règles de sécurité

- Lecture seule : `22`, `3E 00` et les modes OBD-II normalisés `01` et `09`, rien d'autre. Aucune écriture, aucun effacement de défaut, aucune commande d'actionneur, aucune ouverture de session.
- Aucune manipulation du téléphone en roulant. Soit un passager s'en occupe, soit tout est lancé à l'arrêt avant de partir et arrêté à l'arrêt ensuite.
- Les manœuvres (accélération franche, lever de pied, freinage appuyé) se font sur route dégagée et sèche, sans personne derrière, dans les limites de vitesse. Un essai qui ne peut pas se faire proprement est reporté, pas forcé.
- Les aides à la conduite restent actives. Aucun essai ne demande de les couper.
- Les essais à l'arrêt se font frein de parking serré, sur terrain plat et hors circulation. La position N ne bloque pas les roues.
- En charge, ne toucher ni au câble ni à la borne pendant un enregistrement. Arrêter la charge par la voiture ou la borne avant de débrancher.
- Retirer l'adaptateur de la prise après chaque séance.
- Si une alerte apparaît au tableau de bord pendant un enregistrement, arrêter, retirer l'adaptateur, et noter le message et l'heure.

## 2. Ce que les outils permettent

Débit que j'ai mesuré avec un adaptateur vLinker (ELM327 v2.3) sur ma voiture :

| Situation | Débit |
|---|---|
| Balayage PID Detector de Pelican, identifiant refusé | 45 ms par requête, environ 20 requêtes par seconde |
| Balayage PID Detector, réponse courte | environ 60 ms |
| Balayage PID Detector, réponse sur plusieurs trames | environ 90 ms |
| Suivi normal de Pelican (session de scan) | 75 à 110 ms par requête, environ 10 lectures par seconde |
| Changement de calculateur pendant le suivi | 0,25 à 0,4 s (3 à 6 commandes de l'adaptateur) |
| Capteurs personnalisés de Car Scanner | 14 à 22 lectures par seconde, 12 environ avec les fichiers nommés |

Conséquences :

- On ne peut pas tout suivre vite. Suivre 20 identifiants donne une valeur toutes les 1 à 2 s pour chacun ; en suivre 1 000 donne une valeur par minute.
- Les états doivent donc être stables et tenus assez longtemps pour que chaque identifiant soit lu au moins deux fois. Les essais routiers sont construits en paliers pour cette raison.
- Regrouper les lectures par calculateur : chaque bascule entre deux calculateurs coûte 3 ou 4 lectures dans Pelican, environ une dans Car Scanner.
- Une seule application à la fois sur l'adaptateur.

## 3. Trois méthodes de relevé

### M1. Instantané par plage (PID Detector de Pelican)

Lancer le PID Detector sur un seul calculateur et une plage de DIDs réduite. Le résultat est une photographie de tous les identifiants de la plage à un instant ; on compare les photographies de deux états.

- Pour : aucune préparation, rien d'oublié, le double du débit du suivi.
- Contre : un calculateur et une plage à la fois, relancés à la main ; à l'arrêt seulement, car l'application interrompt le balayage quand la voiture bouge.
- Réglages : stratégie 29 bits, service `22` seul, découverte des calculateurs désactivée.

| Code | ECU | Plage | Requêtes | Durée estimée | Contenu |
|---|---|---|---|---|---|
| B1 | `DA` | `E100`-`E1FF` | 256 | 15 s | 118 DIDs |
| B2 | `DA` | `0100`-`04FF` | 1 024 | 1 min | 447 DIDs |
| B3 | `DA` | `3000`-`34FF` | 1 280 | 1 min 10 | 327 DIDs |
| B4 | `DA` | `5000`-`50FF` | 256 | 15 s | 45 DIDs, charge et préconditionnement |
| B5 | `DF` | `7000`-`71FF` | 512 | 30 s | 138 DIDs, mesures de l'onduleur |
| B6 | `DF` | `E000`-`E1FF` | 512 | 30 s | 186 DIDs, dont les valeurs flottantes |
| B7 | `DF` | `FD00`-`FDFF` | 256 | 15 s | 112 DIDs |
| B8 | `DD` | `3000`-`30FF` | 256 | 15 s | 27 DIDs, DC/DC |
| B9 | `DD` | `5000`-`50FF` | 256 | 15 s | 52 DIDs, chargeur |
| B10 | `98` | `3000`-`30FF` | 256 | 15 s | 37 DIDs, thermique |
| B11 | `2D` | `4A00`-`4DFF` | 1 024 | 55 s | 174 DIDs, freinage |
| B12 | `DB` | `9000`-`92FF` | 768 | 50 s | 364 DIDs, BMS |

Jeu complet B1 à B12 : environ 6 min. Jeu réduit (B1, B2, B5, B6) : environ 2 min 15. Jeu charge (B4, B8, B9, B12, B1) : environ 2 min.

### M2. Suivi continu avec des signaux provisoires (session de scan Pelican)

Déclarer les identifiants à suivre comme signaux provisoires dans un fork du signalset OBDb, laisser Pelican les lire en boucle en roulant, et exporter la session.

Cette méthode a échoué pour moi le 19 décembre 2026 et a fonctionné le 24 décembre avec un nouveau fork (voir [06-tools.md](06-tools.md)). Pelican ne lit pas tous les signaux en boucle : vérifier dans l'export que les vôtres l'ont été.

### M3. Capteurs personnalisés dans Car Scanner

La méthode que j'ai utilisée pour presque tous les relevés.

- Un fichier d'import (`.csp`, un tableau JSON) contient un capteur par DID : en-tête `DADAF1` pour le superviseur, commande `22` + DID, formule donnant la valeur brute non signée des quatre premiers octets au plus, sans unité. Des listes de ce genre, prêtes à l'emploi, sont `r5-da-raw.csp` et `r5-dd-raw.csp` dans [`data/carscanner/`](../../data/carscanner/). Les fichiers aux capteurs nommés, à côté, ont un autre usage (voir [09-car-scanner.md](09-car-scanner.md)).
- Les capteurs sont nommés `ECU` + adresse + DID (`ECUDA F449`) pour pouvoir filtrer l'affichage sur un calculateur. Désactiver le profil de base de l'application, sinon ses quelque 150 capteurs sont lus à chaque cycle.
- Cadence : la priorité 1/N de l'éditeur est le champ `SkipCycles` = N - 1. Repères à chaque cycle, valeurs de 2 et 4 octets 1/4, octets seuls 1/10, tables 1/50, identification 1/100.
- Un premier tour complet d'environ 1 000 DIDs prend un peu plus d'une minute ; les repères reviennent ensuite toutes les 2 à 3 s.
- Mesuré plus tard : environ 45 ms par lecture, environ 60 ms sur le calculateur de frein, et environ 45 ms de plus quand la lecture suivante va à un autre calculateur. Les capteurs sont lus dans l'ordre du fichier d'import, et tous les capteurs filtrés sont lus, quelle que soit la partie de la liste affichée.
- Tous les capteurs d'une même priorité sont lus dans le même cycle, et les capteurs lus à chaque cycle attendent pendant ce temps. Répartir un groupe lent sur plusieurs priorités (1/10, 1/15, 1/25) pour raccourcir ces salves.
- Une commande n'est envoyée qu'une fois par cycle même quand plusieurs capteurs l'utilisent : répéter un capteur repère dans la liste ne le fait pas lire plus souvent. Les formules peuvent utiliser des octets au-delà du quatrième.
- L'enregistrement s'exporte en CSV, une ligne par lecture (`SECONDS`, `PID`, `VALUE`, `UNITS`), l'heure en secondes depuis minuit, heure locale. Arrêter l'enregistrement avant de quitter l'application.
- L'export peut contenir des positions GPS quand des capteurs standard sont affichés. Les retirer avant de partager un fichier.

## 4. Repères

Un jeu court de signaux déjà compris, lus vite, pour ancrer tout le reste :

| ECU | DID | Grandeur | Décodage |
|---|---|---|---|
| `DA` | `F449` | Pédale d'accélérateur | brut / 2,55, % |
| `DA` | `F40D` ; `01F0` | Vitesse | brut, km/h entiers ; brut / 100, km/h |
| `DB` | `9284` | Courant de la batterie, positif en décharge | -(brut signé) / 1000, A |
| `DB` | `9005` | Tension de la batterie | brut / 10, V |
| `2D` | `4B04` | Vitesse du véhicule | brut / 100, km/h |
| `2D` | `4B07` | Accélération longitudinale ; voit aussi la pente | (brut - 127) x 0,1, m/s², zéro à contrôler à l'arrêt sur sol plat |
| `2D` | `4B0E` | Pression de freinage | brut signé, bar d'après la source |

Le courant multiplié par la tension donne la puissance électrique, repère principal pour trouver le couple, le régime et la puissance du moteur. Les PIDs normalisés du Mode 01 lus en parallèle (vitesse, pédale, état de charge, tension et courant du pack) sont eux aussi des repères indépendants.

## 5. Ce qu'il faut noter à côté

Les relevés OBD ne valent que par ce à quoi on les compare.

- Pour chaque relevé : les références logicielles des calculateurs lus (`F188`, `F194`, `F195`, `F1A0`). Une mise à jour logicielle peut changer ce que renvoie un DID, donc un décodage est lié au niveau de logiciel sur lequel il a été observé. Garder les références à côté du relevé ; elles décrivent le niveau de logiciel, pas la voiture.
- À l'arrêt, pour chaque état : heure à la seconde (horloge du téléphone qui enregistre), état de charge et autonomie affichés, kilométrage, température extérieure, état précis (branchée ou non, prête ou non, sélecteur, mode de conduite, niveau de régénération, consommateurs allumés), et en charge la puissance affichée par la borne ou la voiture.
- Sur route, ne rien écrire. Annoncer chaque manœuvre à voix haute (« palier 90 », « lever de pied niveau 2 ») dans un dictaphone ou une vidéo du tableau de bord ; la bande son sert de carnet.
- Synchronisation : à l'arrêt, voiture prête à rouler, avant de partir, appuyer franchement trois fois sur la pédale de frein. Lire un DID de frein à chaque cycle, et tenir chaque appui, et chaque pause, plus longtemps que le plus long intervalle entre deux lectures de ce DID (plusieurs secondes quand un groupe lent passe). Les appuis se retrouvent dans l'enregistrement et donnent le décalage entre les annonces et l'horloge des données.

## 6. Phase 0 : répétition à l'arrêt

Valider l'outillage une fois avant tout le reste : qu'un balayage restreint fonctionne et combien de temps il prend, que plusieurs balayages s'enchaînent dans un fichier et que l'export se relit, qu'une session d'enregistrement s'exporte dans un format exploitable, et que la synchronisation fonctionne. À essayer aussi : une lecture de plusieurs DIDs (`22` suivi de deux DIDs) sur un calculateur. Si elle est acceptée, le débit pourrait doubler ; un refus est sans conséquence.

## 7. Phase A : essais à l'arrêt

Ne changer qu'une chose entre deux états. Attendre 30 s après chaque changement.

### A1. États d'alimentation

| N° | État | Ce qu'on cherche |
|---|---|---|
| S1 | Débranchée, contact coupé, juste après l'ouverture de la porte | Quels calculateurs répondent |
| S2 | Débranchée, contact mis sans être prête à rouler | États de réveil, contacteurs HT ouverts |
| S3 | Débranchée, prête à rouler, N, frein de parking, tous consommateurs coupés | État de base de tous les essais suivants |
| S3b | Même état dix minutes plus tard | Ce qui dérive tout seul (compteurs, températures) |

### A2. Commandes du conducteur (prête à rouler, frein de parking serré)

| N° | Action | Ce qu'on cherche |
|---|---|---|
| S4 | Sélecteur N, D, R, pied sur le frein | Position du sélecteur, sens de marche |
| S5 | En N : accélérateur à 0, environ 25, 50 et 100 %, tenu 20 s | Position brute de la pédale, demande de couple |
| S6 | Pédale de frein relâchée, appui léger, appui ferme, tenus 20 s | Pression, course de pédale, contacteur de feux stop |
| S7 | Volant droit, un demi-tour à gauche, un demi-tour à droite | Angle du volant, pour valider `2D` |
| S8 | Chaque mode de conduite | Mode de conduite, limite de puissance en Eco |
| S9 | Chaque niveau de régénération, en D pied sur le frein | Niveau de régénération demandé, One Pedal |
| S10 | Frein de parking serré, desserré | États du frein de parking |

### A3. Consommateurs (prête à rouler, N), un à la fois, deux minutes chacun

Chauffage au maximum ; climatisation au plus froid ; réglage Eco de la climatisation ; dégivrage arrière puis avant ; feux de croisement, feux de route, feux de détresse ; sièges et volant chauffants. Les repères sont la sortie du DC/DC (`DD` `3005`, courant, et `3013`, puissance) et le courant de la batterie.

### A4. Charge AC

| N° | État | Ce qu'on cherche |
|---|---|---|
| S20 | Trappe ouverte, câble non branché | État de la trappe |
| S21 | Branchée, charge terminée ou limite atteinte | Point de comparaison le jour même |
| S22 | En charge depuis cinq minutes à pleine puissance, deux fois à cinq minutes d'écart | Courant et puissance AC, état de la recharge, signe du courant de la batterie |
| S23 | Limite de charge changée pendant la charge | La consigne de fin de charge doit suivre |
| S24 | Charge programmée, branchée et en attente | État d'attente |
| S25 | Dans les deux minutes qui suivent la fin de la charge | Changements d'état, nouvelle ligne dans l'historique des charges |
| S26 | Préconditionnement de l'habitacle lancé depuis l'application, voiture branchée | Chauffage sur le secteur |

Si possible, refaire S22 sur une borne triphasée de 11 kW : les trois courants de phase du chargeur se distinguent alors.

### A5. Charge rapide DC

Une séance suffit, idéalement d'un état de charge bas jusqu'à 80 % pour traverser toute la courbe de puissance : avant le début de la charge (quels calculateurs sont présents, modem de charge), toutes les cinq minutes pendant la charge (puissance de charge, limite de puissance admise, températures, tension et courant demandés à la borne), et dans les deux minutes qui suivent l'arrêt. Une photo de l'écran de la borne à chaque passage donne les valeurs de comparaison.

### A6. Facultatif

V2L avec une charge de puissance connue ; voiture refroidie à cœur ; batterie pleine (limite de régénération proche de zéro).

## 8. Phase B : essais routiers

Avant de partir, à l'arrêt : état de base, synchronisation, enregistrement lancé. Mode Comfort, chauffage et climatisation coupés sauf mention contraire, pour que la puissance mesurée soit celle de la traction.

| N° | Essai | Ce qu'on cherche |
|---|---|---|
| R1 | Paliers de vitesse au régulateur (30, 50, 70, 90, 110 km/h), au moins une minute ou deux tours de liste chacun | Régime moteur (exactement proportionnel à la vitesse : l'identifiant le plus facile à trouver), couple et puissance en régime établi |
| R2 | Les mêmes paliers dans l'autre sens | Élimine le vent et la pente |
| R3 | 0 à 50 km/h à mi-pédale, trois fois | Couple moteur, courants de phase |
| R4 | 50 à 90 km/h pédale à fond, trois fois | Couple et puissance maximaux |
| R5 | R4 en Eco, puis en Sport | Limitation de couple selon le mode |
| R6 | 90 à 30 km/h pied levé, pour chaque niveau de régénération | Couple négatif, signe de chaque grandeur, niveau de régénération |
| R7 | 70 à 30 km/h, freinage léger et constant | Parts régénérative et hydraulique |
| R8 | 70 à 30 km/h, freinage ferme | Bascule vers le freinage hydraulique |
| R9 | One Pedal de 50 km/h jusqu'à l'arrêt complet | Fin de la régénération à basse vitesse, maintien |
| R10 | Arrêt en D pendant 20 s, puis rampage | Couple de rampage |
| R11 | Arrêt en côte, maintien, redémarrage | Aide au démarrage en côte, pente |
| R12 | Marche arrière sur 20 m | Signe de la vitesse et du régime |
| R13 | Un tour complet de rond-point à vitesse constante | Écart entre roues gauches et droites, vitesse de lacet, accélération latérale |
| R14 | Montée régulière puis descente à 70 km/h | Puissance positive et négative soutenues |
| R15 | Trajet libre de 20 à 30 km, ordinateur de bord remis à zéro | Compteurs d'énergie, distance, consommation moyenne |
| R16 | 15 min d'autoroute avec chauffage ou climatisation | Températures du moteur, de l'onduleur et de la batterie |

Le régulateur désactive les palettes de régénération : régler le niveau avant de l'enclencher.

Si le temps manque, trois relevés portent l'essentiel : S3 (débranchée, prête à rouler), S22 (charge AC en cours) et R1 (paliers de vitesse).

## 9. Dépouillement

- États statiques : tableau des identifiants dont la valeur change entre deux états, avec l'action qui les fait changer. Un identifiant qui ne change dans aucun état sort de la liste des candidats.
- Paliers : régression de chaque candidat contre la vitesse, la puissance électrique et l'accélération. Une corrélation forte donne à la fois la signification et l'échelle.
- Manœuvres : le signe (traction ou régénération, marche avant ou arrière) et le temps de réponse départagent les candidats restants.
- Charges : comparaison aux valeurs de la borne et à l'historique des charges du superviseur.

Les statuts et l'indice de certitude suivent la [méthode](01-method.md) : une valeur mesurée gagne à être vue dans au moins deux situations indépendantes et comparée à une valeur affichée ou calculée.

Les fichiers bruts restent hors de tout dépôt public : les journaux Pelican contiennent le VIN, certains identifiants renvoient des numéros de série, et les enregistrements des applications peuvent contenir des positions.

## 10. Ce que j'ai réellement fait

Avec la méthode M3, sur le superviseur `DA` puis sur le chargeur `DD` :

1. **Passage d'élimination.** J'ai relevé tous les DIDs du superviseur à l'arrêt, sur un trajet d'une demi-heure et pendant une charge rapide DC. Environ les trois quarts des DIDs n'ont jamais bougé. Il en est sorti une liste réduite d'environ 300 DIDs qui bougent.
2. **Actions annoncées.** Un trajet avec la liste réduite, chaque action annoncée à voix haute (sélecteur, frein, frein de parking, climatisation, niveau de régénération, etc.).
3. **Essai d'états à l'arrêt.** Une action à la fois sur les DIDs qui ne changent qu'aux transitions.
4. **Rebalayage complet en roulant**, pour chercher les réglages que la liste réduite avait écartés (régénération, auto hold, climatisation).
5. **Trajet de validation** avec les capteurs nommés, les PIDs normalisés du Mode 01 lus en parallèle.
6. **Charge AC** vue du superviseur, comparée à la charge rapide DC.
7. **Charge AC vue du chargeur**, avec un arrêt, un débranchement et une reprise.
8. **Essai d'états à l'arrêt sur les DIDs qui n'avaient jamais bougé.** Environ 800 DIDs du superviseur lus à chaque tour de liste, et une trentaine d'actions faites une à la fois (sélecteur, pédales, direction, modes de conduite, niveaux de régénération, frein de parking, climatisation, feux, régulateur et limiteur, ceinture, porte, états d'alimentation), chacune tenue une minute.
9. **Confirmation rapide.** Les DIDs qui ont réagi, renommés avec leur hypothèse et lus toutes les 3 s, pendant que je refaisais les actions et vérifiais les valeurs à l'écran.
10. **Relevé sur route des grandeurs en double.** Environ 400 capteurs sur un roulage libre d'une vingtaine de kilomètres : les grandeurs lues à plusieurs endroits à chaque cycle, les autres doublons un cycle sur quatre, les DIDs variables du superviseur plus rarement. Niveaux de régénération, modes de conduite et régulateur annoncés à la voix.
11. **Relevé de charge rapide.** Le superviseur en entier, les DIDs d'énergie du BMS et le chargeur, depuis un court trajet d'approche avec navigation vers la borne jusqu'après le débranchement. Relevés de charge pris en photos de l'écran de la borne. J'ai éteint la voiture avant le branchement ; la prise a continué de répondre alors que le superviseur se déclarait en veille.
12. **Relevé de charge alternative à départ programmé.** Même liste sur un boîtier de charge mobile monophasé : trappe ouverte, câble branché pendant que le programmateur retenait la charge, charge forcée, limite de charge baissée puis remontée, câble débranché en charge, rebranché en attente, débranché. Relevés du boîtier pris en captures de son application.
13. **Analyse croisée.** Tous les relevés, le balayage statique et les sources ouvertes relus ensemble par script (voir [`tools/analysis/`](../../tools/analysis/)) : chaque DID contre tous les relevés qui le contiennent, chaque grandeur contre ses autres lectures, les horloges des relevés remises à l'heure. Un échantillon des conclusions a ensuite été rejugé sans les connaître. J'ai retiré plusieurs lectures publiées : elles sont listées dans [04-findings.md](04-findings.md).
14. **Relevés courts après l'analyse croisée.** Avec la méthode M3, la limite de décharge du V2L changée deux fois à l'arrêt, chaque changement annoncé, puis le début d'une charge alternative, BMS et chargeur lus ensemble. Avec la méthode M2, deux sessions Pelican sur de courts trajets, la seconde poursuivie juste après le branchement : elles ont donné les premières lectures en direct de DIDs de `DF`, `98` et `2D` qu'aucune liste Car Scanner ne contenait.
15. **Près du vide et près du plein.** Avec la méthode M3, le tableau de bord surveillé pendant la lecture de la charge utilisateur, batterie basse, puis à la fin d'une charge alternative lente jusqu'à la batterie pleine : j'ai annoncé ou photographié le pourcentage affiché à quelques moments ; dans le second relevé, seulement au départ et au passage à 100 %. Le premier relevé a donné la loi actuelle du pourcentage affiché, le second l'a contrôlée en haut de l'échelle. Dans ce second relevé, la charge était d'abord arrêtée à la limite que j'avais réglée, elle est repartie quand j'ai relevé la limite, elle a fini d'elle-même, et le câble est resté branché quelques minutes de plus.
16. **Sondage avec le fichier de capteurs complet.** Le fichier complet de [09-car-scanner.md](09-car-scanner.md) lu deux fois à l'arrêt, à quelques minutes d'intervalle, entre vingt et trente minutes après le débranchement, contact coupé et voiture éveillée, puis comparé au balayage statique : ce qui ne doit pas bouger, ce qui doit avoir grandi, et ce qui suit une lecture indépendante.

Enseignements :

- Le passage d'élimination vaut la peine d'être fait en premier, mais il écarte des DIDs qui ne changent qu'avec un réglage que je n'ai pas touché ce jour-là. J'ai recherché le niveau de régénération et l'auto hold dans la liste complète, et ils ne sont pas sur le superviseur.
- Des DIDs d'état lus seulement toutes les 30 s ne servent à rien pour des actions annoncées : les lire à chaque cycle.
- Les annonces vocales semblaient précéder le relevé de 15 à 40 s, différemment à chaque fois. J'ai trouvé la cause principale plus tard : l'horloge de l'application avance sur l'heure vraie, d'un écart fixe dans un relevé. Recaler chaque relevé sur un évènement mesuré.
- Sur environ 800 DIDs constants sur un trajet, environ 760 n'ont réagi à aucune des trente actions. L'essai élimine bien plus qu'il ne trouve, et c'est son intérêt.
- Un tour de liste d'une demi-minute date une action à une demi-minute près, et un appui de 5 s sur le frein utilisé comme marqueur est manqué la plupart du temps. Tenir le marqueur plus longtemps qu'un tour de liste, ou garder une liste assez courte pour tourner en quelques secondes.
- Des actions faites à moins d'un tour de liste d'écart ne se distinguent plus après coup.
- Nommer chaque capteur avec son DID et son hypothèse, valeurs attendues comprises, m'a permis de le confirmer ou de le rejeter à l'écran, dans la voiture, en quelques secondes.
- Le sélecteur de ma voiture n'a pas de position P : l'état de repos est N avec le frein de parking serré.
- Mettre les lectures à comparer dans le groupe lu à chaque cycle, l'une à côté de l'autre : deux lectures prises à 50 ms d'écart se comparent en transitoire, deux lectures prises à plusieurs secondes d'écart seulement sur les tronçons stables.
- Avec 14 capteurs lus à chaque cycle et environ 390 plus lents, la période du groupe rapide était de 2 s en médiane et de plusieurs secondes dès qu'un groupe lent passait. Cela suffit pour classer des sources et mesurer un retard au quart de seconde, pas pour intégrer une énergie avec précision.
- Vérifier que le profil intégré de l'application est désactivé : sa douzaine de requêtes Mode 01 était encore lue à chaque cycle et coûtait près d'une seconde à chaque fois.
- Ne jamais découper un relevé par une heure écrite à la main : l'application peut écrire des lignes GPS longtemps après la dernière lecture OBD.
- Vérifier l'horloge du relevé avant de dater quoi que ce soit : la colonne de temps du relevé de l'application avançait d'environ une minute sur l'horloge des annonces et des photos. Un évènement visible des deux côtés (ici l'énergie affichée par la borne face au compteur du BMS) donne le décalage. Le décalage n'est pas constant : un relevé ultérieur du même jour était à l'heure à dix secondes près.
- Un état d'attente départage les états de charge : câble branché avec le programmateur qui retient la charge, certains états « en charge » sont déjà levés et d'autres non.
- La pédale de frein ne peut pas servir de marqueur quand le superviseur est en veille : son DID lit alors « enfoncée » sans appui.
- Des photos de l'écran de la borne sont un meilleur relevé de charge que des chiffres dictés : puissance, tension, courant, énergie et temps écoulé à un instant connu.
- Une seule lecture statique produit des suppositions convaincantes mais fausses (une valeur qui tombe dans la plage du 12 V, un octet qui vaut par hasard le nombre de cellules). Voir [04-findings.md](04-findings.md).
