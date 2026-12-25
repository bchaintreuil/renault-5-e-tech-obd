# Méthode

English version: [../en/01-method.md](../en/01-method.md)

## Périmètre et règles

- Lecture seule. Les balayages, le script de sondage et les relevés en direct n'envoient que l'UDS `22` (ReadDataByIdentifier), `3E 00` (TesterPresent) et les modes OBD-II normalisés `01` et `09`. Aucune écriture, aucun test d'actionneur, aucun accès sécurisé, aucune session étendue.
- Une exception à connaître : le scan de calculateurs intégré à Car Scanner, utilisé une fois pour le premier inventaire, essaie aussi des demandes de session (`10 C0`, `10 81`) sur les adresses 11 bits et envoie des services de lecture de défauts, et l'application efface les codes défaut quand on le lui demande. C'est le comportement propre de l'application, pas une partie de la méthode.
- Tout passe par la prise OBD, avec un adaptateur Bluetooth compatible ELM327 et des applications grand public sur téléphone.
- Une seule voiture a été étudiée : une Renault 5 E-Tech électrique, année-modèle 2026 d'avant la mise à jour de gamme de la mi-2026 (« 26a »), finition techno, autonomie confort 52 kWh - 150 ch (110 kW), vendue en France. Les autres finitions, batteries (autonomie urbaine 40 kWh, 36,5 kWh à cellules LFP), marchés ou niveaux de logiciel peuvent différer.
- Aucune valeur lue sur cette voiture n'est publiée ici, sauf la plus haute tension de son pack, arrondie, parce qu'elle décrit la batterie du modèle. Le VIN, les numéros de série, les positions, les kilométrages, les compteurs et les échantillons de mesure ont été retirés. Quand un exemple aide, il utilise des valeurs inventées et le dit. Les références de pièces et de logiciels, les codes fournisseurs et les noms réseau des calculateurs sont conservés, parce qu'ils décrivent le modèle et son niveau de logiciel.

## Quatre étapes

