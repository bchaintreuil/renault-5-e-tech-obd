# Questions ouvertes et prochaines étapes

English version: [../en/08-open-questions.md](../en/08-open-questions.md)

Les contributions sont bienvenues sur chacun de ces points. Merci de suivre les [règles](01-method.md) : lecture seule, et aucune donnée qui identifie une voiture.

## Calculateurs

1. Quels calculateurs répondent dans d'autres états du véhicule (contact coupé, prête à rouler, charge AC, charge DC) ? La découverte a été faite voiture branchée, charge terminée (29 bits et Car Scanner), et contact mis (sondage 11 bits).
2. Pourquoi le calculateur d'airbag `752` et le chargeur à induction `7AA` sont-ils restés muets à un sondage et ont-ils répondu au suivant ? Un calculateur qui ne se réveille que dans certains états aurait échappé aux deux.
3. Qu'est `7F1`, qui ne sert que la lecture du VIN et ne figure dans aucune table connue ?
4. Qu'est exactement `98` ? Pompe à chaleur, circuit thermique de la batterie, ou les deux. Une de ses températures, `301B`, est probablement celle du liquide de la batterie. Un relevé avec chauffage, puis avec préconditionnement de la batterie, devrait le dire.
5. Que pilote `70C`, et quel est son fournisseur (`A701`, nom réseau `N1PANA0540`) ? Les noms publiés pour la Zoe ne se transposent pas.
6. Quels fournisseurs se cachent derrière `A427` (`98`), `D807` (`74D`) et `U2F` (`73F`) ? Les noms réseau font penser à Denso, Lear et Aptiv.
7. Où sont la caméra de recul, la caméra de surveillance du conducteur, les radars arrière, le sélecteur de marche et les commodos ?
8. Les autres finitions, la batterie de 40 kWh et les voitures qui partagent le même plan d'adresses (Alpine A290, Renault 4) exposent-elles les mêmes calculateurs, DIDs et références de logiciel ?

## Lecture

9. Un calculateur accepte-t-il plusieurs DIDs dans une seule requête `22` ? Cela multiplierait le débit des relevés.
10. Le combiné d'instruments `743` n'a été interrogé que sur quinze DIDs. Un balayage pourrait chercher le pourcentage affiché ou l'autonomie annoncée. Ne pas balayer `745`, `799` et `7CA` (voir [03-11-bit-bus.md](03-11-bit-bus.md)).
11. Pourquoi Pelican a-t-il chargé notre second fork du signalset et pas le premier (voir [06-tools.md](06-tools.md)) ? Le nom du fork est un candidat parmi d'autres.
12. **Réponses de plus de quatre octets :** les listes Car Scanner qui ont servi à nos relevés ne gardent que les premiers octets, quatre dans presque tous les cas. Pour 193 DIDs du superviseur et 48 du chargeur, les octets suivants ne sont connus que par le balayage statique, et personne n'a vu s'ils bougent. Des formules qui nomment les derniers octets, ou une sonde qui garde les réponses entières, le diraient.

## Conduite

13. **Niveau de régénération, auto hold, One Pedal :** non trouvés sur le superviseur, à l'arrêt avec une action à la fois comme sur route. Les autres calculateurs n'ont presque pas été lus pendant ces essais : chercher sur le calculateur de frein `2D` et du côté 11 bits.
14. **Onduleur `DF`** (663 DIDs, seule la vitesse suivie sans interruption) : courants de phase, températures, couple, régime moteur. Les meilleurs candidats pour un premier relevé sont dans [04-findings.md](04-findings.md). Vérifier l'hypothèse des flottants sur la plage `E1xx`.
15. **Calculateur de frein `2D` :** partage entre freinage régénératif et freinage par friction, échelle de la vitesse de lacet, zéro de l'accélération longitudinale `4B07`, échelle de la pression de freinage `4B0E`.
16. **Courant du pack sur le superviseur :** `DA` `03DB` a été contrôlé à l'arrêt et en charge. Son retard et son échelle en forte décharge ne sont pas connus. Si les deux sont bons, une liste pour un seul calculateur pourrait donner la puissance en roulant.
17. **Valeurs qui changent de palier avec la vitesse** (`DA` `10D4`, `E111`, `E14D`, `E150`) : à quoi servent-elles ? Les comparer aux ventilateurs, au compresseur et au son pour piétons pendant une accélération douce de 0 à 40 km/h.
18. Huit DIDs du superviseur changent sans raison trouvée : `015E`, `0174`, `01C8`, `0293`, `03DD`, `1243`, `30B0`, `E107`. Cinq font de même sur le chargeur : `0147`, `3031`, `5007`, `5026`, `5037`.

## Charge

