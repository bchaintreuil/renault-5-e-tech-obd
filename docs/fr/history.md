# Historique de l'investigation

English version: [../en/history.md](../en/history.md)

Un court journal de ce qui a été fait et dans quel ordre. Il montre comment la compréhension a évolué, impasses comprises.

## 16 décembre 2026 : inventaire et scans statiques

- Balayage 29 bits complet avec le PID Detector de Pelican : découverte sur les 256 adresses, services `21` et `22` sur les huit calculateurs qui répondent. Environ sept heures. Le service `21` est refusé partout.
- Scan des calculateurs avec Car Scanner sur les deux bus : les mêmes huit calculateurs 29 bits, treize calculateurs 11 bits.
- Court balayage Pelican (`22 F180`-`F1A0`) sur les treize calculateurs 11 bits.
- Premier inventaire des calculateurs, avec les sigles Renault tirés des tables de ddt4all et de CanZE. Cinq noms Car Scanner se révèlent faux.
- Premier tri des 2 761 DIDs par calculateur face aux sources ouvertes. Constat : les noms de la Zoe Ph2 conviennent au BMS mais pas au superviseur ni à l'onduleur.
- Liste d'adresses candidates 11 bits tirée de la table d'adressage Renault.
- Protocole d'essais rédigé (arrêt, charge, route).
- Signaux batterie du signalset OBDb vérifiés sur la voiture 2026 : la plupart répondent ; deux formules sont corrigées (`9005`, `9006`) ; cinq commandes ne répondent pas.
- Configuration ABRP analysée, étendue au superviseur (odomètre, vitesse, température extérieure) et essayée à l'arrêt et pendant une charge AC.

## 17 décembre 2026 : premier trajet

- Signe du courant de la batterie confirmé sur un trajet. ABRP ne prend pas la régénération pour une recharge.

## 19 décembre 2026 : relevés en direct

- Signaux provisoires préparés pour Pelican, d'abord pour l'onduleur et le superviseur, puis pour tous les DIDs du superviseur à la demande du propriétaire (travail un calculateur à la fois, en commençant par le superviseur).
- Pelican ne charge pas le signalset forké, quel que soit son contenu. Après plusieurs réductions jusqu'à un fichier identique à l'origine, l'approche est abandonnée.
- Bascule vers les capteurs personnalisés de Car Scanner, générés à partir de la liste de DIDs. Import, en-têtes 29 bits et export CSV validés en quelques enregistrements courts.
- Passage d'élimination sur le superviseur (arrêt, route, charge rapide DC) : environ les trois quarts des DIDs sont constants.
- Trajet avec actions annoncées : premiers états nommés (sélecteur, pédale de frein, frein de parking).
- Essai d'états à l'arrêt : pédale de frein, sélecteur, marche arrière, rapport engagé, frein de parking identifiés.
- Rebalayage complet en roulant : le niveau de régénération et l'auto hold ne sont pas sur le superviseur.
- Trajet de validation des capteurs nommés face aux PIDs normalisés.
- Charge AC vue du superviseur, puis du chargeur : tension et fréquence du secteur, haute tension, réseau 14 V confirmés ; état du chargeur, puissance et courants proposés.
- Bilan de la séance : plusieurs suppositions tirées du scan statique sont contredites et retirées.
- Sondage 11 bits par script en écoutant toutes les réponses : quatorze calculateurs, dont deux nouveaux (unité multimédia, modem CPL de charge). Le calculateur d'airbag ne répond pas à `3E 00`.
- Audit de tous les documents avant publication ; ce dépôt est créé à partir du matériau audité, toutes les lectures faites sur la voiture étant retirées.

## 20 décembre 2026 : séances d'essais

- Contrôle de l'outillage Car Scanner (durée de lecture, ordre de lecture, priorités), puis essai d'états à l'arrêt sur les DIDs du superviseur qui n'avaient jamais bougé, et confirmation rapide à l'écran : 27 DIDs proposés en plus, trois lectures antérieures corrigées.
- Relevé sur route des grandeurs lisibles à plusieurs endroits : les copies du superviseur pour la vitesse, la tension du pack, l'état de charge, le kilométrage et la température batterie égalent le calculateur source, et seul le courant du pack se lit mieux sur le BMS.
- Relevé de charge rapide : états de charge séparés en courant qui circule, session et connecteur ; puissance et courant du superviseur confirmés face au BMS ; neuf états d'abord rattachés à la charge alternative suivent en réalité la veille du superviseur.
- Relevé de charge alternative à départ programmé : l'état d'attente sépare « le courant circule » de « charge demandée » ; une lecture faite après la charge rapide est corrigée, et l'état de charge entier du superviseur se révèle ne pas être la valeur affichée.
- Second passage du sondage 11 bits, avec deux requêtes par adresse : trois paires de plus répondent, le calculateur d'airbag, le chargeur de téléphone à induction et `7F1`, qui n'est toujours pas identifié.

