# Guide du contributeur : d'une question à une lecture confirmée

English version: [../en/11-contributor-guide.md](../en/11-contributor-guide.md)

Vous avez une voiture, un adaptateur OBD et un téléphone, et vous voulez aider. Cette page montre comment trouver une lecture sur votre propre voiture, comprendre ce qu'elle veut dire, le prouver, et partager le résultat.

**Vous débutez ?** Lisez les [règles de sécurité](#règles-de-sécurité), [branchez l'adaptateur et connectez-vous](#brancher-et-se-connecter), puis faites l'essai A de [Par où commencer](#par-où-commencer). Vous reviendrez au reste quand vous en aurez besoin. Si votre voiture est de la gamme mise à jour (« 26b » sur le site français de Renault), nous n'en avons aucune lecture : ce premier essai nous apprend déjà quelque chose.

Les exemples emploient deux applications, Pelican et Car Scanner. La méthode est la même avec toute application qui permet d'envoyer une requête de son choix et d'enregistrer les réponses. Les règles complètes sont dans [01-method.md](01-method.md), et la liste des essais dans [05-test-protocol.md](05-test-protocol.md).

## La méthode en six étapes

1. [Trouver le calculateur](#étape-1--trouver-le-calculateur) : quelle partie de la voiture connaît cette valeur ?
2. [Trouver les DIDs](#étape-2--trouver-les-dids) : à quels identifiants ce calculateur répond-il ?
3. [Enregistrer](#étape-3--enregistrer) : que renvoient-ils, seconde après seconde ?
4. [Isoler le rôle](#étape-4--isoler-le-rôle) : lequel réagit à ce que je fais, et seulement à cela ?
5. [Trouver l'échelle](#étape-5--trouver-léchelle) : comment le nombre brut devient-il une vitesse, une tension, un état ?
6. [Confirmer ou rejeter](#étape-6--confirmer-ou-rejeter) : est-ce encore vrai face à une autre source, ou une seconde fois ?

Une fausse piste écartée est aussi un résultat : elle évite à la personne suivante de la suivre à nouveau.

Quatre mots à connaître. Un **calculateur** (ECU) est l'un des ordinateurs de la voiture, que l'on joint par une adresse. Un **DID** est le numéro d'une lecture dans ce calculateur, comme `02D2` ; les applications l'appellent souvent PID. Le **service `22`** est la requête qui lit un DID. La valeur **brute** est le nombre tel que la voiture l'envoie, avant toute conversion.

## Avant de commencer

### Règles de sécurité

- **Lecture seule.** N'envoyez rien d'autre que le service `22` et les modes OBD-II normalisés `01` et `09`. Dans les applications, ne touchez ni au scan de calculateurs de Car Scanner (il essaie aussi d'ouvrir des sessions de diagnostic et lit les codes défaut), ni à l'effacement des défauts, ni au codage, ni aux adaptations, ni aux fonctions de service, ni aux capteurs « action », ni au réglage de session de diagnostic. Le terminal OBD de Pelican et celui de Car Scanner envoient tout ce que l'on tape : vous n'en avez pas besoin ici.
- **Des essais sans danger.** À l'arrêt : terrain plat, hors circulation, frein de parking serré, car N ne bloque pas les roues, et pied sur le frein pour bouger le sélecteur. Sur la route : dégagée et sèche, personne derrière, dans les limites de vitesse, aides à la conduite actives. Toutes les règles sont dans [05-test-protocol.md](05-test-protocol.md#1-règles-de-sécurité).
- **Pas de téléphone en main en conduisant.** Lancez l'enregistrement avant de partir, arrêtez-le une fois garé, ou confiez-le à un passager.
- **À vos risques.** La notice de la voiture conseille de ne brancher sur la prise de diagnostic que des accessoires agréés par Renault : elle met en garde contre de graves perturbations des systèmes électroniques, un risque d'accidents graves et une atteinte à la vie privée. Si une alerte apparaît au tableau de bord, garez-vous dès que vous le pouvez sans danger, puis débranchez l'adaptateur et notez le message.
- **Débranchez l'adaptateur en quittant la voiture.** Il consomme sur la batterie 12 V, et n'importe quel téléphone proche peut parfois s'y connecter.
- **Certains calculateurs contiennent des données personnelles.** Ne balayez jamais `745`, `799` et `7CA`, et ne lisez pas `0106` sur `7AA` (voir [03-11-bit-bus.md](03-11-bit-bus.md)).

### Ce qu'il vous faut

| | Ce qu'il faut vérifier |
|---|---|
| Adaptateur | Il doit être compatible ELM327. Un iPhone demande du Bluetooth LE, du Wi-Fi ou un adaptateur Bluetooth certifié par Apple. Regardez bien le nom exact : selon son fabricant, le vLinker MC, sans signe plus, ne marche qu'avec Android et Windows, et le vLinker MC+ marche avec Android et iPhone. Pour Pelican, voyez sa [liste d'adaptateurs essayés](https://pelican.clutch.engineering/handbook/obd/tested-scanners) |
| Car Scanner | iPhone et Android. Suffit pour toute la méthode, sauf le balayage d'un calculateur. Certaines fonctions demandent la version payante : vérifiez la vôtre |
| Pelican | iPhone et iPad seulement. Son PID Detector balaie un calculateur. En décembre 2026, il ne fait pas partie de l'offre gratuite |
| De quoi noter | À l'arrêt, un carnet. Sur la route, un enregistreur vocal : dites ce que vous faites, au moment où vous le faites |

Une seule application à la fois sur l'adaptateur : fermez d'abord l'autre. Les noms d'écrans et de boutons ci-dessous viennent des pages publiques des deux applications en décembre 2026, ou de notre propre usage. Votre version, ou votre langue, peut en montrer d'autres.

### Brancher et se connecter

1. Voiture garée, branchez l'adaptateur sur la prise OBD : côté conducteur, au-dessus du repose-pied, d'après un fabricant d'outils OBD.
2. Mettez le contact : appuyez sur le bouton de démarrage sans toucher aux pédales. Avec un pied sur le frein, la voiture devient prête à rouler (« READY »).
3. Sur Android, appairez l'adaptateur dans les réglages Bluetooth du téléphone. Le vLinker MC y apparaît sous son nom, avec le code `1234`. Sur un iPhone, n'y appairez pas un adaptateur Bluetooth LE : l'application le trouve seule.
4. Dans Car Scanner, ouvrez les réglages (la roue dentée), puis « Adapter ». Choisissez le type de connexion, Bluetooth sur Android ou Bluetooth LE sur un iPhone, puis « Select device » et votre adaptateur.
5. Si l'application demande un profil de connexion et que votre modèle n'est pas dans la liste, prenez Renault et « OBD-II ».
6. Touchez « Connect », et vérifiez qu'un capteur standard répond, par exemple la vitesse, à 0. Tant que rien ne répond, reprenez les points 2 à 4 : créer des capteurs n'y changerait rien.

Avec Pelican : Settings, « OBD scanning », à activer, puis « Connect over Bluetooth » et votre adaptateur.

## Étape 1 : trouver le calculateur

Demandez-vous quelle partie de la voiture produit la valeur, ou en a besoin.

| Vous cherchez | Essayez d'abord | Puis |
|---|---|---|
| Batterie : charge, tension, courant, cellules, santé, température | `DB` | `DA` |
| Recharge, réseau 12 V | `DD` | `DA` |
| État de la voiture : contact, sélecteur, pédales, portes, régulateur | `DA` | |
| Moteur et onduleur : couple, régime | `DA` | `DF`, presque inexploré |
| Roues, freins, frein de parking, accélération | `2D` | |
| Chauffage, climatisation, liquide de refroidissement | `DA` | `98`, presque inexploré |

- `DA` est le superviseur. Il recopie beaucoup de valeurs des autres calculateurs, souvent avec moins de décimales : dans le doute, commencez là.
- Le bus 29 bits compte huit adresses : les six de ce tableau, `DC` et `D4`. Leurs DIDs sont listés dans ce dépôt. Les calculateurs du bus 11 bits sont identifiés, mais aucune liste de leurs DIDs n'est publiée : voir [02-ecus.md](02-ecus.md).
- Un calculateur peut rester muet dans un état de la voiture et répondre dans un autre. Un silence contact coupé ne prouve rien : réessayez contact mis, prête à rouler, ou en charge.

**Exemple.** Vous voulez savoir comment la voiture indique que les feux de détresse sont allumés. C'est un état de la voiture : commencez par `DA`. Le calculateur de frein, `2D`, le sait peut-être aussi.

## Étape 2 : trouver les DIDs

### Regardez d'abord ici

Ouvrez [la fiche du calculateur](pids/) et cherchez un mot avec la recherche dans la page de votre navigateur, en français puis en anglais : beaucoup de noms venus de sources ouvertes ne sont pas traduits. Pour chercher dans tous les calculateurs à la fois, téléchargez [`data/pids-29bit.csv`](../../data/pids-29bit.csv) et ouvrez-le dans un tableur : il est trop gros pour que GitHub l'affiche en tableau. Quatre cas :

- **Identifié ou probable, mesuré (`measured`) :** quelqu'un l'a suivi en direct. Refaire l'essai sur votre voiture est utile, surtout si elle diffère de la nôtre.
- **Connu par une source, jamais mesuré :** les remarques finissent par « source seule, non mesuré ». Il y a un nom, le plus souvent une formule, et personne ne les a vérifiés sur cette voiture. C'est le meilleur point de départ : plus de 200 DIDs attendent, la plupart sur la batterie et les freins.
- **Hypothèse (`hypothesis`) :** une supposition de notre part. Les remarques disent sur quoi elle repose. Prouvez-la, ou écartez-la.
- **Inconnu (`unknown`) :** on n'en sait encore rien.

Sautez les DIDs dont les remarques disent de ne pas publier le contenu : ils contiennent des numéros de la voiture ou de sa batterie, ou son historique d'usage.

**Exemple.** Dans la fiche de `DA`, « détresse » donne `02D2`, identifié et mesuré : 1 allumés, 0 éteints. Dans celle de `2D`, le nom est resté en anglais, et « hazard » donne `4B14` : le même sens dans les définitions de la Zoe, mais jamais mesuré sur la Renault 5. Le second est une vraie question. Le premier vous sert de témoin : s'il reste vide alors qu'un capteur standard de l'application répond, vérifiez les champs « Header » et « Command ». S'ils sont justes, votre voiture ne répond pas comme la nôtre, et c'est un résultat à nous dire.

### Balayer un calculateur, avec Pelican

Un balayage demande à un calculateur tous les DIDs d'une plage et garde ceux qui répondent. Il sert à trouver des DIDs que nous n'avons pas vus, sur une voiture différente de la nôtre, ou à comparer deux états de la voiture. Vous n'en avez pas besoin pour commencer : sans iPhone ou sans Pelican, passez à [Sans Pelican](#sans-pelican).

1. Garez la voiture : le PID Detector refuse de fonctionner quand elle bouge. Lisez l'avertissement qu'il affiche d'abord : un balayage peut avoir des effets non voulus, et vous seul êtes responsable des dégâts éventuels.
2. **Strategy :** `Generic 29-bit`. Sur le bus 11 bits, il pourrait aussi balayer les calculateurs qui contiennent des données personnelles.
3. **ECUs :** une seule adresse, pour commencer.
4. **PIDs :** service `22` seulement, et une plage courte. Le tableau de la méthode M1 dans [05-test-protocol.md](05-test-protocol.md#m1-instantané-par-plage-pid-detector-de-pelican) donne les plages utiles. Ne touchez pas au réglage de session de diagnostic.
5. Lancez. Comptez environ 15 secondes pour 256 DIDs, et près d'une heure pour les 65 536 DIDs d'un calculateur entier.
6. Lisez la grille : en mode clair, noir veut dire que le DID a répondu, rouge que le calculateur l'a refusé. Une grille surtout rouge est normale. Touchez la grille, ou le nombre de PIDs au-dessus, pour lister les réponses.

Pour voir ce qu'une action change, balayez deux fois la même plage courte, avant et après. Sur un ordinateur, [`tools/analysis/pelican_dids.py`](../../tools/analysis/README.fr.md) transforme les exports en un tableau à comparer.

### Sans Pelican

- **Superviseur et chargeur :** importez [`r5-da-raw.csp`](../../data/carscanner/r5-da-raw.csp) (1 028 DIDs) ou [`r5-dd-raw.csp`](../../data/carscanner/r5-dd-raw.csp) (127 DIDs) dans Car Scanner, comme l'explique [09-car-scanner.md](09-car-scanner.md#importer-un-fichier). Ils donnent les quatre premiers octets de chaque réponse sous la forme d'un nombre brut, désigné par le seul numéro du DID. Un capteur qui reste vide est un DID auquel votre voiture ne répond pas dans cet état. Un DID que seule votre voiture possède n'apparaît pas : il faut un balayage.
- **Autres calculateurs :** prenez les DIDs dans la fiche, et créez les capteurs à la main (étape suivante).

Le kilométrage et les dernières charges font partie de ces nombres bruts, et rien ne les signale : ne publiez jamais une capture ni un relevé de ces listes.

## Étape 3 : enregistrer

Lisez aussi l'étape 4 avant d'aller à la voiture : elle dit quoi faire pendant que l'application enregistre.

### Créer un capteur dans Car Scanner

Si vous utilisez déjà l'application, faites d'abord une sauvegarde de ses réglages. Puis Settings, Sensors, Create new (+) :

| Champ | Ce qu'il faut écrire | Exemple pour `DA` `02D2` |
|---|---|---|
| Nom | Calculateur, DID et votre idée, avec un point d'interrogation | `DA 02D2 détresse ?` |
| Header | `DA`, puis l'adresse du calculateur, puis `F1`. Le premier `DA` est le même pour tous | `DADAF1` |
| Command | Toujours `22`, puis le DID : l'application envoie exactement ce que vous tapez | `2202D2` |
| Commandes avant et après la requête | Laissez-les vides | |
| Formule | La valeur brute, sans échelle (tableau ci-dessous) | `A` |
| Minimum, maximum | Bornes de la jauge | 0 et 255 |
| Unité | Aucune pour l'instant | |
| Priorité | `1/1` pour ce que vous essayez et pour ses références, plus lent pour le reste | `1/1` |

| Taille de la réponse | Formule de la valeur brute |
|---|---|
| 1 octet | `A` |
| 2 octets | `A*256+B` |
| 3 octets | `A*65536+B*256+C` |
| 4 octets | `A*16777216+B*65536+C*256+D` |

**Exemple.** Le second capteur est sur le calculateur de frein : nom `2D 4B14 détresse ?`, Header `DA2DF1`, Command `224B14`, formule `A`, le reste sans changement.

La taille est dans la colonne `length_bytes` du CSV et dans les fiches. Les autres fonctions (nombres signés, bits isolés, flottants) sont dans la [documentation de l'application](https://www.carscanner.info/custompids/). Enregistrez des valeurs brutes : le relevé garde le résultat de votre formule, pas la réponse de la voiture, et une mauvaise échelle cacherait ce que vous cherchez.

### Choisir ce qu'on lit

- **Gardez une liste courte.** L'application lit 12 à 22 valeurs par seconde dans nos relevés. Dix capteurs reviennent en une seconde environ, mille en une minute ou plus.
- **Ajoutez une ou deux références :** des valeurs déjà comprises qui montreront à quel moment chaque action a eu lieu, comme la vitesse (`2D` `4B04`) sur la route ou le sélecteur (`DA` `020D`) à l'arrêt.
- **Écartez ce qui ne sert pas :** ouvrez « Tous les capteurs » (« All sensors ») et filtrez la liste sur un mot commun à vos capteurs (`détresse` pour l'exemple). Dans nos relevés, l'application lisait tous les capteurs qui passaient le filtre, à l'écran ou non. Les capteurs du profil de la voiture sont lus aussi, et ralentissent tout.

### Enregistrer et exporter

1. Avant de vous connecter, ouvrez « Data recording » sur l'écran principal, et vérifiez que son interrupteur est actif.
2. Connectez-vous, affichez vos capteurs, filtrés, et restez sur cet écran : d'après la documentation de l'application, seul ce qui est affiché est enregistré.
3. Faites votre essai (étape suivante).
4. Touchez « Disconnect » avant de quitter l'application, sinon le relevé peut être perdu.
5. Pour voir les courbes dans l'application, ouvrez « Data recording », puis le relevé, et cochez vos capteurs.
6. Pour l'exporter en CSV sur un iPhone, faites glisser le relevé vers la gauche, puis « More », « Share ». Sur Android, appuyez dessus longuement, puis « Share ».

Le CSV contient une ligne par lecture : l'heure en secondes depuis minuit, le nom du capteur, la valeur, l'unité. Il s'ouvre dans n'importe quel tableur. Pour lire l'heure normalement, divisez-la par 3 600 : 52 200 devient 14,5, c'est-à-dire 14 h 30.

Avec Pelican, suivre dans le temps des DIDs choisis demande de les déclarer dans une copie (un fork) du dépôt OBDb de la voiture. C'est pour les personnes à l'aise avec GitHub : voir [06-tools.md](06-tools.md#signalsets-personnalisés--chargés-depuis-un-fork).

## Étape 4 : isoler le rôle

### Écrivez d'abord l'hypothèse

Une phrase, avant l'essai : « Si ce DID est celui des feux de détresse, il passe de 0 à 1 quand je les allume, revient à 0 quand je les éteins, et rien d'autre ne le fait bouger. » Écrite après coup, elle semble toujours juste.

### Choisissez l'essai qui convient à l'idée

- **Un état** (feu, porte, ceinture, sélecteur) : changez-le, attendez, remettez-le, au moins trois fois. Il ne devrait prendre que quelques valeurs fixes, souvent deux, et changer à chaque action et seulement là. Piège : un autre geste fait au même moment. Pour le sélecteur, gardez le pied sur le frein pendant tout l'essai.
- **Une vitesse, un couple, une puissance :** des vitesses stables, puis une accélération et un lever de pied. La valeur devrait suivre la référence, et changer de signe si c'est un couple, une puissance ou un courant. Piège : sur la route, beaucoup de valeurs ressemblent à la vitesse.
- **Une température :** lisez-la après une nuit dehors, puis après un trajet ou une charge. Elle devrait partir près de la température extérieure et bouger lentement. Piège : un compteur lent.
- **Un compteur ou une énergie :** lisez-le avant et après un trajet ou une charge. Il ne devrait faire que monter, et seulement dans la situation qu'il compte. Piège : une horloge, qui monte tout le temps.
- **Un réglage ou une limite :** changez le réglage, et rien d'autre. La valeur devrait changer avec le réglage, pas avec la conduite. Piège : une valeur qui a besoin d'une minute, ou d'un redémarrage, pour suivre.

La liste complète, à l'arrêt, sur la route et en charge, est dans [05-test-protocol.md](05-test-protocol.md#7-phase-a--essais-à-larrêt).

### Les règles d'un bon essai

- **Une seule action à la fois.** Avec deux actions ensemble, on ne sait pas laquelle a compté.
- **Tenez-la assez longtemps** pour que le capteur le plus lent soit lu deux fois. Avec une liste courte, 20 à 30 secondes suffisent largement.
- **Revenez au départ, et recommencez.** Un seul changement peut être dû au hasard. Trois de suite, aux bons moments, rarement.
- **Notez l'heure de chaque action**, ou dites-la à voix haute. L'horloge de Car Scanner peut avancer, jusqu'à une minute environ : retrouvez dans le relevé une action dont vous êtes sûr, et décalez les autres d'autant.
- **Cherchez à vous donner tort.** Faites ce qui ne devrait pas le faire bouger : les clignotants, une porte, la pédale de frein.

### Lire le relevé

Regardez un capteur à la fois, sur sa courbe ou dans le CSV, et demandez-vous : a-t-il changé à chaque action ? A-t-il changé à un autre moment ? Un DID qui ne bouge jamais n'est pas inutile : notez dans quels états vous l'avez essayé.

**Exemple.** Contact mis, voiture garée, deux capteurs : `DA` `02D2` et `2D` `4B14`. Allumez les feux de détresse 20 secondes, puis éteignez-les 20 secondes, cinq fois. Ensuite le clignotant gauche, puis le droit. `02D2` devrait suivre les feux de détresse à chaque fois. Ce qu'il fait avec les clignotants n'est pas noté ici : relevez-le. Regardez maintenant `4B14` : quoi qu'il fasse, on ne le sait pas encore ici.

## Étape 5 : trouver l'échelle

Un état n'a pas d'échelle : listez ses valeurs et ce que chacune veut dire. Une grandeur demande une référence, lue au même moment : le tableau de bord, la vitesse GPS, l'écran de la borne de recharge, un thermomètre, un PID normalisé du Mode 01, ou un DID déjà identifié.

Prenez au moins trois lectures à des valeurs bien différentes, et écrivez la valeur brute à côté de la référence. Les valeurs ci-dessous sont inventées :

| Brut | Référence | Brut / référence |
|---|---|---|
| 1 500 | 15 km/h | 100 |
| 5 000 | 50 km/h | 100 |
| 9 000 | 90 km/h | 100 |

Le rapport est constant : la vitesse vaut brut / 100. S'il ne l'est pas, regardez les écarts : avec des valeurs brutes de 60, 75 et 90 à 20, 35 et 50 °C, l'échelle est 1 et le décalage est 40, donc la température vaut brut - 40.

Formules fréquentes sur cette voiture : brut / 10, brut / 100, brut / 2,55 (un pourcentage sur un octet), brut - 40 (une température).

Une grandeur qui peut être négative prend l'une de deux formes sur deux octets. Soit le zéro est au milieu, et la valeur est brut - 32 768. Soit la valeur brute saute de 0 à un peu moins de 65 536 quand la grandeur passe sous zéro : au-dessus de 32 767, retirez 65 536, ou employez la formule `ShortSigned(A,B)`.

Un seul point ne prouve rien : avec un seul couple de valeurs, on trouve toujours une échelle. Une valeur qui a seulement l'air plausible, 12 pour une batterie de 12 V par exemple, est le piège qui nous a pris le plus souvent.

## Étape 6 : confirmer ou rejeter

Avant de dire qu'un DID est confirmé :

- [ ] Il est d'accord avec une **source indépendante** (tableau de bord, GPS, borne de recharge, PID normalisé), pas avec une autre copie de la même valeur ; ou il a suivi **plusieurs actions annoncées dans deux relevés distincts**, pas deux fois dans le même.
- [ ] Vous avez essayé **les autres explications** possibles, et elles conviennent moins bien.
- [ ] Vous savez **ce que vous n'avez pas essayé** : voiture endormie, en charge, à froid, à vitesse élevée.

| Ce que vous avez | Ce que vous pouvez affirmer |
|---|---|
| Il est d'accord avec une mesure indépendante, ou plusieurs actions annoncées sont retrouvées dans au moins deux relevés | confirmé |
| Il se comporte comme prévu dans un ou deux relevés, sans rien d'indépendant pour le contrôler | probable |
| Une seule observation, ou une échelle que vous ne comprenez pas | hypothèse |
| Il a bougé quand il n'aurait pas dû, ou n'a pas bougé quand il aurait dû | rejeté : dites-le, avec la raison |

Les statuts et les indices de certitude correspondants sont dans [01-method.md](01-method.md#statuts-et-indice-de-certitude). Dans le doute, affirmez moins.

## Partager le résultat

### Ce que vous pouvez publier

| Oui | Jamais |
|---|---|
| L'adresse du calculateur, le DID, la taille de sa réponse | VIN, numéro de série, immatriculation, position |
| La liste des DIDs auxquels votre voiture répond | Kilométrage, compteurs, historique de charge, codes défaut |
| Le sens, les états (`1` = allumé), la formule, l'unité | Les valeurs lues sur votre voiture, et les réponses brutes |
| Références de pièces et de logiciels (`F187`, `F188`, `F191`, `F194`, `F195`, `F1A0`) | Enregistrements, fichiers de balayage, sauvegardes et journaux des applications |
| La preuve, en mots | Captures d'écran des applications |

Gardez pour vous tout fichier de balayage et tout enregistrement, quoi que vous ayez lu. Les fichiers de Pelican contiennent le VIN. Un balayage de `F180` à `F1A0` renvoie le numéro de série et le VIN, et les plages de la méthode M1 sur `DB`, `DD` et `2D` renvoient des numéros de la batterie ou d'autres pièces, et l'historique d'usage. Les enregistrements peuvent contenir votre position, votre kilométrage et vos dernières charges. Nous n'avons pas besoin de ces fichiers, seulement de ce que vous en avez conclu.

### Où

- **Une question, une idée, un doute :** les [Discussions](https://github.com/bchaintreuil/renault-5-e-tech-obd/discussions).
- **Un résultat, même négatif :** une [issue](https://github.com/bchaintreuil/renault-5-e-tech-obd/issues) avec le texte ci-dessous.
- **Vous êtes à l'aise avec GitHub :** une pull request sur le CSV, voir [CONTRIBUTING.fr.md](../../CONTRIBUTING.fr.md).

### Texte à copier

```
Voiture : gamme ou année-modèle (« 26b » par exemple), finition, batterie, pays
Calculateur et DID : 2D 4B14, 1 octet
Logiciel du calculateur, si connu : F188, F195
Adaptateur, téléphone et application :
État de la voiture : contact mis, à l'arrêt
Sens proposé : feux de détresse
Décodage : 0 éteints, 1 allumés
Essai : ce que j'ai fait, combien de fois, combien de temps
Preuve, en mots, sans aucune valeur lue sur la voiture : ce qu'il a suivi, dans combien de relevés, comparé à quoi
Ce qui ne l'a pas fait bouger :
Ce que je n'ai pas essayé :
```

En français ou en anglais, comme vous préférez.

## Par où commencer

Du plus simple au plus long. Pas besoin de décoder quoi que ce soit pour être utile :

| | Il vous faut | Ce qu'il faut faire | Ce qu'il faut nous dire |
|---|---|---|---|
| A | Car Scanner, voiture garée, 15 minutes une fois connecté | L'exemple de ce guide : `DA` `02D2`, puis `2D` `4B14`. Pour un premier essai, regarder les valeurs à l'écran suffit | Si chacun suit les feux de détresse, ou reste vide |
| B | Car Scanner, voiture garée | Importer le fichier essentiel de [09-car-scanner.md](09-car-scanner.md). Sur Android, un contributeur rapporte que le fichier français s'importe, et rien encore sur ses lectures | Quels capteurs restent vides ou montrent une valeur absurde, par leur nom, sans les valeurs |
| C | Car Scanner | Dans le fichier complet, choisir un capteur marqué `(source)` ou `?`, mettre sa priorité à `1/1`, filtrer la liste sur son DID, et l'essayer. Sinon, il n'est lu qu'une fois toutes les dix minutes environ | Si le nom tient |
| D | Pelican, voiture garée | Balayer un calculateur sur une plage du protocole, et comparer avec le CSV | Les DIDs absents ou nouveaux sur votre voiture, et les réponses d'une autre taille. Une longue réponse peut sembler absente parce que l'adaptateur l'a coupée |
| E | Du temps | Une des [questions ouvertes](08-open-questions.md) | La réponse, ou ce que vous avez écarté |

**Si votre voiture n'est pas comme la nôtre,** c'est celle qui nous manque le plus. Tout ce qui est ici vient d'une seule voiture : une Renault 5 de la gamme 2026 d'avant la mise à jour de fin août 2026, avec la batterie 52 kWh. Nous n'avons aucune lecture des années-modèles d'avant 2026, de la gamme mise à jour, que le site français de Renault appelle « 26b », des batteries 40 kWh et LFP, de l'Alpine A290 ni de la Renault 4. Commencez par A, pour vérifier que les adresses et les numéros sont les mêmes, puis B. « Tout répond comme sur la vôtre » est déjà un résultat nouveau.
