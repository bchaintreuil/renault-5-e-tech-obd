# Questions ouvertes et prochaines étapes

English version: [../en/08-open-questions.md](../en/08-open-questions.md)

Les contributions sont bienvenues sur chacun de ces points. Merci de suivre les [règles](01-method.md) : lecture seule, et aucune donnée qui identifie une voiture.

## Calculateurs

1. Quels calculateurs répondent dans d'autres états du véhicule (contact coupé, prête à rouler, charge AC, charge DC) ? La découverte a été faite voiture branchée, charge terminée (29 bits et Car Scanner), et contact mis (sondage 11 bits).
2. Pourquoi le calculateur d'airbag `752` ignore-t-il `3E 00` ? Un sondage avec `22 F1A0` devrait l'attraper, ainsi que tout autre calculateur au même comportement.
3. `F194` et `F195` des deux calculateurs trouvés en dernier (`714`, `7D8`) n'ont pas été lus.
4. Qu'est exactement `98` ? Pompe à chaleur, circuit thermique de la batterie, ou les deux. Un relevé avec chauffage, puis avec préconditionnement de la batterie, devrait le dire.
5. Que pilote `70C`, et quel est son fournisseur (`A701`, nom réseau `N1PANA0540`) ?
6. Quels fournisseurs se cachent derrière `e2cad` (BMS), `A427`, `D807`, `U2F`, `255414`, `B408` ?
7. Où sont la caméra de recul, la caméra de surveillance du conducteur, les radars arrière, le sélecteur de marche et les commodos, la surveillance de la pression des pneus ?
8. Les autres finitions et la batterie de 40 kWh exposent-elles les mêmes calculateurs, DIDs et références de logiciel ?

## Lecture

9. Relire les 90 réponses longues tronquées dans le balayage (`D4` 66, `DA` 20, `DF` 2, `98` 2), avec contrôle de flux.
10. Exploiter un balayage `22` complet des calculateurs 11 bits. Rien n'est publié pour eux au-delà de l'identification.
11. Un calculateur accepte-t-il plusieurs DIDs dans une seule requête `22` ? Cela multiplierait le débit des relevés.
12. Pourquoi Pelican ne charge-t-il pas un signalset forké (voir [06-tools.md](06-tools.md)) ?

## Décodage

13. **Niveau de régénération, auto hold, One Pedal, mode de conduite :** non trouvés sur le superviseur, à l'arrêt avec une action à la fois comme sur route. Chercher sur le calculateur de frein `2D` (204 DIDs) et du côté 11 bits.
14. **Onduleur `DF`** (663 DIDs, jamais relevé en direct) : régime moteur, couple, courants de phase, températures. Vérifier l'hypothèse des flottants sur la plage `E1xx`.
15. **Calculateur de frein `2D` :** vitesses de roue, freinage régénératif ou par friction, états du frein de parking, échelle de la vitesse de lacet.
16. **Chargeur `DD` en charge rapide DC**, et sur une borne triphasée.
17. **Superviseur contact coupé et hors charge :** fait à l'arrêt pour les DIDs constants sur un trajet, sans atteindre la veille du superviseur. Neuf états suivent cette veille pendant une charge ; il manque un relevé voiture en veille et hors charge. Reste à faire pour les DIDs qui varient sur un trajet.
18. Historique des charges du superviseur, `3063` à `3070` : plusieurs champs ne sont pas décodés.
19. Les températures supposées de `DA` et `DD` (brut - 40, ou brut / 10 - 40) : cinq sur `DA` égalent les températures batterie du BMS ; confirmer les autres face à un changement de température connu.
20. Chauffage : cinq DIDs du superviseur changent avec le conditionnement d'air sans distinguer le froid du chaud. Préconditionnement de l'habitacle, V2L : rien d'observé à ce jour. Préconditionnement de la batterie avant une charge rapide : aucun état du superviseur ne change au lancement de la navigation vers une borne, alors que le liquide de la batterie se réchauffe ensuite plus vite que sur un trajet ordinaire.

## Batterie

21. Tension du pack à 100 %, pour fixer la tension maximale par cellule. Quel DID porte l'état de charge affiché ? Sur huit relevés le tableau de bord est jusqu'à un point sous l'état de charge utilisateur du BMS à faible charge et jusqu'à un point au-dessus à forte charge, et il ne correspond ni à l'état de charge utilisateur ni à l'état de charge réel arrondis.
22. Que comptent réellement `9243` (énergie chargée), `9210` et `9215` (compteurs de charges) ? Sur une charge rapide, `9243` monte d'environ 98 % de l'énergie comptée par la borne et le compteur de charges partielles `9215` d'une unité. Même question pour `9245` et `9247`, qui comptent plus sur un trajet que tension fois courant.
23. Origine de l'écart constant entre le kilométrage du pack `91CF` et l'odomètre.
24. Courant `9284` à forte puissance et en charge rapide DC, face à une référence.
25. `9013`, `9014` : sont-ils vraiment le minimum et le maximum des 12 sondes ?
26. Trier les DIDs de `DC` qui ne font que doubler `DB`.

## Publication

27. Proposer les signaux confirmés au dépôt OBDb de ce modèle (filtres d'année-modèle pour les commandes qui ne répondent pas en 2026, formules corrigées pour `9005` et `9006`, numéro de cellule manquant dans `9256`).
28. Proposer la liste ABRP ([07-abrp.md](07-abrp.md)) au dépôt de PIDs d'ABRP.