## 21 au 23 décembre 2026 : analyse croisée

- Tous les relevés, le balayage statique et les sources ouvertes relus ensemble par script (voir [`tools/analysis/`](../../tools/analysis/)) : chaque DID contre tous les relevés qui le contiennent, chaque grandeur contre ses autres lectures.
- Sources ouvertes : les définitions publiées pour la Zoe Ph2 sont à l'origine de presque tous les noms trouvés ailleurs. Les noms de grandeurs et d'états ont été essayés un par un sur le superviseur, et aucun n'a été confirmé.
- Horloges : l'horloge de l'application avance d'un écart fixe dans chaque relevé, jusqu'à une minute environ. Les délais signalés plus tôt entre les annonces et les relevés venaient surtout de là.
- Pourcentage affiché : trouvé dans aucun DID, mais calculé à partir de la charge utilisateur par une loi simple.
- Lectures publiées reconnues fausses : `DA` `3048` n'est pas la puissance reçue, `0259` et `30BA` sont des températures et non une tension 12 V, `30A4` n'est pas l'état des serrures, `DD` `3005` compte par pas de 0,05 A. La liste complète est dans [04-findings.md](04-findings.md).
- Relecture indépendante : un échantillon des conclusions est rejugé sans les connaître, et quelques autres sont corrigées.
- Inventaire réécrit à partir du résultat : 800 DIDs identifiés, 526 probables, 1 435 inconnus, avec la nature de la preuve dans les remarques.
- Configuration ABRP révisée d'après le résultat (pourcentage affiché calculé, vitesse plus fine, indicateurs de charge en cours et énergie chargée) et essayée dans l'application à l'arrêt : toutes les clés répondent.

## 24 décembre 2026 : limite du V2L, second contrôle des décodages

- Court relevé à l'arrêt, limite de décharge du V2L changée deux fois sur l'écran de la voiture : `DA` `3186` la suit, `314A` non et redevient inconnu. Les 625 autres DIDs lus dans ce relevé n'ont pas bougé (les réponses longues n'ont été lues que sur leurs quatre premiers octets) ; leurs remarques gardent le décompte de relevés de l'analyse croisée.
- Pendant l'écriture d'une liste complète de capteurs pour Car Scanner, les décodages repris ont été comparés au balayage statique et aux relevés. Les compteurs de durée d'éveil du superviseur partent de `0x80000000` ; le même zéro est supposé pour ses compteurs d'énergie et pour le temps passé en traction. `DA` `01DB` est probablement l'odomètre au début des dix dernières charges.
- Certaines échelles venues de la Zoe donnent des valeurs impossibles sur le BMS et le calculateur de frein, et certaines de leurs réponses ne sont que du remplissage. Elles sont retirées ou signalées dans les remarques.
- Pelican charge pour la première fois un signalset forké, depuis un nouveau fork qui garde le nom du dépôt d'origine. Ses 298 commandes répondent toutes (voir [06-tools.md](06-tools.md)).
- Les deux sessions Pelican, comparées aux autres relevés, donnent un sens à la haute tension de l'onduleur et à une température de liquide du second calculateur thermique, et confirment que trois des tensions de barres omnibus (`DB` `9222` à `9224`) suivent le courant du pack. Les alertes de fuite lente que la source annonce sur le calculateur de frein ne se lisent pas comme des alertes.
- La distance depuis le dernier étalonnage de la surveillance des pneus est confirmée (`2D` `4C21`). Les remarques de l'inventaire ont été de nouveau comparées aux relevés : une cinquantaine de lignes corrigées, statuts inchangés, et les états que la source donne pour 47 DIDs du calculateur de frein ajoutés.
- Un court relevé du début d'une charge alternative, BMS et chargeur lus ensemble, s'accorde avec les charges précédentes.
- Quatre fichiers de capteurs pour Car Scanner sont publiés avec le script qui les fabrique (voir [09-car-scanner.md](09-car-scanner.md)). Ils n'ont pas encore été essayés dans l'application.
- La charge utilisateur devient partout la valeur recommandée. La loi de la charge affichée, ajustée sur une seule voiture, est maintenant présentée comme expérimentale (voir [04-findings.md](04-findings.md)) ; sa révision attend un relevé près du plein.
- Inventaire en fin de journée : 802 DIDs identifiés, 523 probables, 1 436 inconnus.

## 25 décembre 2026 : relecture complète

