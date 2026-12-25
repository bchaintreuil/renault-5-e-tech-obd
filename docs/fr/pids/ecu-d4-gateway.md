# ECU 0xD4 : Passerelle sécurisée (Bosch S-GW)

Requête `18DAD4F1`, réponse `18DAF1D4`, service UDS `22`. Nom réseau (`F011`) : `RBOSCSGW02`.

118 DIDs répondent : 15 identifiés, 13 probables, 90 inconnus. Preuve des deux premiers : 1 mesurés, 21 connus par une source ou une norme seule, 6 hypothèses.

Généré depuis [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) par `tools/build_sheets.py`. Ne pas modifier à la main. Aucune valeur relevée sur la voiture n'est publiée : la colonne *Exemple* contient des valeurs brutes inventées, qui illustrent seulement la formule.

Version anglaise : [ecu-d4-gateway.md](../../en/pids/ecu-d4-gateway.md)

## Identifiés (15)

| DID | Octets | Indice | Preuve | Signification | Décodage | Exemple | Remarques |
|---|---|---|---|---|---|---|---|
| DF01 | 32 | 5/5 | source | Bitmap des DIDs lisibles du bloc 0x01xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DF06 | 32 | 5/5 | source | Bitmap des DIDs lisibles du bloc 0x06xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DF07 | 32 | 5/5 | source | Bitmap des DIDs lisibles du bloc 0x07xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DF08 | 32 | 5/5 | source | Bitmap des DIDs lisibles du bloc 0x08xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DF09 | 32 | 5/5 | source | Bitmap des DIDs lisibles du bloc 0x09xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| F182 | 9 | 5/5 | source | applicationDataIdentification |  |  | DID normalisé ISO 14229 |
| F187 | 10 | 5/5 | source | vehicleManufacturerSparePartNumber (référence pièce) | 284Z10857R |  | DID normalisé ISO 14229 |
| F188 | 10 | 5/5 | source | vehicleManufacturerECUSoftwareNumber | 284Z10857R |  | DID normalisé ISO 14229 |
| F18A | 4 | 5/5 | source | systemSupplierIdentifier (fournisseur) | B408 |  | DID normalisé ISO 14229 |
| F18C | 20 | 5/5 | source | ECUSerialNumber |  |  | DID normalisé ISO 14229 ; tronquée au balayage : début et fin lus, milieu manquant ; numéro de série : ne pas le publier |
| F18E | 10 | 5/5 | source | vehicleManufacturerKitAssemblyPartNumber |  |  | DID normalisé ISO 14229 |
| F190 | 17 | 5/5 | source | VIN |  |  | DID normalisé ISO 14229 ; identifie la voiture : ne jamais publier son contenu |
| F191 | 10 | 5/5 | source | vehicleManufacturerECUHardwareNumber | 285J94784R |  | DID normalisé ISO 14229 |
| F194 | 32 | 5/5 | source | systemSupplierECUSoftwareNumber |  |  | DID normalisé ISO 14229 ; tronquée au balayage : début et fin lus, milieu manquant ; la part lue ne contient que des espaces |
| F195 | 32 | 5/5 | source | systemSupplierECUSoftwareVersionNumber |  |  | DID normalisé ISO 14229 ; tronquée au balayage : début et fin lus, milieu manquant ; texte complété par des espaces |

## Probables (13)

