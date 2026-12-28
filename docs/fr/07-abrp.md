# A Better Routeplanner (ABRP)

English version: [../en/07-abrp.md](../en/07-abrp.md)

Une configuration fonctionnelle de l'« OBD PID editor » d'ABRP pour la Renault 5 E-Tech (52 kWh, année-modèle 2026), construite à partir des décodages de ce dépôt. Lecture seule (service UDS `22`). Toutes les clés ont été lues dans l'application, voiture à l'arrêt, d'abord hors charge, puis au début d'une charge AC, `soc` avec une équation qui a changé depuis (voir « Comportement de l'application »). Ce que l'application affiche avec cette version en roulant, pendant une charge DC et à la fin d'une charge n'a pas encore été contrôlé (voir « Reste à vérifier »). Pour la saisir dans l'application, suivre [Pas à pas](#pas-à-pas).

La page donne aussi un [modèle de véhicule](#modèle-de-véhicule) pour ABRP, qui sert avec ou sans adaptateur OBD.

## Pas à pas

Comment saisir la [configuration](#configuration) de cette page dans l'application. Les captures ont été prises sur un iPhone en décembre 2026, avec l'application en français : les noms lus à l'écran sont entre guillemets. Les numéros orange sont ceux des étapes. L'heure du téléphone, les identifiants, une autre connexion du véhicule et les valeurs lues sur la voiture sont coupés ou masqués, sauf deux vitesses qui indiquent 0 à l'arrêt. L'interface montrée appartient à la société qui publie ABRP.

### Avant de commencer

- **Un adaptateur Bluetooth Low Energy (BLE).** ABRP ne prend pas en charge le Bluetooth classique et donne [une liste d'adaptateurs](https://abrp.featurebase.app/en/help/articles/7457755-choosing-an-obd-device).
- **La voiture à l'arrêt et allumée,** le téléphone à côté, et l'adaptateur libre : si une autre application comme Car Scanner y est connectée, ABRP ne peut pas s'en servir.
- **La [configuration](#configuration) sous la main.** Copier et coller plutôt que taper : un seul caractère faux suffit à faire échouer une ligne, ou à envoyer une autre requête que celle voulue.
- **Seulement des requêtes de lecture.** L'éditeur prévient que de mauvaises commandes peuvent abîmer la voiture. Dans cette liste, chaque ligne envoyée à la voiture commence par `22`, une requête de lecture ; les lignes qui commencent par `AT` règlent seulement l'adaptateur. Ne pas ajouter une commande que l'on ne comprend pas.

### Connecter l'adaptateur

1. **Ajouter l'adaptateur OBD.** Le brancher sur la prise OBD. Dans ABRP, ouvrir les réglages, choisir le véhicule, puis ses connexions (`Settings`, puis `Edit Connections`, dans l'aide d'ABRP en anglais). Sur la ligne « Adaptateur OBD », toucher « Connecter » et suivre l'application. La ligne doit finir sous « Connexions ajoutées », comme ci-dessous.
2. **Ouvrir « Éditeur OBD PID »,** plus bas sur le même écran, sous « Commandes OBD avancées ».

<img alt="Écran des connexions. 1 : adaptateur OBD, sous les connexions ajoutées. 2 : éditeur OBD PID, sous les commandes OBD avancées." src="../images/abrp/01-connections.png" width="280" align="top">

### Saisir les commandes

3. **« Version du protocole OBD » :** choisir `7`.
4. **« Commande de maintien en direct » :** laisser le champ vide.
5. **« Commandes d'initialisation » :** ajouter les sept lignes de la [configuration](#configuration), dans son ordre, avec « Ajouter une commande ». Si la liste contient déjà d'autres commandes, en faire une capture d'écran, puis les supprimer : « Supprimer la commande » est en bas de chaque fiche.
6. **« Commandes de récupération de données » :** vider la liste de la même façon si elle n'est pas vide, puis ajouter les lignes du tableau placé sous « Boucle » dans la [configuration](#configuration), dans son ordre, comme expliqué plus bas.

<img alt="Écran de l'éditeur, avec les quatre réglages à remplir, numérotés de 3 à 6, et le test, numéroté 7." src="../images/abrp/02-editor.png" width="280" align="top"> <img alt="Deux écrans : le choix du protocole, avec 7 coché parmi 6, 7 et générique, et le champ vide de la commande de maintien." src="../images/abrp/03-protocol-and-keep-alive.png" width="280" align="top"> <img alt="Les sept commandes d'initialisation, de ATZ à ATFCSM1." src="../images/abrp/04-init-commands.png" width="280" align="top">

Le tableau placé sous « Boucle » donne vingt-deux lignes, car chacune de ses deux rangées de commandes `AT` en contient trois, à saisir une par une. L'ordre compte : les lignes `AT` choisissent le calculateur qui répond aux lignes suivantes. Chaque ligne a sa propre fiche, où « Commande OBD » contient la commande :

| Champ de la fiche | Commande `AT` | Commande `22`, type `Number` | Commande `22`, type `Boolean` |
|---|---|---|---|
| Clé de télémétrie | Vide | Colonne « Clé » | Colonne « Clé » |
| Équation | Vide | Colonne « Équation » | Colonne « Équation » |
| Type de données | `Number` | `Number` | `Boolean` |
| Minimum, Maximum | Vides | Colonnes « Min » et « Max » | Absents |
| Associations | 0 | 0 | 0 |

<img alt="Fiche d'une commande AT : seule la commande ATSHDADBF1 est remplie." src="../images/abrp/05-command-at.png" width="280" align="top"> <img alt="Fiche de la commande 2291C8 : clé soe, équation INT24(A:B:C), type Number, minimum 0, maximum 60000." src="../images/abrp/06-command-number.png" width="280" align="top"> <img alt="Fiche de la commande 223050 : clé is_charging, équation A==1, type Boolean, pas de bornes, 0 association." src="../images/abrp/07-command-boolean.png" width="280" align="top">

Aucun bouton ne valide une fiche : revenir à la liste avec la flèche en haut à gauche, et l'application garde ce qui a été saisi. [L'aide d'ABRP](https://abrp.featurebase.app/en/help/articles/2478825-obd-pid-editor) parle d'un bouton « update » (mettre à jour), que l'application utilisée ici en décembre 2026 n'a pas. La configuration entière se sauvegarde à l'étape 10, sur l'écran de test.

Une fois tout saisi, la liste se lit comme ci-dessous (les deux captures se recouvrent), et l'écran de l'éditeur compte 7 commandes d'initialisation et 22 commandes de données.

<img alt="Commandes de données, première partie : de ATSHDADBF1 à ATCRA18DAF1DA." src="../images/abrp/08-data-commands-1.png" width="280" align="top"> <img alt="Commandes de données, seconde partie : de 229284 à 220296, la dernière." src="../images/abrp/09-data-commands-2.png" width="280" align="top">

### Tester, puis sauvegarder

7. **« Identifiant du paramètre de test »** (traduction maladroite de « test PIDs », tester les PIDs), sur l'écran de l'éditeur : le toucher pour ouvrir l'écran de test, « Tester les PID ».
8. **« Démarrer » :** l'application se connecte à l'adaptateur, envoie les commandes d'initialisation, puis les commandes de données. Si la connexion échoue, voir [Si quelque chose ne marche pas](#si-quelque-chose-ne-marche-pas).
9. **Lire le résultat.** Les commandes d'initialisation et de récupération de données doivent indiquer « Réussi ». La commande de maintien indique « Inutile », ce qui est normal puisqu'elle est vide. Faire ensuite défiler « Données TLM analysées » : chacune des seize clés du tableau doit avoir une valeur. L'application ajoute elle-même `power` et `speed`. Comparer `odometer`, `ext_temp` et `soc` avec le tableau de bord ; pour `soc`, un écart d'environ 3 points est normal près du vide et près du plein (voir les notes de la configuration).
10. **« Sauvegarder »,** une fois le test réussi.

<img alt="Écran de test : résultat des trois groupes de commandes (9), journal, valeurs lues, bouton Sauvegarder (10), bouton Démarrer (8). Les identifiants et la tension sont masqués." src="../images/abrp/10-test.png" width="280" align="top">

Ensuite :

- Dans « Données temps réel » du véhicule, les valeurs lues par cette liste doivent porter la mention « OBD », avec un âge récent. D'autres, comme l'autonomie ou la capacité, peuvent venir d'une autre source, et cet écran ne montre pas toutes les clés de la liste.
- « Soumettre la configuration » et « Réinitialiser la configuration » ne sont pas nécessaires.
- La liste est [enregistrée sur le téléphone](https://abrp.featurebase.app/p/enable-obd-pid-editor-in-web-interface-for-protocol-porting), selon l'équipe d'ABRP : s'attendre à la saisir de nouveau sur un autre téléphone.
- Ne pas publier telle quelle une capture du test : son journal montre l'identifiant de l'adaptateur et un numéro de véhicule, et ses valeurs comprennent l'odomètre.
- Retirer l'adaptateur en quittant la voiture. ABRP [prévient](https://abrp.featurebase.app/en/help/articles/8378485-link-your-vehicle-via-an-obd-device) que tous les adaptateurs BLE qu'il connaît acceptent à certains moments la connexion de n'importe quelle personne à proximité.

### Si quelque chose ne marche pas

| Ce que l'on voit | Ce qu'il faut vérifier |
|---|---|
| « Adaptateur OBD » n'est pas proposé | Le véhicule choisi dans ABRP : sans cette ligne, ABRP ne prend pas en charge l'OBD pour lui. L'équipe d'ABRP a [annoncé](https://abrp.featurebase.app/p/obd-support-for-renault-5-e-tech) cette prise en charge pour la Renault 5 en juillet 2025, sans nommer les versions. Sur la voiture étudiée, l'OBD a servi avec un modèle personnalisé, tiré de la Renault 5 E-Tech 52 kWh d'ABRP (voir [Modèle de véhicule](#modèle-de-véhicule)). L'autre voie est Car Scanner, voir [09-car-scanner.md](09-car-scanner.md) |
| L'adaptateur n'est pas trouvé, ou l'initialisation échoue | La voiture est allumée, l'adaptateur est un modèle BLE, le téléphone autorise ABRP à utiliser le Bluetooth, et aucune autre application n'est connectée à l'adaptateur |
| Le test indique que l'adaptateur n'est pas connecté, alors que « Données temps réel » le montre connecté, avec ses valeurs | Un bug de l'application, vu avec la version 8.0.3 sur un iPhone et [signalé à ABRP](https://abrp.featurebase.app/en/p/obd-pid-editor-unable-to-test-and-save-custom-pids) (un message que les autres utilisateurs ne voyaient pas encore en décembre 2026). L'application semble continuer à lire l'adaptateur en arrière-plan. Débrancher l'adaptateur de la prise OBD, le rebrancher et toucher aussitôt « Démarrer ». Recommencer si nécessaire, jusqu'à ce que le test réussisse : la configuration peut alors être sauvegardée |
| Toutes les valeurs d'un calculateur manquent | Les trois lignes `AT` placées avant elles, et leur ordre |
| Une seule valeur manque | La commande, la clé et l'équation de cette ligne, puis ses bornes |
| L'énergie restante affiche 0 | L'équation de `soe` doit donner des Wh, pas des kWh |
| Les données temps réel suivent encore une équation que l'on a changée | Sauvegarder de nouveau, fermer l'application, la rouvrir et regarder l'équation dans l'éditeur. Cela peut ne pas suffire : [un autre utilisateur](https://abrp.featurebase.app/p/obd-pid-editor-custom-soc-equation-not-applied-during-live) l'a fait, le test montrait la nouvelle équation, et les données temps réel gardaient l'ancienne. Ce signalement n'avait pas de solution en décembre 2026 |

Les deux premières lignes suivent les réponses de l'équipe d'ABRP et [son aide](https://abrp.featurebase.app/en/help/articles/8256644-i-cannot-seem-to-link-my-vehicle-via-obd-what). L'échec de connexion, son contournement et l'énergie à zéro ont été vus sur la voiture étudiée. La dernière ligne suit le signalement vers lequel elle renvoie, et n'a pas été vue sur la voiture étudiée. Les autres lignes se déduisent du fonctionnement de la liste.

## Modèle de véhicule

La configuration de cette page dit à ABRP ce que fait la voiture. Le modèle de véhicule lui dit combien la voiture consomme et à quelle vitesse elle se recharge, et c'est là-dessus que repose un trajet planifié. Le modèle d'ABRP pour cette version est « Renault 5 E-Tech », finition « EV52 », année 2025. Le propriétaire l'a modifié dans l'éditeur de modèles personnalisés d'ABRP et partage le résultat, pour que toute personne qui a cette version puisse l'ajouter.

- **Lien d'import :** <https://abetterrouteplanner.com/home/app/vehicles/import/01a1e324-036f-7aee-b1dd-c7f38515ebc9>
- **Identifiant du modèle (« Vehicle model ID ») :** `01a1e324-036f-7aee-b1dd-c7f38515ebc9`

Par rapport au modèle d'ABRP, il prévoit une consommation plus basse d'environ 3 % à 90 km/h, plus haute de 3 % à 110 km/h et de 8 % à 130 km/h, et il se recharge selon une courbe tirée d'essais publiés. Il s'est montré plus proche de la consommation réelle sur les trajets du propriétaire, en moyenne, mais rien ne le prouve pour une autre voiture. Pour l'importer, les deux parties suivantes suffisent : le reste dit d'où vient chaque valeur.

Il marche sans adaptateur OBD. Pour l'utiliser avec la configuration de cette page, ajouter d'abord le modèle, le choisir dans ABRP, puis connecter l'adaptateur : ABRP rattache l'adaptateur à un véhicule enregistré.

### À quelle voiture il convient

- **La Renault 5 E-Tech 52 kWh, 110 kW (150 ch), d'avant la mise à jour de gamme annoncée fin août 2026** (« 26a » ici). Le nom du modèle dit 2026, mais les essais et les fiches techniques dont il est tiré décrivent des voitures construites depuis 2024, avec la même batterie et le même moteur.
- **Après cette mise à jour (« 26b »), la consommation qu'il prévoit est sans doute trop haute.** Renault annonce maintenant jusqu'à 430 km WLTP au lieu de 410 km, avec [une garde au sol abaissée, de nouveaux rétroviseurs et une électronique de batterie optimisée](https://www.electrive.com/2026/08/25/renault-5-gains-more-range-and-new-entry-level-lfp-version/). Nous n'avons trouvé aucune annonce d'un changement de la recharge rapide pour cette batterie : Renault donne toujours 100 kW, et 30 minutes de 15 à 80 %.
- **Ni la version 40 kWh, ni la Five, ni l'Alpine A290,** dont la batterie, la puissance ou la carrosserie diffèrent.

### L'ajouter à ABRP

1. **Ouvrir le lien d'import** dans un navigateur et se connecter à ABRP. Un compte est nécessaire : sans lui, le lien ne mène qu'à la page de connexion.
2. **Choisir « Add vehicle » (ajouter le véhicule).** La page s'appelle « Enter a vehicle model ID » (saisir l'identifiant d'un modèle), et l'identifiant y est déjà rempli. Elle ne montre pas les valeurs.
3. **Vérifier les valeurs :** sur la page « Custom Vehicles » (véhicules personnalisés) du site d'ABRP, ouvrir le nouveau véhicule. Son résumé doit correspondre à l'image ci-dessous.
4. **Le choisir dans l'application :** d'après [l'aide d'ABRP](https://abrp.featurebase.app/en/help/articles/5577371-select-and-save-a-vehicle), les modèles personnalisés sont en haut de la liste des véhicules, sous « Custom vehicles ».

<img alt="Résumé du modèle personnalisé dans ABRP : chaque réglage changé, avec la valeur du modèle d'ABRP puis la nouvelle. Les mêmes valeurs sont dans le tableau plus bas." src="../images/abrp/11-model-summary.png" width="280" align="top">

**Si le lien ne marche pas,** ouvrir [la page des véhicules](https://abetterrouteplanner.com/home/app/vehicles) du site d'ABRP et choisir « Add vehicle », puis « Import from ID » (importer à partir de l'identifiant). Si l'identifiant ne marche pas non plus, partir de « Renault 5 E-Tech », finition « EV52 », et recopier les valeurs qui suivent. Mettre « Physical properties » (propriétés physiques) sur « Custom » : sur « Inherit », ABRP a calculé exactement la consommation de son propre modèle dans nos simulations, comme si l'autonomie saisie ne comptait pas.

Nous avons lu ces étapes dans le code public du site d'ABRP, sans importer le modèle avec un autre compte. ABRP dit que le lien permet aux autres de « créer un véhicule personnalisé avec les mêmes réglages » (en anglais dans le texte) : un modèle importé est donc sans doute une copie à part, qui ne suit pas les changements ultérieurs de l'original.

### Valeurs

Ce sont les valeurs du 28 décembre 2026, pour que le modèle puisse se saisir à la main. L'éditeur utilisé est en anglais : les noms des réglages sont donnés tels quels.

| Réglage | Ce modèle | Modèle d'ABRP | D'où vient la valeur |
|---|---|---|---|
| Trim, Model year (finition, année) | 52 kWh 150 ch – 26, 2026 | EV52, 2025 | Nom de la version |
| Heat pump (pompe à chaleur) | Yes | No | [Fiche technique de Renault](https://cdn.group.renault.com/ren/gb/transversal-assets/brochures/mobile-brochure-tech-spec/mobile-tech-spec-R5.pdf) pour cette version. Ce réglage n'a rien changé dans nos simulations, jusqu'à -5 °C |
| Charge curve (courbe de charge) | Power curve, 23 points | Générée par ABRP | Essais publiés, voir [Courbe de charge](#courbe-de-charge) |
| Peak DC (puissance DC maximale) | 100 kW | 103 kW | Fiche technique. C'est le sommet de la courbe, pas un champ à remplir |
| Max AC power (puissance AC maximale) | 11 kW | Non affiché | Fiche technique |
| Cycle, puis Range (autonomie) | @110 km/h, 287 km | @110 km/h, 299 km | Estimation, voir [Consommation](#consommation) |
| Physical properties (propriétés physiques) | Custom | Non affiché | Nécessaire pour les cinq réglages suivants |
| Kerb weight (masse à vide) | 1449 kg | Non affiché | [Renault](https://cdn.group.renault.com/ren/ie/brochures/r5-brochure.pdf.asset.pdf/1774605299826.pdf) : 1449 à 1460 kg, sans le conducteur |
| Height (hauteur) | 1498 mm | Non affiché | [Renault](https://www.renault.fr/faq-vehicules/r5-e-tech-electrique/dimensions-poids-habitabilite.html) |
| Width (largeur) | 1808 mm | Non affiché | La même page. La notice donne cette largeur rétroviseurs repliés, et 1774 mm sans eux |
| Body shape (carrosserie) | Hatchback/Wagon | Non affiché | Carrosserie à cinq portes |
| Aerodynamic efficiency (efficacité aérodynamique) | 0 %, curseur tout à gauche (« Boxy ») | 50 % | Trajets simulés, voir [Consommation](#consommation) |

Les autres réglages sont ceux du modèle d'ABRP, et ils correspondent à la voiture : un moteur (single), traction avant (FWD), 52 kWh utilisables, CCS, 400 V, NMC, préconditionnement DC sur « Yes ». Le modèle ne contient aucune tension de batterie : avec une courbe de puissance, l'éditeur n'a pas de champ pour elle.

### Courbe de charge

Dans l'éditeur, choisir « Power curve » (courbe de puissance), puis saisir les 23 points :

| SoC (%) | kW | SoC (%) | kW | SoC (%) | kW |
|---|---|---|---|---|---|
| 0 | 85 | 40 | 86 | 80 | 45 |
| 5 | 95 | 45 | 80 | 85 | 36 |
| 10 | 100 | 50 | 75 | 90 | 33 |
| 15 | 100 | 55 | 70 | 92 | 30 |
| 20 | 100 | 60 | 65 | 95 | 20 |
| 25 | 98 | 65 | 61 | 98 | 15 |
| 30 | 95 | 70 | 57 | 100 | 12 |
| 35 | 90 | 75 | 53 | | |

<img alt="La courbe dans l'éditeur d'ABRP : 85 kW à 0 %, 100 kW de 10 à 20 %, puis une baisse lente jusqu'à 45 kW à 80 % et 12 kW à 100 %." src="../images/abrp/12-model-charge-curve.png" width="400" align="top">

Ces points n'ont pas été lus sur la voiture étudiée. Ils viennent de médianes d'essais et de courbes publiés, arrondies, avec des valeurs interpolées entre elles. En plus des sources du tableau ci-dessous, la courbe de Fastned, deux essais de l'Alpine A290, qui a la même batterie, et les relevés publiés d'un autre propriétaire ont servi. Nous avons rouvert les sources du tableau en décembre 2026 :

| Source | Maximum | À 50 % | À 80 % | 10 à 80 % |
|---|---|---|---|---|
| Cette courbe | 100 kW | 75 kW | 45 kW | Environ 31 min, calcul d'ABRP |
| [Input](https://www.inputmag.dk/elbilguiden/ladekurve/), mesuré à 21 °C | 101 kW | 78 kW | 50 kW (à 79 %) | 31 min |
| [Automobile Propre](https://www.automobile-propre.com/articles/essai-renault-5-electrique-les-temps-de-recharge-et-de-voyage-de-notre-supertest/), mesuré | 102 kW | 75 kW (graphique) | 49 kW | 30 min |
| [ADAC](https://assets.adac.de/image/upload/Autodatenbank/Autotest/at6481-renault-r5-e-tech-electric-150-comfort-range-52-kwh-techno/renault-r5-e-tech-electric-150-comfort-range-52-kwh-techno.pdf), mesuré | 103 kW | Environ 76 kW (graphique) | 50 kW | 30 min |
| [Caradisiac](https://www.caradisiac.com/renault-5-electrique-les-vraies-consommations-et-autonomies-sur-route-autoroute-et-en-ville-211982.htm), mesuré | 101 kW | Environ 75 kW (graphique) | 43 kW | 31 min |
| [evkx](https://evkx.net/models/renault/5/5_e-tech_52kwh_150hp/chargingcurve/), origine de la courbe non indiquée | 100 kW | 75 kW | 45 kW | 31 min |

Ses limites :

- **Elle est plus basse que la médiane de ces sources par endroits.** Les deux concordent à 2 kW près environ de 10 à 75 %. À 80 %, la courbe donne 45 kW et la médiane environ 48 kW ; à 95 %, 20 kW et environ 32 kW. Sous 10 %, elle repose sur evkx seul.
- **Elle vaut pour une batterie chaude.** Avec une batterie entre 8 et 10 °C, [Automobile Propre](https://www.bevolt.com/fr-fr/automobile/essais-et-tests/supertests-electrique/256480-supertest-0-c-la-renault-5-e-tech-a-t-elle-peur-de-lhiver/) a mesuré 36 minutes de 10 à 80 %, et 31 minutes après un préconditionnement. [Auto Express](https://www.autoexpress.co.uk/renault/5) n'a jamais vu plus de 87 kW.
- **Elle n'est contrôlée qu'en partie sur la voiture étudiée.** Pendant la seule charge rapide suivie en détail sur le calculateur de la batterie (BMS), la puissance correspondait à la courbe sur la plus grande partie de la charge. Elle était plus faible au début, quand la batterie n'était pas encore chaude. Ni la partie à 100 kW ni la fin de la courbe n'ont été suivies en détail. Les autres charges rapides, sauf celles qui sont allées jusqu'à 100 %, ont duré quelques pour cent de plus que le calcul d'ABRP.
- **La toute fin est incertaine.** La courbe donne environ 25 minutes de 80 à 100 %. Les essais d'Input et d'Automobile Propre affichent 100 % au bout de 20 à 22 minutes, mais dans le second la charge ne s'est arrêtée qu'au bout de 33 minutes, et Auto Express compte 34 minutes. Sur la voiture étudiée aussi, la fin d'une charge jusqu'à 100 % a duré plus longtemps que le calcul. Ne pas se fier à cette courbe pour prévoir une charge rapide jusqu'à 100 %.

### Consommation

- **Autonomie à 110 km/h.** 52 kWh sur 287 km font 181 Wh/km, ce qu'ABRP appelle la [consommation de référence](https://abrp.featurebase.app/en/help/articles/3305478-reference-consumption). C'est une estimation tirée de deux séries d'essais publiés, celles d'Automobile Propre et de Bjørn Nyland, et le calibrage d'ABRP sur la voiture étudiée concordait avec elle. Avec une troisième série, celle d'ArenaEV, la moyenne serait plus proche de 295 km. C'est un point de départ : avec des données en direct, ABRP peut calibrer cette valeur sur votre voiture.
- **Efficacité aérodynamique.** Des trajets du propriétaire ont été simulés dans ABRP avec six positions de ce curseur : plus il est à gauche, plus les prévisions se rapprochent de la consommation réelle, en moyenne. Les mesures de l'ADAC vont dans le même sens : un coefficient de traînée de 0,32 et une surface frontale de 2,33 m². Pour cette carrosserie, le code public de l'éditeur d'ABRP va de 0,33 à 0 % jusqu'à 0,23 à 100 %, et tire de cette hauteur et de cette largeur une surface frontale de 2,30 m². ABRP ne documente pas ce curseur, et nous ne savons pas si son planificateur utilise les mêmes nombres.
- **Limites de ce réglage.** Les six positions ont été simulées à des vitesses supérieures de 5 % aux limites, ce qui avantage la prévision la plus basse, et l'essai n'a pas été refait aux limites. La façon dont la consommation monte avec la vitesse dans les essais publiés conviendrait plutôt à une position entre 15 et 65 %. L'effet est faible : entre 0 et 50 %, moins de 2 % à une vitesse stable de 90 à 130 km/h, et environ 3 % en ville.

### Est-il plus précis que le modèle d'ABRP ?

Sur les trajets du propriétaire, oui, en moyenne. Rien ne le prouve pour une autre voiture. Les deux modèles ont été comparés en décembre 2026 par des consommations calculées par ABRP.

**Sur les trajets de la voiture étudiée,** rejoués sur une quinzaine d'itinéraires :

- l'énergie totale était juste à 2 % près avec les deux modèles ;
- itinéraire par itinéraire, l'erreur moyenne était plus petite avec ce modèle, le plus proche des deux sur un peu plus de la moitié des itinéraires. Il évite surtout les plus grosses erreurs : le modèle d'ABRP avait un peu plus d'itinéraires à moins de 10 % de la consommation réelle ;
- le modèle d'ABRP comptait trop à basse vitesse et pas assez sur autoroute. Ce modèle a le même défaut, mais son erreur est plus de deux fois plus petite ;
- limites : un conducteur, une voiture, un automne, très peu d'autoroute, environ la moitié des itinéraires parcourus une seule fois, et des simulations sans vent ni circulation.

**Sur un parcours presque plat, surtout sur autoroute, à 20 °C,** en Wh/km, à côté des consommations publiées par des essais à ces vitesses, faits entre 14 et 20 °C quand la température est donnée :

| Vitesse | Ce modèle | Modèle d'ABRP | Essais publiés |
|---|---|---|---|
| 90 km/h | 143 | 147 | [126](https://www.arenaev.com/renault_5_etech_real_world_range_test-news-5004.php), [136](https://www.zerofy.net/ev-database.html), [145](https://www.automobile-propre.com/articles/essai-renault-5-electrique-toutes-les-consommations-et-autonomies-mesurees-de-notre-supertest/) |
| 110 km/h | 185 | 179 | 186 |
| 130 km/h | 236 | 219 | 199, 216, [234](https://www.largus.fr/actualite-automobile/renault-5-electrique-2024-quelle-est-son-autonomie-reelle-30036597.html), 236 |

Ce modèle suit les essais aux consommations les plus élevées, ceux d'Automobile Propre (145, 186 et 236) et de L'argus (234). L'article d'hiver d'Automobile Propre donne 226 au lieu de 236 pour la même mesure. À 130 km/h, le modèle d'ABRP est plus proche d'ArenaEV (216) et de Caradisiac (199).

À vitesse stable, ce modèle est donc du côté prudent des essais publiés. Sur les trajets autoroutiers de la voiture étudiée, sa prévision était encore un peu trop basse : garder une marge à l'arrivée.

La courbe de charge du modèle d'ABRP n'a pas été comparée à des charges réelles.

## Ce que propose l'éditeur

- La version du protocole OBD (`7`), une commande de maintien, des commandes d'initialisation envoyées une fois à l'adaptateur ELM327, et des commandes de données envoyées en boucle, dans l'ordre.
- Chaque commande de données a une clé de télémétrie, une équation et un type. Un `Number` a aussi un minimum et un maximum ; un `Boolean` n'a ni l'un ni l'autre, et son équation est une condition comme `A==1`. Aucun champ ne désigne le calculateur. Les « associations » remplacent certains résultats de l'équation par une autre valeur ; cette configuration n'en utilise aucune.
- Un bouton d'essai, un bouton « soumettre la configuration » et un bouton « réinitialiser la configuration ». Le bouton pour sauvegarder est sur l'écran de test.

### Clés de télémétrie

D'après la documentation de l'API Telemetry d'ABRP :

| Clé | Unité | Description d'ABRP |
|---|---|---|
| `soc` | % | État de charge, de préférence celui du tableau de bord |
| `power` | kW | Puissance instantanée, positive en sortie de batterie, négative en charge |
| `speed` | km/h | Vitesse du véhicule |
| `is_charging` | 0 ou 1 | 1 pendant la charge |
| `is_dcfc` | 0 ou 1 | 1 pour une charge rapide DC |
| `is_parked` | 0 ou 1 | 1 si P est engagé ou si le conducteur est parti |
| `capacity` | kWh | Capacité utilisable estimée |
| `soe` | kWh | Énergie dans la batterie |
| `soh` | % | État de santé |
| `ext_temp` | °C | Température extérieure |
| `batt_temp` | °C | Température de la batterie |
| `voltage` | V | Tension du pack |
| `current` | A | Courant du pack, même signe que `power` |
| `odometer` | km | Odomètre |

`kwh_charged`, `soc_bms`, `soc_factor`, `batt_temp_min`, `batt_temp_max` et `vehicle_reported_speed` sont proposées par le sélecteur de l'application mais absentes de cette documentation.

Pour son calibrage de la consommation, ABRP demande `speed`, `power` et `is_charging` au moins toutes les 10 s et recommande 5 s. La boucle doit rester courte.

### Équations

`A`, `B`, `C`... sont les octets de données, `A` étant le premier octet après l'écho `62 xx xx`. Une équation ne lit qu'une seule commande. La syntaxe de l'application diffère de celle du README du dépôt de PIDs d'ABRP : l'application utilise `INT16(A:B)`, `INT24(A:B:C)` et `INT32(SIGNED(A):B:C:D)` avec des deux-points.

### Plusieurs calculateurs : des commandes AT dans la boucle

L'en-tête n'est pas un champ de la commande. La liste officielle de la Zoe Ph2 d'ABRP interroge pourtant deux calculateurs en plaçant des commandes AT dans la boucle, et l'éditeur les y accepte sans clé ni équation. L'en-tête, le filtre de réception et l'en-tête de contrôle de flux doivent tous être basculés à chaque changement.

L'adressage fonctionnel avec un filtre de réception large n'a pas été retenu : plusieurs DIDs existent sur plusieurs calculateurs, et rien ne dit qu'ABRP trie les réponses par émetteur.

## Configuration

Protocole : `7`. Commande de maintien : laissée vide.

Initialisation : `ATZ`, `ATE0`, `ATAL`, `ATCP18`, `ATSP7`, `ATFCSD300000`, `ATFCSM1`.

Boucle :

| Commande | Clé | Type | Équation | Min | Max |
|---|---|---|---|---|---|
| `ATSHDADBF1`, `ATCRA18DAF1DB`, `ATFCSH18DADBF1` | | | | | |
| `2291C8` | `soe` | `Number` | `INT24(A:B:C)` | 0 | 60000 |
| `229003` | `soh` | `Number` | `0.01*INT16(A:B)` | 50 | 105 |
| `229012` | `batt_temp` | `Number` | `INT16(A:B)/16-40` | -40 | 80 |
| `229013` | `batt_temp_min` | `Number` | `INT16(A:B)/16-40` | -40 | 80 |
| `229014` | `batt_temp_max` | `Number` | `INT16(A:B)/16-40` | -40 | 80 |
| `229006` | `voltage` | `Number` | `0.0009765625*INT32(A:B:C:D)` | 230 | 420 |
| `229284` | `current` | `Number` | `0.001*INT32(SIGNED(A):B:C:D)*-1` | -400 | 600 |
| `229002` | `soc` | `Number` | `0.01*INT16(A:B)` | -5 | 105 |
| `229243` | `kwh_charged` | `Number` | `0.001*INT32(A:B:C:D)` | 0 | 1000000 |
| `229001` | `soc_bms` | `Number` | `0.01*INT16(A:B)-3` | -5 | 105 |
| `ATSHDADAF1`, `ATCRA18DAF1DA`, `ATFCSH18DADAF1` | | | | | |
| `22F4A6` | `odometer` | `Number` | `0.1*INT32(A:B:C:D)` | 0 | 1000000 |
| `2201F0` | `vehicle_reported_speed` | `Number` | `0.01*INT16(A:B)` | 0 | 200 |
| `22F446` | `ext_temp` | `Number` | `A-40` | -40 | 80 |
| `223050` | `is_charging` | `Boolean` | `A==1` | | |
| `223088` | `is_dcfc` | `Boolean` | `A==1` | | |
| `220296` | `is_parked` | `Boolean` | `A==1` | | |

Notes :

- **`soe` en Wh.** La documentation de l'API dit kWh, mais avec une équation en kWh l'application affiche zéro. Rester en Wh.
- **Les bornes** viennent des caractéristiques publiées du pack (92 cellules NMC en série, moteur de 110 kW, charge DC de 100 kW), avec des marges. Ce ne sont pas des seuils du constructeur. La borne haute de la tension est large exprès : à la fin de la seule charge complète relevée, le pack a atteint environ 396 V, ce qui est une observation, pas une limite publiée par le constructeur.
- **Signe.** `SIGNED` n'est utilisé que pour le courant. La tension et l'odomètre sont non signés.
- **`soc`** reçoit la charge utilisateur du BMS (`9002`), sans correction. Ce n'est pas le pourcentage du tableau de bord, qu'ABRP demande de préférence : aucun des DIDs lus jusqu'ici ne le contient. Sur la voiture étudiée, `9002` donne environ 3 points de plus que le tableau de bord près du vide, reste à un point près environ au milieu de l'échelle (entre 45 et 70 % à peu près), et donne environ 3 points de moins près du plein. ABRP peut donc indiquer qu'il reste quelques pour cent alors que le tableau de bord est proche de 0 : en tenir compte en choisissant le niveau de charge à l'arrivée. La valeur est envoyée telle quelle parce que l'écart n'a été mesuré que sur une voiture, et qu'il peut changer avec la version, l'état de santé, la température ou le logiciel.
- **Pourcentage du tableau de bord, expérimental.** Il peut se calculer à partir de `9002`, et une version antérieure de cette page le faisait. La formule n'a été calée que sur une voiture : elle n'est donc plus recommandée ici. Ce qu'on en sait est dans [04-findings.md](04-findings.md), sous « Charge affichée (expérimental) ».
- **`soc_bms`** reçoit la charge réelle (`9001`). Le rôle de cette clé n'est pas documenté, et l'application affiche `soc`, pas `soc_bms`. Elle peut être omise.
- **`kwh_charged`** reçoit un total qui ne fait que croître : l'énergie qui entre dans la batterie pendant ses charges. Sa hausse a été contrôlée, pas sa valeur absolue. ABRP ne documente pas s'il attend un total ou l'énergie de la session ; un commentaire dans un client tiers, [saic-java-client](https://github.com/SAIC-iSmart-API/saic-java-client), dit « typically a cumulative total, but also supports individual sessions » (en général un total cumulé, mais les sessions sont acceptées). L'énergie ajoutée que l'application affiche pour une charge ne semblait pas en venir dans la seule charge vue avec cette clé (voir « Comportement de l'application »), et aucun autre usage n'est connu. Elle peut être omise.
- **`is_charging`, `is_dcfc`** sont utiles. ABRP demande la première pour calibrer la consommation, même si l'application a montré une charge AC sans elle ; qu'elle distingue la charge DC sans la seconde n'est que déduit. Replis : `DA` `3185` pour la première (1 ou 2), `DA` `305A` égal à 2 pour la seconde. Ne pas utiliser `304B` ni `3048`, qui commencent avant la charge, ni `DD` `5015`, aveugle à la charge DC.
- **`is_parked`** est une approximation : la voiture n'a pas de position P, la liste lit donc le frein de parking. Il vaut 0 à un arrêt court, pied sur le frein, et il a lu une fois 0 frein serré, pendant une longue veille avant la mise du contact ; il lisait 1 dans les trois autres relevés où la voiture dormait. La position du sélecteur est une autre possibilité : `22020D`, équation `A==3` (N, la position de repos de cette voiture). Elle a lu N dans tous les relevés voiture coupée, endormie ou en charge, et D ou R en roulant et aux arrêts en prise. Mais elle prend tout passage par N pour une voiture garée : dans un relevé, elle a lu N pendant quelques secondes au milieu d'une manœuvre, frein de parking desserré. Elle n'a pas été essayée dans l'application, la liste garde donc le frein de parking. La clé peut aussi être omise.
- **`odometer`** est lu sur le superviseur. `DB` `925F` (brut / 100) donne la même valeur et sert de repli. Ne pas utiliser `DB` `91CF` : c'est le kilométrage gardé en mémoire par la batterie, réécrit par paliers et donc en retard sur l'odomètre d'un écart qui varie.
- **`vehicle_reported_speed` plutôt que `speed` :** c'est la clé que les listes Renault d'ABRP utilisent pour la vitesse lue sur la prise. `speed` est alimentée par le GPS du téléphone.

### État de chaque clé

Ce que nos relevés disent de chaque lecture, quoi que l'application en fasse.

| Clé | DID | État |
|---|---|---|
| `soe`, `batt_temp`, `batt_temp_min`, `batt_temp_max` | `DB` `91C8`, `9012` à `9014` | Confirmées : l'énergie suit ce que la batterie échange, les températures égalent la moyenne et les extrêmes des douze sondes |
| `soh` | `DB` `9003` | N'a jamais changé dans nos relevés : son échelle repose donc sur les sources ouvertes |
| `voltage` | `DB` `9006` | Confirmée : égale à la somme des tensions des 92 cellules. `9005` donne la même tension en deux octets |
| `current` | `DB` `9284` | Signe et échelle confirmés par les compteurs d'énergie, en roulant et dans les deux types de charge |
| `soc` | `DB` `9002` | Confirmée comme charge utilisateur, que le superviseur et le Mode 01 recopient. Le tableau de bord suit une autre échelle |
| `kwh_charged` | `DB` `9243` | Sa hausse est confirmée : elle compte l'énergie qui entre dans la batterie pendant une charge, et le compteur du superviseur `DA` `3061` monte avec elle. Sa valeur absolue n'a pas été contrôlée |
| `soc_bms` | `DB` `9001` | Confirmée comme charge réelle : le superviseur publie la même valeur (`DA` `3011`) |
| `odometer` | `DA` `F4A6` | Confirmé : même valeur que `DB` `925F`, et le tableau de bord en montre la partie entière |
| `vehicle_reported_speed` | `DA` `01F0` | Confirmée : égale à la vitesse du calculateur de frein, à 0,01 km/h près. `F40D` n'en est que la partie entière, donc un demi-km/h trop bas en moyenne, pour le même temps de requête |
| `ext_temp` | `DA` `F446` | Confirmée : égale au tableau de bord à un degré près |
| `is_charging` | `DA` `3050` | Confirmée : 1 pendant deux charges DC et deux charges AC, et pendant les premières minutes de deux autres charges AC, 0 quand le câble est branché en attente d'un départ programmé. Retour à 0 à la fin d'une charge AC, prise encore branchée, à la limite du conducteur comme batterie pleine. Seul le balayage statique, fait avec une charge AC à sa limite et le secteur alimentant encore la voiture, y a lu 1 |
| `is_dcfc` | `DA` `3088` | Confirmée sur deux charges rapides : 1 seulement pendant la charge rapide active. `305A` vaut 2 du branchement au débranchement |
| `is_parked` | `DA` `0296` | Confirmée comme état du frein de parking, ce qui n'est pas tout à fait « garé » |

## Comportement de l'application

Constaté avec la liste ci-dessus, sauf mention contraire. L'équation de `soc` calculait alors le pourcentage du tableau de bord ; la charge utilisateur (`9002`) sans correction n'a servi dans l'application qu'avec la première version de la liste :

- Les commandes AT sont acceptées dans la boucle et la bascule de `DB` vers `DA` fonctionne.
- À l'arrêt et hors charge, le bouton d'essai obtient une valeur pour chacune des seize clés, et les trois clés `Boolean` lisent ce qui est attendu (garée, pas en charge).
- Au début d'une charge AC, le bouton d'essai obtient de nouveau une valeur pour chaque clé : `is_charging` et `is_parked` lisent 1, `is_dcfc` lit 0, et `kwh_charged` avait augmenté depuis le début de la charge. L'application affichait son écran de recharge, mais cet écran avait commencé avant que l'adaptateur soit connecté à l'application, à partir d'une autre source de données : ce que `is_charging` déclenche n'est pas connu.
- L'application affiche `soc`, pas `soc_bms`. Le pourcentage calculé par la formule alors présente dans la liste, révisée depuis, était à moins d'un point du tableau de bord dans les deux comparaisons faites : à un niveau de charge moyen, où la charge utilisateur (`9002`) sans correction l'aurait été aussi, et près du vide, à l'arrivée d'un long trajet, où elle aurait été trop haute d'environ 3 points.
- `soe` ne change pas la capacité que l'application affiche.
- `power` s'affiche sans être attribuée : l'application calcule la tension multipliée par le courant.
- Dans l'historique de l'application, où presque toutes les charges sont antérieures à cette liste, l'énergie ajoutée par une charge est, pour la plupart d'entre elles, la hausse du niveau de charge que l'application a reçu, multipliée par la capacité qu'elle retient pour la voiture, pas une énergie comptée. Une charge a été vue avec `kwh_charged`, alors qu'elle était encore en cours : la valeur affichée était bien inférieure à l'énergie entrée dans la batterie, et correspond mieux à une hausse partielle du niveau de charge qu'au compteur. C'est un indice, pas une preuve.
- Avec la première version de la liste, qui n'avait pas `is_charging`, un graphique de « recharge » est apparu pendant une charge AC, et pas à l'arrêt avec une petite consommation.
- Avec cette même version, la régénération en roulant n'a pas été comptée comme une recharge.

Déduit, non vérifié :

- ABRP détecte la charge par le signe de la puissance, probablement croisé avec la vitesse.
- ABRP distingue la charge AC de la charge DC par la puissance, comparée aux limites du modèle de véhicule.
- `capacity` vient du modèle de véhicule, ou de l'application ABRP installée dans la voiture.

## Clés laissées sans attribution

| Clé | Avis |
|---|---|
| `power`, `speed`, `capacity` | Calculées ou fournies par ABRP |
| `soc_factor` | Présente dans l'éditeur, dans aucune liste officielle ; rôle inconnu |

## Sources comparées dans les relevés

Chaque grandeur a ensuite été comparée sur le superviseur, sur le calculateur qui la produit et en Mode 01, sur la précision, la fiabilité et la rapidité (mesures dans [04-findings.md](04-findings.md)). La configuration ci-dessus en suit le résultat. Le seul choix que cette comparaison a changé est la vitesse, lue maintenant sur `01F0` ; la première version de cette page utilisait `F40D`.

- **Courant, énergie, état de santé, températures de la batterie :** le BMS est la seule source fine. `F49A` sur le superviseur et le PID `9A` du Mode 01 donnent un courant renouvelé une fois par seconde et en retard d'à peu près autant : un repli, pas un équivalent.
- **Charge, tension du pack, odomètre :** plusieurs lectures donnent la même valeur. La plus proche de sa source est la plus fine, pour le même temps de requête.
- **Le Mode 01** n'est jamais le meilleur choix : valeurs tronquées, plus de retard, et 150 à 300 ms par requête quand il alterne avec le service `22`.
- **Coût :** environ 45 ms par lecture et autant à chaque changement de calculateur. La liste ci-dessus demande un changement par boucle dans chaque sens, et prend environ deux secondes dans ABRP, d'après les horodatages d'une seule boucle : il faut à ABRP environ deux fois plus de temps par commande qu'à Car Scanner. C'est moins que les 5 s qu'il recommande.

## Reste à vérifier

1. Dans l'application, une charge DC et la fin d'une charge : `is_charging`, `is_dcfc`, et si ABRP se sert de `kwh_charged` pour quoi que ce soit.
2. Dans l'application, la charge utilisateur (`9002`) sans correction à côté du tableau de bord, près du vide et près du plein, et l'effet de l'écart sur la prévision à l'arrivée.
3. Dans l'application, la vitesse lue sur `01F0` et `is_parked` en roulant, et le sélecteur `020D` à la place du frein de parking pour `is_parked`. Ces DIDs ont été suivis sur route, mais dans Car Scanner et Pelican.
4. La formule expérimentale du pourcentage affiché : à d'autres températures, avec d'autres niveaux logiciels et sur d'autres voitures.
5. Le rôle de `soc_bms` et `soc_factor` dans l'application.
6. Le modèle de véhicule : ce que son lien d'import montre à un autre compte ABRP, si un modèle importé suit les changements de l'original, et ce qu'il vaut face au modèle d'ABRP sur d'autres voitures.

## Sources

- Aide d'ABRP, « OBD PID editor » : https://abrp.featurebase.app/en/help/articles/2478825-obd-pid-editor
- Aide d'ABRP, « Link your vehicle via an OBD device » : https://abrp.featurebase.app/en/help/articles/8378485-link-your-vehicle-via-an-obd-device
- Aide d'ABRP, « I cannot seem to link my vehicle via OBD » : https://abrp.featurebase.app/en/help/articles/8256644-i-cannot-seem-to-link-my-vehicle-via-obd-what
- Article d'ABRP, « Vehicle Missing in ABRP? Now You Can Add it Yourself. », sur les modèles personnalisés : https://abetterrouteplanner.com/resources/article/2026-10-05_custom-vehicle-models
- Listes de PIDs d'ABRP, `renault/zoe2.json` comme modèle : https://github.com/iternio/ev-obd-pids
- API Telemetry d'ABRP : https://documenter.getpostman.com/view/7396339/SWTK5a8w