1. **Trouver les calculateurs** qui répondent sur les deux bus de diagnostic (identifiants 29 bits et 11 bits). Voir [02-ecus.md](02-ecus.md) et [03-11-bit-bus.md](03-11-bit-bus.md).
2. **Lister les identifiants lisibles** de chaque calculateur en balayant le service `22` de `0000` à `FFFF`. Fait sur les huit calculateurs 29 bits (2 761 DIDs). Sur le bus 11 bits, un calculateur a été balayé en entier et un autre en partie, et quinze DIDs connus ont été essayés sur un troisième ; seuls les DIDs d'identification ont été lus sur les autres, et aucun inventaire n'est publié pour eux.
3. **Formuler une hypothèse** pour chaque identifiant à partir de sources ouvertes (signalsets OBDb, CanZE, OVMS, WiCAN, listes d'ABRP, ddt4all, ISO 14229 et SAE J1979), avec un indice de certitude. Les noms écrits pour un autre modèle sont essayés un par un sur les réponses de cette voiture.
4. **Confirmer ou rejeter** l'hypothèse par des relevés en direct pendant que la voiture roule, charge ou est manipulée à l'arrêt, une action à la fois, comparés à ce que la voiture affiche et à des lectures indépendantes. Relire ensuite tous les relevés ensemble : chaque DID contre tous les relevés qui le contiennent, chaque grandeur contre ses autres lectures, constantes et résultats négatifs compris.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/method-dark.svg">
  <img alt="Les quatre étapes : 24 calculateurs trouvés, dont 8 en 29 bits, 2 761 identifiants listés, 1 323 avec un sens, 532 mesurés." src="figures/method-light.svg" width="400">
</picture>

## Statuts et indice de certitude

Chaque DID des calculateurs 29 bits a exactement un statut, tenu dans [`data/pids-29bit.csv`](../../data/pids-29bit.csv). Les fiches par calculateur de [pids/](pids/) sont générées à partir de ce fichier.

| Statut | Signification |
|---|---|
| identifié | Le DID figure dans une source ouverte pour la même famille de calculateur avec la même longueur de réponse, ou il relève d'une norme (ISO 14229, SAE J1979), ou sa structure a été vérifiée sur le scan, ou il a été confirmé par des relevés en direct face à une lecture indépendante. L'indice vaut 5 quand la valeur a été mesurée dans des relevés en direct et recoupée, ou quand il s'agit d'une donnée d'identification normalisée ou d'une structure contrôlée sur le scan ; il vaut 4 quand le sens repose sur une source seule, ou sur des actions annoncées seules. |
| probable | Une hypothèse avec un indice de certitude de 1 à 5 (ci-dessous). |
| inconnu | Rien de ce qui précède. La remarque dit ce qui a été observé : tout à zéro, table, réponse tronquée, constant dans les relevés en direct qui le lisent, changement pour une raison non trouvée, jamais suivi en direct. |

| Indice d'un DID probable | Signification |
|---|---|
| 5 ou 4 | Source ouverte concordante sur un calculateur voisin, ou recoupement entre deux calculateurs, deux moments ou deux relevés. |
| 3 | La valeur décodée égale une mesure connue au même moment, ou suit des actions annoncées sur un ou deux relevés. |
| 2 ou 1 | La valeur tombe dans la plage plausible d'une grandeur, sans autre preuve. Une piste, pas un résultat. |

Un statut dit à quel point le sens est sûr, pas si une valeur a été mesurée. Quand le sens vient seulement d'une source ouverte ou d'une norme et qu'aucun relevé en direct n'a contrôlé la valeur, la remarque se termine par « source seule, non mesuré » ou « norme seule, non mesuré ». Les données d'identification et les listes de DIDs n'ont pas cette mention : elles ne contiennent aucune grandeur à mesurer. La colonne `evidence` du CSV le résume en un mot : `measured` (suivi en direct ou dans un sondage répété, et se comporte comme son sens le dit), `source` (le sens vient d'une source ouverte, d'une norme, de la structure de la réponse, ou de l'égalité avec un autre DID, souvent d'un autre calculateur, dans le seul balayage complet) ou `hypothesis` (une piste, expliquée dans la remarque).

Dans les séances de relevés en direct, trois niveaux de preuve ont été utilisés avant de changer un statut :

- **confirmé** : recoupé avec une mesure indépendante (PID normalisé lu en parallèle, autre calculateur, tableau de bord) ou retrouvé sur plusieurs actions annoncées dans au moins deux relevés ;
- **probable** : comportement cohérent sur un ou deux relevés, sans recoupement indépendant ;
- **hypothèse** : une seule observation, ou une échelle qui n'est pas comprise.

## Règles pour les formules et les sources

- Notation : « brut » est le nombre formé par les octets de données, le plus significatif en premier, avant toute conversion. Les octets d'une réponse sont numérotés à partir de 1 après le DID. « [bits a-b] » compte à partir du bit le plus significatif, qui est le bit 0. « bit n » sans crochets compte à partir du bit le moins significatif de l'octet ou du mot (bit 0 = 0x01), et le masque est donné dans la formule. « 22xxxx » dans une remarque est un autre DID du même calculateur, et « DADB 22xxxx » un DID de `DB` : `DADB` désigne son identifiant de requête `18DADBF1`.
- Une formule reflète la nature de la valeur : signé seulement pour les grandeurs signées (courant, régime moteur), non signé pour un odomètre, une tension ou un compteur, même quand le résultat serait identique.
- Quand une grandeur se lit à plusieurs endroits (PID normalisé du Mode 01, superviseur `DA`, calculateur qui la produit), aucune source n'est prioritaire par principe. Comparer les lectures sur la précision (résolution, accord entre elles et avec le tableau de bord), la fiabilité (disponible dans tous les états utiles, sans trou, sans retard, décodage confirmé) et la rapidité (durée de la requête et effet sur toute la boucle de relevé, changements de calculateur compris), et retenir le meilleur choix d'ensemble.
- Deux lectures d'une même grandeur se comparent paire par paire, à environ une seconde près, jamais par interpolation. La tolérance est écrite avant le contrôle, et les lectures rivales (un autre signal, un décalage dans le temps) sont essayées de la même façon : un accord ne compte que si les rivales font moins bien.
- Consigner chaque choix avec les mesures qui le fondent. Chaque changement de calculateur coûte plusieurs commandes à l'adaptateur, ce qui compte du côté de la rapidité.
- Une contrainte d'outil ne justifie un écart à la définition normalisée que si elle a été constatée, et se présente alors comme un contournement.

À quoi ressemblent une question et sa réponse, avec une valeur inventée :

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/request-dark.svg">
  <img alt="Question 18DADBF1 229002, réponse 18DAF1DB 6290021388, puis 0x1388 = 5000, fois 0,01, donne 50 %. Valeur inventée." src="figures/request-light.svg" width="400">
</picture>

## Pièges rencontrés

- Le superviseur (`DA`) et l'onduleur (`DF`) répondent à des numéros de DID que CanZE connaît sur la Zoe Ph2, mais avec d'autres longueurs et d'autres contenus. Les noms Zoe ne se transposent que sur le BMS (`DB`, `DC`) et, avec prudence, sur le calculateur de frein (`2D`). Les noms de grandeurs et d'états publiés pour la Zoe ou le Captur ont tous été essayés sur le superviseur : aucun n'a été confirmé.
- Le fichier `results.ecumap` de Pelican omet les DIDs dont la réponse longue a été tronquée par l'adaptateur (90 sur 2 761 ici). Compter à partir du journal brut (`db.sqlite`), et réassembler l'ISO-TP soi-même. Le journal contient aussi la fin de la plupart des réponses tronquées, sous la requête suivante : seul le milieu est perdu.
- Les décomptes de ce dépôt incluent les 90 réponses tronquées. Sans elles : `DA` 1 020, `DF` 661, `98` 80, `D4` 52. La longueur donnée pour une réponse tronquée est celle que le calculateur a annoncée.
- Car Scanner nomme les calculateurs d'après une table interne, souvent héritée de Nissan : cinq de ses treize noms 11 bits sont faux ou trompeurs sur cette voiture.
- Un DID constant sur un relevé peut varier dans un état qui n'a pas été essayé. « Constant » ne veut jamais dire « inutile ».
- Les valeurs qui semblent justes sont le piège principal : un octet dans la plage du 12 V, un nombre égal au nombre de cellules, un état qui s'accorde le plus souvent avec « véhicule arrêté ». Une seule lecture, ou un seul relevé, suffit pour y croire. La liste de nos propres erreurs est dans [04-findings.md](04-findings.md).
- Les sources ouvertes se copient : plusieurs projets qui s'accordent répètent souvent une seule origine, et comptent pour un.
- L'horloge écrite par Car Scanner avance sur l'heure vraie d'un écart fixe dans un relevé, mais différent d'un relevé à l'autre, de zéro à une minute environ. Chaque relevé doit être recalé sur un évènement mesuré, par exemple un appui franc sur la pédale de frein, avant d'être comparé à des annonces à la voix ou à une autre source.
- Ne jamais découper un relevé par une heure écrite à la main. Car Scanner peut écrire des lignes GPS longtemps après la dernière lecture OBD : la durée d'un relevé est celle de ses capteurs OBD.
- Les archives Pelican contiennent le VIN à deux endroits au moins : la table `ZSESSION` du journal et le fichier `metadata.json`. Le journal contient aussi les réponses aux DIDs privés listés dans [06-tools.md](06-tools.md) : ne jamais partager une archive telle quelle.