| DID | Octets | Indice | Preuve | Signification | Décodage | Exemple | Remarques |
|---|---|---|---|---|---|---|---|
| C001 | 3 | 4/5 | mesuré | Kilométrage véhicule (km) | raw [km] | 0x003039 -> 12345 km | égal à l'odomètre du superviseur (DADA 22F0D0) dans le balayage complet et dans un second sondage, plusieurs jours et trajets plus tard ; deux sondages seulement |
| F010 | 16 | 4/5 | source | Fingerprint (empreinte de programmation) |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) ; peut contenir une partie d'un numéro de série : ne pas publier son contenu |
| F011 | 10 | 4/5 | source | IndexSrvData (nom de la base diag du calculateur) | RBOSCSGW02 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F012 | 10 | 4/5 | source | Numéro de logiciel constructeur (Ref C) | 284Z38733R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A0 | 1 | 4/5 | source | diagnosticVersion (version de diagnostic) | 0C |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A1 | 10 | 4/5 | source | Référence pièce (variante Nissan) | 284Z10857R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A2 | 10 | 4/5 | source | Référence du fichier de configuration |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| 0112 | 48 | 2/5 | hypothèse | Table de 16 kilométrages aux redémarrages de la passerelle ? (km) | 16 x 3 octets, raw [km] ? |  | CanZE Zoe Ph2 (S-GW), longueur identique ; début de trame égal à l'odomètre ; tronquée au balayage : début et fin lus, milieu manquant ; kilométrages de la voiture : ne pas publier son contenu |
| DF02 | 32 | 2/5 | hypothèse | Bitmap des DIDs du bloc 0x02xx |  |  | même structure que les bitmaps DFxx vérifiées ; annonce un DID de plus que le balayage n'en a trouvé, 0x02FF |
| EE02 | 32 | 2/5 | hypothèse | Bitmap de DIDs du bloc 0x02xx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| DF03 | 32 | 1/5 | hypothèse | Bitmap des DIDs du bloc 0x03xx |  |  | même structure que les bitmaps DFxx vérifiées ; mais aucun des DIDs qu'elle annonce ne répond : ce n'est pas une liste de DIDs lisibles |
| DF04 | 32 | 1/5 | hypothèse | Bitmap des DIDs du bloc 0x04xx |  |  | même structure que les bitmaps DFxx vérifiées ; mais tous ses bits sont à 1 et rien ne répond dans le bloc : ce n'est pas une liste de DIDs lisibles |
| DF05 | 32 | 1/5 | hypothèse | Bitmap des DIDs du bloc 0x05xx |  |  | même structure que les bitmaps DFxx vérifiées ; mais tous ses bits sont à 1 et rien ne répond dans le bloc : ce n'est pas une liste de DIDs lisibles |

## Inconnus (90)