19. **Rôle de `DA` `3048` :** puissance prévue, puissance permise, ou autre chose ? Le lire avec `F4B3`, `DB` `9018` et le courant du pack au début et à la fin d'une charge alternative.
20. **Charge alternative à 7 ou 11 kW, et sur une borne d'un autre calibre :** les relevés ne couvrent que la charge monophasée de faible puissance. Le signal pilote (`DA` `E187`, `3055`, `DD` `5032`) et les mesures du chargeur gardent-ils le même décodage, et où sont les trois phases ?
21. **V2L :** `DA` `3186` est la limite de décharge réglée par le conducteur. Le V2L s'arrête-t-il quand le pourcentage affiché l'atteint ? Et qu'est `314A`, qui portait la même valeur mais n'a pas suivi le réglage ?
22. **Préconditionnement de la batterie :** vu une fois, en route vers une borne rapide choisie dans la navigation de la voiture. `DA` `3073` est peut-être le chauffage du liquide. Qu'est-ce qui le déclenche, et à quelle distance et quelle température ?
23. **États de charge peu ou jamais relevés :** la fin d'une charge rapide, prise encore branchée (`DA` `305B` = 1, `501A` = 9, `E187` et `3055` à 100 %), a été relevée sur deux charges. Trappe ouverte et prise pas encore vue, `30A2` a lu 6 une fois dans chacun de deux relevés (une prise rapide, une alternative), et `501A` a lu brièvement 2 autour du branchement (une prise rapide) : l'état de la trappe ouverte, ou une phase de détection ? Une charge alternative qui atteint sa limite (`30A2` = 2 alors que `3050` reste à 1) n'est connue que par le balayage statique. Une charge programmée qui démarre seule n'a jamais été relevée. Les codes de `308D`, la cause de la fin, reposent sur quelques cas connus.
24. **`DA` `5003`, dix derniers évènements de la prise alternative :** les branchements et les départs programmés en font partie. Quoi d'autre ajoute une entrée : l'ouverture de la trappe, la fin d'une charge, le débranchement, le préconditionnement depuis l'application ? Le lire avant et après chaque geste.
25. **Températures de l'électronique de puissance** (`DD` `3022`, `3036`, recopiées dans `DA` `0259`) : l'échelle est établie, pas l'emplacement de la sonde.
26. Chauffage : l'échelle de la puissance du compresseur `DA` `31B3` n'a été contrôlée qu'à puissance modérée, et l'énergie du chauffage de l'habitacle `31D5` est une supposition. Relever les deux chauffage au maximum, à l'arrêt, avec la tension et le courant de la batterie.

## Batterie

27. La loi du pourcentage affiché sous 10 % environ et près du plein, et sur une autre voiture : dépend-elle de la santé de la batterie, de sa température ou du logiciel (voir [04-findings.md](04-findings.md)) ?
28. La fin d'une charge complète : tension du pack, et ce que fait la batterie après que le tableau de bord a affiché 100 % (remplissage, équilibrage des cellules, ou les deux).
29. Que compte `DB` `9215` ? La source en fait un compteur de charges partielles, mais il bouge plus souvent que le compteur de charges du superviseur. Le lire avant et après chaque branchement.
30. Qu'est-ce qui fait réécrire à la batterie le kilométrage gardé dans `DB` `91CF` ?
31. La tension 12 V du BMS, `DB` `9011` : le diviseur 1 024 vient de la source. Un multimètre trancherait.
32. L'état de santé `DB` `9003` n'a jamais bougé. Son échelle demande une voiture dont la batterie a vieilli.
33. `DC` n'a jamais été suivi en direct : impédance d'isolement, et DIDs qui ne font que doubler `DB`.

## Publication

34. Proposer les signaux confirmés au dépôt OBDb de ce modèle (filtres d'année-modèle pour les commandes qui ne répondent pas en 2026, formules corrigées pour `9005` et `9006`, numéro de cellule manquant dans `9256`).
35. Une version antérieure de la liste de [07-abrp.md](07-abrp.md) a été proposée au dépôt de PIDs d'ABRP. Mettre cette proposition à jour avec la liste actuelle (`soc_bms`, dont le rôle est inconnu, peut rester en dehors), en y disant ce qui n'a pas encore été contrôlé dans l'application (voir « Reste à vérifier » sur cette page).
36. Essayer dans Car Scanner les fichiers de capteurs de [09-car-scanner.md](09-car-scanner.md) : s'importent-ils, les masques de bits et les octets au-delà du dixième marchent-ils, quels codes désignent les autres unités (kW, kWh, W, Hz, mV, mΩ, h, hPa...), quel est le code de chaque rôle ABRP, et qu'envoie l'application pour chacun ?
