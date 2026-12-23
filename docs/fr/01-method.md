# Méthode

English version: [../en/01-method.md](../en/01-method.md)

## Périmètre et règles

- Lecture seule. Les balayages, le script de sondage et les relevés en direct n'envoient que l'UDS `22` (ReadDataByIdentifier), `3E 00` (TesterPresent) et les modes OBD-II normalisés `01` et `09`. Aucune écriture, aucun test d'actionneur, aucun accès sécurisé, aucune session étendue.
- Une exception à connaître : le scan de calculateurs intégré à Car Scanner, utilisé une fois pour le premier inventaire, essaie aussi des demandes de session (`10 C0`, `10 81`) et des services de lecture de défauts sur chaque adresse, et l'application efface les codes défaut quand on le lui demande. C'est le comportement propre de l'application, pas une partie de la méthode.
- Tout passe par la prise OBD, avec un adaptateur Bluetooth compatible ELM327 et des applications grand public sur téléphone.
- Une seule voiture a été étudiée : une Renault 5 E-Tech électrique, année-modèle 2026 d'avant la mise à jour de gamme de la mi-2026 (« 26a »), finition techno, autonomie confort 52 kWh - 150 ch (110 kW), vendue en France. Les autres finitions, batteries (autonomie urbaine 40 kWh), marchés ou niveaux de logiciel peuvent différer.
- Aucune valeur lue sur cette voiture n'est publiée ici. Le VIN, les numéros de série, les positions, les kilométrages, les compteurs et les échantillons de mesure ont été retirés. Quand un exemple aide, il utilise des valeurs inventées et le dit. Les références de pièces et de logiciels, les codes fournisseurs et les noms réseau des calculateurs sont conservés, parce qu'ils décrivent le modèle et son niveau de logiciel.

## Quatre étapes

1. **Trouver les calculateurs** qui répondent sur les deux bus de diagnostic (identifiants 29 bits et 11 bits). Voir [02-ecus.md](02-ecus.md) et [03-11-bit-bus.md](03-11-bit-bus.md).
2. **Lister les identifiants lisibles** de chaque calculateur en balayant le service `22` de `0000` à `FFFF`. Fait sur les huit calculateurs 29 bits (2 761 DIDs). Pas fait sur les calculateurs 11 bits, où seuls les DIDs d'identification ont été lus.
3. **Formuler une hypothèse** pour chaque identifiant à partir de sources ouvertes (signalsets OBDb, CanZE, ddt4all, ISO 14229 et SAE J1979), avec un indice de certitude.
4. **Confirmer ou rejeter** l'hypothèse par des relevés en direct pendant que la voiture roule, charge ou est manipulée à l'arrêt, une action à la fois, comparés à ce que la voiture affiche et à des lectures indépendantes.

## Statuts et indice de certitude

Chaque DID des calculateurs 29 bits a exactement un statut, tenu dans [`data/pids-29bit.csv`](../../data/pids-29bit.csv). Les fiches par calculateur de [pids/](pids/) sont générées à partir de ce fichier.

| Statut | Signification |
|---|---|
| identifié | Le DID figure dans une source ouverte pour la même famille de calculateur avec la même longueur de réponse, ou il relève d'une norme (ISO 14229, SAE J1979), ou sa structure a été vérifiée sur le scan, ou il a été confirmé par des relevés en direct face à une lecture indépendante. |
| probable | Une hypothèse avec un indice de certitude de 1 à 5 (ci-dessous). |
| inconnu | Rien de ce qui précède. La remarque dit ce qui se voit : tout à zéro, ASCII, table, valeur qui change. |

| Indice | Signification |
|---|---|
| 5 ou 4 | Source ouverte concordante sur un calculateur voisin, ou recoupement entre deux calculateurs, deux moments ou deux relevés. |
| 3 | La valeur décodée égale une mesure connue au même moment, ou suit des actions annoncées sur un ou deux relevés. |
| 2 ou 1 | La valeur tombe dans la plage plausible d'une grandeur, sans autre preuve. Une piste, pas un résultat. |

Dans les séances de relevés en direct, trois niveaux de preuve ont été utilisés avant de changer un statut :

- **confirmé** : recoupé avec une mesure indépendante (PID normalisé lu en parallèle, autre calculateur, tableau de bord) ou retrouvé sur plusieurs actions annoncées dans au moins deux relevés ;
- **probable** : comportement cohérent sur un ou deux relevés, sans recoupement indépendant ;
- **hypothèse** : une seule observation, ou une échelle qui n'est pas comprise.

## Règles pour les formules et les sources

- Une formule reflète la nature de la valeur : signé seulement pour les grandeurs signées (courant, régime moteur), non signé pour un odomètre, une tension ou un compteur, même quand le résultat serait identique.
- Quand une grandeur se lit à plusieurs endroits (PID normalisé du Mode 01, superviseur `DA`, calculateur qui la produit), aucune source n'est prioritaire par principe. Comparer les lectures sur la précision (résolution, accord entre elles et avec le tableau de bord), la fiabilité (disponible dans tous les états utiles, sans trou, sans retard, décodage confirmé) et la rapidité (durée de la requête et effet sur toute la boucle de relevé, changements de calculateur compris), et retenir le meilleur choix d'ensemble.
- Consigner chaque choix avec les mesures qui le fondent. Chaque changement de calculateur coûte plusieurs commandes à l'adaptateur, ce qui compte du côté de la rapidité.
- Une contrainte d'outil ne justifie un écart à la définition normalisée que si elle a été constatée, et se présente alors comme un contournement.

## Pièges rencontrés

- Le superviseur (`DA`) et l'onduleur (`DF`) répondent à des numéros de DID que CanZE connaît sur la Zoe Ph2, mais avec d'autres longueurs et d'autres contenus. Les noms Zoe ne se transposent que sur le BMS (`DB`, `DC`) et, avec prudence, sur le calculateur de frein (`2D`).
- Le fichier `results.ecumap` de Pelican omet les DIDs dont la réponse longue a été tronquée par l'adaptateur (90 sur 2 761 ici). Compter à partir du journal brut (`db.sqlite`), et réassembler l'ISO-TP soi-même.
- Les décomptes de ce dépôt incluent les 90 réponses tronquées. Sans elles : `DA` 1 020, `DF` 661, `98` 80, `D4` 52.
- Car Scanner nomme les calculateurs d'après une table interne, souvent héritée de Nissan : cinq de ses treize noms 11 bits sont faux ou trompeurs sur cette voiture.
- Un DID constant sur un relevé peut varier dans un état qui n'a pas été essayé. « Constant » ne veut jamais dire « inutile ».
- Les actions annoncées à la voix précèdent l'horloge de l'enregistrement d'un délai variable (15 à 40 s dans nos relevés). Chaque relevé doit être recalé sur un évènement mesuré, par exemple un appui franc sur la pédale de frein.
