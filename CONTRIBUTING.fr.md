# Contribuer

*English version: [CONTRIBUTING.md](CONTRIBUTING.md)*

Merci de votre aide. Dans ce dépôt, je documente ce que la prise OBD de la Renault 5 E-Tech électrique laisse lire. Les contributions utiles sont notamment :

- confirmer ou contredire un décodage sur votre propre voiture ;
- décoder un identifiant encore inconnu ;
- signaler ce qui diffère sur une autre finition, batterie, marché, année-modèle ou niveau de logiciel ;
- répondre à l'une des [questions ouvertes](docs/fr/08-open-questions.md) ;
- corriger une erreur ou une phrase peu claire dans les documents.

Vous débutez ? Le [guide du contributeur](docs/fr/11-contributor-guide.md) mène étape par étape d'une question à une lecture confirmée, avec Pelican et Car Scanner pour exemples, et dit par où commencer. Pour en parler d'abord, ouvrez une [Discussion](https://github.com/bchaintreuil/renault-5-e-tech-obd/discussions).

## Trois règles

1. **Lecture seule.** Les contributions doivent venir de requêtes de lecture uniquement (UDS `22`, `3E 00`, modes OBD-II `01` et `09`). Je n'accepte rien qui écrive dans un calculateur, efface des défauts, pilote un actionneur, ouvre une session ou contourne l'accès sécurisé, ni comme résultat ni comme outil.
2. **Aucune donnée qui identifie une voiture.** Ne publiez jamais un VIN, un numéro de série, une position, un numéro d'immatriculation, un kilométrage, un historique de charge ou une liste de défauts, que ce soit dans une pull request, une issue ou une pièce jointe. Les fichiers de scan bruts et les enregistrements des applications contiennent de telles données : ne les joignez pas. Décrivez la preuve en mots (« égale à la tension du pack du Mode 01 ») et utilisez des valeurs inventées dans les exemples. Les références de pièces et de logiciels, les codes fournisseurs et les noms réseau des calculateurs sont bienvenus. Ne balayez pas les calculateurs `745`, `799` et `7CA`, et ne lisez pas `7AA` `0106` : ils peuvent servir des données personnelles (voir [le bus 11 bits](docs/fr/03-11-bit-bus.md)).
3. **Dites comment vous le savez.** Un décodage sans preuve est une supposition, et je le consignerai comme tel.

## Signaler un résultat

Ouvrez une issue ou une pull request avec :

- le véhicule : année-modèle, finition, batterie (autonomie confort 52 kWh ou autonomie urbaine 40 kWh), marché ;
- le niveau de logiciel du calculateur concerné, si vous pouvez le lire (`F188`, `F195`), car un DID peut changer d'un niveau de logiciel à l'autre ;
- l'adresse du calculateur et le DID ;
- l'état du véhicule (contact coupé, prête à rouler, en roulant, charge AC, charge DC) ;
- la signification et le décodage proposés, avec l'unité ;
- la preuve : à quoi la valeur a été comparée (tableau de bord, un PID normalisé du Mode 01, un autre calculateur), sur combien de relevés, et quelles actions elle a suivies ;
- l'outil et l'adaptateur utilisés.

## Modifier l'inventaire

- [`data/pids-29bit.csv`](data/pids-29bit.csv) est la seule source des statuts des DIDs 29 bits (aucun inventaire n'est publié pour les calculateurs 11 bits). Modifiez le CSV, puis lancez `python3 tools/build_sheets.py` et committez avec lui les fiches régénérées. Ne modifiez jamais à la main les fichiers de `docs/en/pids/` et `docs/fr/pids/`.
- Les quatre fichiers nommés de `data/carscanner/` (`r5-essential-*.csp`, `r5-full-*.csp`) sont générés aussi : lancez `python3 tools/build_carscanner.py` après une modification du CSV ou des tables de `data/carscanner/tables/`, et committez les fichiers avec elle.
- Les images de `docs/en/figures/` et `docs/fr/figures/` sont générées elles aussi : lancez `python3 tools/build_figures.py` après une modification du CSV ou de `data/ecus.csv`, et committez-les avec elle. Les schémas Mermaid de `docs/*/10-architecture.md` sont écrits à la main : contrôlez-les après une modification de l'inventaire des calculateurs.
- Les statuts et l'indice de certitude sont définis dans la [méthode](docs/fr/01-method.md). N'utilisez `identified` que si la valeur a été vérifiée face à une lecture indépendante ou vient d'une source ouverte concordante avec la même longueur de réponse. Dans le doute, utilisez `probable` avec un indice bas. Quand le sens repose sur une source ou une norme seule, terminez les remarques par « source seule, non mesuré » ou « norme seule, non mesuré ».
- Une formule reflète la nature de la valeur : signé seulement pour les grandeurs signées.
- Gardez la colonne `example` fictive.
- Si un résultat contredit une entrée existante, dites-le et gardez-en la trace dans les notes : les suppositions fausses sont utiles aux autres.

## Langues

L'anglais fait référence. Chaque document de `docs/en/` a un miroir français dans `docs/fr/` avec la même structure, et le CSV a des colonnes `_en` et `_fr`. Si vous ne pouvez écrire que dans une langue, envoyez quand même et dites-le : je compléterai l'autre à la relecture.

## Scripts

Les scripts doivent rester en lecture seule, masquer par défaut le VIN et les numéros de série, et dépendre du moins de choses possible.

Avant de committer, lancez `python3 tools/check_privacy.py --staged` : il refuse ce qui ressemble à un VIN, un numéro de série, une plaque ou une position, et il peut aussi chercher vos propres valeurs (voir [docs/fr/06-tools.md](docs/fr/06-tools.md)). Il ne remplace pas la relecture de votre diff.

## Licence

En contribuant, vous acceptez que votre contribution soit publiée sous les licences de ce dépôt : CC BY-SA 4.0 pour la documentation et les données, MIT pour les scripts. Voir [LICENSE](LICENSE).

## Projets liés

Les décodages assez solides ont aussi leur place en amont : le signalset [OBDb](https://github.com/OBDb) de ce modèle et les [listes de PIDs d'ABRP](https://github.com/iternio/ev-obd-pids). Si vous construisez une application, un outil ou un service à partir de données OBDb, OBDb vous demande de prendre contact avant de publier.