- Tout le dépôt a été relu ligne à ligne, face aux relevés, au balayage statique et aux sources ouvertes, et chaque constat a été contrôlé une seconde fois avant d'être corrigé. Aucune échelle ne change.
- `DA` `0181` n'est plus présenté comme un indicateur de charge alternative : une autre charge alternative le contredit.
- L'horloge de l'historique des charges est celle de `DA` `F0D3` et `015A` : chacune des dix dernières charges peut être datée.
- Un manuel public nomme les InfoTypes OBD `17` et `1C` avec les longueurs et les mots trouvés ici : `DA` `F817` et `F81C` deviennent identifiés.
- Des images de la voiture, de l'inventaire et des états de la charge, et une page de schémas, [10-architecture.md](10-architecture.md).
- Inventaire après cette relecture : 804 DIDs identifiés, 521 probables, 1 436 inconnus.

## 25 décembre 2026 : fin d'une charge complète, fichiers de capteurs essayés dans la voiture

- Premier relevé d'une charge jusqu'à la batterie pleine. Le pourcentage affiché suit une nouvelle loi, ajustée sur les lectures du 24 décembre près du vide et contrôlée au passage à 100 % (voir [04-findings.md](04-findings.md)). Elle remplace (utilisateur - 2,9) / 0,95.
- Près du plein, la charge réelle est en dessous de la charge utilisateur, pas au-dessus. Le courant continue une quarantaine de minutes après que le tableau de bord affiche 100 %, et aucun signe d'équilibrage des cellules n'a été vu. La plus haute tension du pack lue est d'environ 396 V.
- `DA` `3050`, `0116`, `0256` et `0319` retombent à 0 dès que le courant s'arrête, prise encore branchée. Les remarques, tirées d'un seul balayage statique qui les avait lus actifs, batterie à sa limite, étaient trop générales.
- Les fichiers Car Scanner ont été essayés dans la voiture : tous les capteurs ont répondu. Les codes des unités de l'application ont été lus sur son écran, les capteurs affichent donc maintenant leur unité (voir [06-tools.md](06-tools.md)).
- La lecture du fichier complet, comparée au balayage statique fait neuf jours plus tôt, confirme une trentaine de compteurs, d'horloges, de tensions et d'enregistrements d'étalonnage des pneus, la plupart sur des calculateurs peu lus. Elle retire deux suppositions sur l'onduleur, `FD21` et `1009`.
- `DA` `01C2`, `033E`, `E10F` et `E138` peuvent se lire comme avec le contact mis quand la voiture a dormi et que le contact n'a pas été remis depuis ; pas après tous les sommeils. `02D3` et `E16A`, non.
- `DA` `0196` avait une échelle devinée fausse. Avec la nouvelle, toutes les valeurs vues tombent sur un degré entier, et elle égale `DF` `7010` chaque fois que les deux ont été lues ensemble. Deux remarques sur le convertisseur 14 V (`DD` `3012` et `3013`) ne valaient que compresseur de climatisation arrêté.
- La page ABRP reçoit une mise en place pas à pas avec des captures d'écran, voir [07-abrp.md](07-abrp.md).
- Inventaire en fin de journée : 804 DIDs identifiés, 519 probables, 1 438 inconnus.

## 27 décembre 2026 : la pression contrôlée avec la météo, des signaux fusionnés chez OBDb

- L'échelle de la pression atmosphérique (`DA` `038E`) est réglée : une unité vaut 1 hPa, sans décalage. À neuf arrêts sur deux jours, la moyenne de chaque arrêt correspond à des données météo ramenées à l'altitude GPS. L'ancienne remarque, une baisse plus lente que prévu, venait de comparaisons faites sur la route, où la valeur se lit trop bas.
- Cinq propositions tirées de cet inventaire ont été fusionnées dans le dépôt OBDb de ce modèle (voir la question 34 de [08-open-questions.md](08-open-questions.md)).
- Un guide pour les contributeurs montre la méthode étape par étape sur un exemple, voir [11-contributor-guide.md](11-contributor-guide.md).
- Une image compare les charges réelle, utilisateur et affichée, dans [04-findings.md](04-findings.md).
- Inventaire en fin de journée : 805 DIDs identifiés, 518 probables, 1 438 inconnus.

## 28 décembre 2026 : un modèle de véhicule pour ABRP

- Le modèle de véhicule personnalisé du propriétaire pour ABRP est publié dans [07-abrp.md](07-abrp.md#modèle-de-véhicule), avec son lien d'import, toutes ses valeurs et ce qui appuie chacune. La courbe de charge vient d'essais publiés, la masse et les dimensions de Renault, le réglage aérodynamique de trajets simulés.
- Un contributeur rapporte que le fichier essentiel en français s'importe dans Car Scanner sur Android.