| DID | Octets | Remarques |
|---|---|---|
| 0100 | 1 | tout à 0xFF ; jamais suivi en direct |
| 0111 | 162 | tronquée au balayage : début et fin lus, milieu manquant ; un en-tête, puis des zéros : non décodé |
| 0200 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 0210 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 0211 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 0220 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 0221 | 300 | tronquée au balayage : début et fin lus, milieu manquant ; cinquante enregistrements de 6 octets, tous vides dans la part lue |
| 0222 | 300 | tronquée au balayage : début et fin lus, milieu manquant ; cinquante enregistrements de 6 octets, tous vides dans la part lue |
| 0223 | 300 | tronquée au balayage : début et fin lus, milieu manquant ; cinquante enregistrements de 6 octets, tous vides dans la part lue |
| 0224 | 300 | tronquée au balayage : début et fin lus, milieu manquant ; cinquante enregistrements de 6 octets, tous vides dans la part lue |
| 0225 | 300 | tronquée au balayage : début et fin lus, milieu manquant ; cinquante enregistrements de 6 octets, tous vides dans la part lue |
| 06FE | 4 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 06FF | 1 | jamais suivi en direct |
| 0701 | 2 | jamais suivi en direct |
| 0706 | 40 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| 0801 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 0802 | 200 | tronquée au balayage : début et fin lus, milieu manquant ; cinquante mots de 4 octets, tous pareils dans la part lue |
| 0803 | 200 | tronquée au balayage : début et fin lus, milieu manquant ; cinquante mots de 4 octets, tous pareils dans la part lue |
| 0804 | 200 | tronquée au balayage : début et fin lus, milieu manquant ; cinquante mots de 4 octets, tous pareils dans la part lue |
| 0805 | 450 | tronquée au balayage : début et fin lus, milieu manquant ; cinquante enregistrements de 9 octets, presque vides dans la part lue |
| 0901 | 280 | tronquée au balayage : début et fin lus, milieu manquant ; une trame réseau enregistrée, puis des zéros : ne pas publier son contenu |
| 0902 | 280 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| 0903 | 52 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| 1111 | 199 | tronquée au balayage : début et fin lus, milieu manquant ; un en-tête, puis des zéros : non décodé |
| 1200 | 1020 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| 1210 | 765 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| 1215 | 256 | tronquée au balayage : début et fin lus, milieu manquant ; bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu |
| 1220 | 256 | tronquée au balayage : début et fin lus, milieu manquant ; bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu |
| 1230 | 256 | tronquée au balayage : début et fin lus, milieu manquant ; bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu |
| 1235 | 256 | tronquée au balayage : début et fin lus, milieu manquant ; bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu |
| 1240 | 256 | tronquée au balayage : début et fin lus, milieu manquant ; bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu |
| 1300 | 11 | table ou structure ; jamais suivi en direct |
| 1310 | 32 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| DA00 | 315 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| DA10 | 68 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| DA11 | 68 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| DA12 | 68 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| DA13 | 68 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| DA14 | 68 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue répète un seul octet, enregistrement probablement vide |
| DF11 | 32 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue ressemble à une liste de DIDs, un bit chacun |
| DF12 | 32 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue ressemble à une liste de DIDs, un bit chacun |
| DF13 | 32 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue ressemble à une liste de DIDs, un bit chacun |
| DFC0 | 32 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue ressemble à une liste de DIDs, un bit chacun |
| DFDA | 32 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue ressemble à une liste de DIDs, un bit chacun |
| DFDF | 32 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue ressemble à une liste de DIDs, un bit chacun |
| DFEC | 32 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue ressemble à une liste de DIDs, un bit chacun |
| DFEE | 32 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue ressemble à une liste de DIDs, un bit chacun |
| DFF0 | 32 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue ressemble à une liste de DIDs, un bit chacun |
| DFF1 | 32 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue ressemble à une liste de DIDs, un bit chacun |
| DFFD | 32 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue ressemble à une liste de DIDs, un bit chacun |
| EC01 | 32 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue ressemble à une liste de DIDs, un bit chacun |
| EC02 | 32 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue ressemble à une liste de DIDs, un bit chacun |
| EC07 | 32 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue ressemble à une liste de DIDs, un bit chacun |
| ECDF | 32 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue ressemble à une liste de DIDs, un bit chacun |
| ECF0 | 32 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue ressemble à une liste de DIDs, un bit chacun |
| ECF1 | 32 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue ressemble à une liste de DIDs, un bit chacun |
| EEDF | 32 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue ressemble à une liste de DIDs, un bit chacun |
| F055 | 24 | table ou structure ; jamais suivi en direct |
| F056 | 31 | table ou structure ; jamais suivi en direct |
| F057 | 7 | jamais suivi en direct |
| F058 | 8 | jamais suivi en direct |
| F05A | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| F05B | 19 | table ou structure ; jamais suivi en direct |
| F05C | 354 | tronquée au balayage : début et fin lus, milieu manquant ; une table qui ressemble à des compteurs de trafic par port réseau |
| F05D | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| F05E | 57 | tronquée au balayage : début et fin lus, milieu manquant ; adresses réseau internes de la passerelle |
| F05F | 10 | table ou structure ; jamais suivi en direct |
| F060 | 331 | tronquée au balayage : début et fin lus, milieu manquant ; une table d'adresses réseau internes |
| F0A2 | 1 | jamais suivi en direct |
| F0A6 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| F0D2 | 1 | lit 0xFF ; le nom « BaterryVoltage », pris à un autre calculateur, est retiré ; jamais suivi en direct |
| F1F0 | 70 | tronquée au balayage : début et fin lus, milieu manquant ; contient les mêmes kilométrages que 220112 : ne pas publier son contenu |
| F1F1 | 2 | jamais suivi en direct |
| F1F3 | 32 | tronquée au balayage : début et fin lus, milieu manquant ; un nombre en chiffres, de nature inconnue : ne pas le publier |
| F1F4 | 1 | jamais suivi en direct |
| F1F5 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| F1F6 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| F1F7 | 1 | jamais suivi en direct |
| F1F9 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| F1FB | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD01 | 256 | tronquée au balayage : début et fin lus, milieu manquant ; bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu |
| FD02 | 256 | tronquée au balayage : début et fin lus, milieu manquant ; bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu |
| FD10 | 256 | tronquée au balayage : début et fin lus, milieu manquant ; bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu |
| FD11 | 256 | tronquée au balayage : début et fin lus, milieu manquant ; bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu |
| FD12 | 256 | tronquée au balayage : début et fin lus, milieu manquant ; bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu |
| FD13 | 256 | tronquée au balayage : début et fin lus, milieu manquant ; bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu |
| FD14 | 256 | tronquée au balayage : début et fin lus, milieu manquant ; bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu |
| FD15 | 256 | tronquée au balayage : début et fin lus, milieu manquant ; bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu |
| FD16 | 256 | tronquée au balayage : début et fin lus, milieu manquant ; bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu |
| FD20 | 256 | tronquée au balayage : début et fin lus, milieu manquant ; bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu |
