# ECU 0x98 : HVAC2, second calculateur thermique

Requête `18DA98F1`, réponse `18DAF198`, service UDS `22`. Nom réseau (`F011`) : `RDENSHVAC2`.

82 DIDs répondent : 15 identifiés, 23 probables, 44 inconnus. Preuve des deux premiers : 1 mesurés, 24 connus par une source ou une norme seule, 13 hypothèses.

Généré depuis [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) par `tools/build_sheets.py`. Ne pas modifier à la main. Aucune valeur relevée sur la voiture n'est publiée : la colonne *Exemple* contient des valeurs brutes inventées, qui illustrent seulement la formule.

Version anglaise : [ecu-98-hvac2.md](../../en/pids/ecu-98-hvac2.md)

## Identifiés (15)

| DID | Octets | Indice | Preuve | Signification | Décodage | Exemple | Remarques |
|---|---|---|---|---|---|---|---|
| DF06 | 32 | 5/5 | source | Bitmap des DIDs lisibles du bloc 0x06xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DF30 | 32 | 5/5 | source | Bitmap des DIDs lisibles du bloc 0x30xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DFDF | 32 | 5/5 | source | Bitmap des DIDs lisibles du bloc 0xDFxx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DFEE | 32 | 5/5 | source | Bitmap des DIDs lisibles du bloc 0xEExx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DFF0 | 32 | 5/5 | source | Bitmap des DIDs lisibles du bloc 0xF0xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DFF1 | 32 | 5/5 | source | Bitmap des DIDs lisibles du bloc 0xF1xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DFFD | 32 | 5/5 | source | Bitmap des DIDs lisibles du bloc 0xFDxx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| F187 | 10 | 5/5 | source | vehicleManufacturerSparePartNumber (référence pièce) | 285259091R |  | DID normalisé ISO 14229 |
| F188 | 10 | 5/5 | source | vehicleManufacturerECUSoftwareNumber |  |  | DID normalisé ISO 14229 |
| F18A | 10 | 5/5 | source | systemSupplierIdentifier (fournisseur) | A427 |  | DID normalisé ISO 14229 |
| F18C | 20 | 5/5 | source | ECUSerialNumber |  |  | DID normalisé ISO 14229 ; numéro de série : ne pas le publier |
| F190 | 17 | 5/5 | source | VIN |  |  | DID normalisé ISO 14229 ; identifie la voiture : ne jamais publier son contenu |
| F191 | 10 | 5/5 | source | vehicleManufacturerECUHardwareNumber | 285J94992R |  | DID normalisé ISO 14229 |
| F194 | 32 | 5/5 | source | systemSupplierECUSoftwareNumber | 275315893R |  | DID normalisé ISO 14229 |
| F195 | 32 | 5/5 | source | systemSupplierECUSoftwareVersionNumber | 81 |  | DID normalisé ISO 14229 |

## Probables (23)

| DID | Octets | Indice | Preuve | Signification | Décodage | Exemple | Remarques |
|---|---|---|---|---|---|---|---|
| F011 | 10 | 4/5 | source | IndexSrvData (nom de la base diag du calculateur) | RDENSHVAC2 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F012 | 10 | 4/5 | source | Numéro de logiciel constructeur (Ref C) | 285259091R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F0D1 | 1 | 4/5 | source | Nombre de cycles (compteur lié aux défauts) |  |  | DID commun aux calculateurs Renault (nom CanZE Zoe Ph2) ; un compteur, pas une donnée d'identification ; source seule, non mesuré |
| F1A0 | 1 | 4/5 | source | diagnosticVersion (version de diagnostic) | 04 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A1 | 10 | 4/5 | source | Référence pièce (variante Nissan) |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A2 | 10 | 4/5 | source | Référence du fichier de configuration |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| FE08 | 129 | 4/5 | source | Enregistrement de 129 octets contenant le VIN |  |  | VIN lisible dans la trame : ne jamais publier son contenu |
| FE09 | 129 | 4/5 | source | Enregistrement de 129 octets contenant le kilométrage (octets 7 à 10, /100) |  |  | même valeur que le BMS (DADB 22925F) et le calculateur de frein (DA2D 224B06) dans le balayage complet ; contient aussi trois températures en double : octets 65 à 67 = T + 40, puis mots 68 à 73 = T x 100, ce qui appuie le codage raw-40 du bloc 30xx ; jamais suivi en direct |
| 301B | 1 | 3/5 | mesuré | Température du liquide de la batterie (°C) | raw-40 [°C] | 0x3C -> 20 °C | égale la température du liquide lue par le BMS (DADB 2291CD) à moins d'un degré dans un relevé, et s'accorde avec elle dans le balayage complet ; d'autres températures de la batterie étaient proches à ces moments ; plage de températures étroite |
| 3006 | 1 | 2/5 | hypothèse | Température (°C) | raw-40 [°C] |  | baisse pendant que DADA 22E176 monte, vu une fois : peut-être le même circuit chaud ; décalage de 40 non vérifié |
| DFEC | 32 | 2/5 | hypothèse | Bitmap des DIDs du bloc 0xECxx |  |  | même structure que les bitmaps DFxx vérifiées ; annonce moins de DIDs que le balayage n'en a trouvé |
| DFED | 32 | 2/5 | hypothèse | Bitmap des DIDs du bloc 0xEDxx |  |  | même structure que les bitmaps DFxx vérifiées ; annonce moins de DIDs que le balayage n'en a trouvé |
| ECDF | 32 | 2/5 | hypothèse | Bitmap de DIDs du bloc 0xDFxx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| ECF0 | 32 | 2/5 | hypothèse | Bitmap de DIDs du bloc 0xF0xx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| ECF1 | 32 | 2/5 | hypothèse | Bitmap de DIDs du bloc 0xF1xx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| ED06 | 32 | 2/5 | source | Bitmap de DIDs du bloc 0x06xx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx ; annonce exactement les DIDs du bloc 06xx qui ont répondu ; attribut non établi |
| ED30 | 32 | 2/5 | hypothèse | Bitmap de DIDs du bloc 0x30xx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| EDDF | 32 | 2/5 | hypothèse | Bitmap de DIDs du bloc 0xDFxx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| EEDF | 32 | 2/5 | hypothèse | Bitmap de DIDs du bloc 0xDFxx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| 3008 | 1 | 1/5 | hypothèse | Température (°C) | raw-40 [°C] | 0x3C -> 20 °C | 3008, 3009, 300A et 301B sont groupés dans la plage des températures lues ailleurs |
| 3009 | 1 | 1/5 | hypothèse | Température (°C) | raw-40 [°C] | 0x3C -> 20 °C | 3008, 3009, 300A et 301B sont groupés dans la plage des températures lues ailleurs |
| 300A | 1 | 1/5 | hypothèse | Température (°C) | raw-40 [°C] | 0x3C -> 20 °C | 3008, 3009, 300A et 301B sont groupés dans la plage des températures lues ailleurs |
| 3026 | 1 | 1/5 | hypothèse | Température (°C) | raw-40 [°C] |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve ; même valeur à deux dates alors que ses voisins varient : peut-être une consigne (hypothèse) |

## Inconnus (44)

| DID | Octets | Remarques |
|---|---|---|
| 0604 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 3000 | 1 | jamais suivi en direct |
| 3001 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 3002 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 3003 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 3004 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 3005 | 1 | jamais suivi en direct |
| 3007 | 1 | jamais suivi en direct |
| 300B | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 300C | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 300D | 1 | jamais suivi en direct |
| 300E | 1 | jamais suivi en direct |
| 300F | 1 | jamais suivi en direct |
| 3010 | 1 | jamais suivi en direct |
| 3011 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 3012 | 1 | jamais suivi en direct |
| 3013 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 3014 | 1 | jamais suivi en direct |
| 3015 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 3016 | 1 | jamais suivi en direct |
| 3017 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 3018 | 1 | jamais suivi en direct |
| 301D | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 301E | 1 | tout à 0xFF ; jamais suivi en direct |
| 301F | 1 | jamais suivi en direct |
| 3020 | 1 | jamais suivi en direct |
| 3021 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 3022 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 3023 | 1 | jamais suivi en direct |
| 3024 | 1 | jamais suivi en direct |
| 3025 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 3027 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| F062 | 1 | tout à 0xFF ; jamais suivi en direct |
| F0D0 | 3 | ce n'est pas l'odomètre, contrairement au même numéro sur d'autres calculateurs : la valeur est très loin de la plage ; jamais suivi en direct |
| FD00 | 256 | tronquée au balayage : début et fin lus, milieu manquant ; bloc opaque (clé, signature ou certificat ?) : ne pas publier son contenu |
| FE00 | 129 | table ou structure ; jamais suivi en direct |
| FE01 | 129 | table ou structure ; jamais suivi en direct |
| FE02 | 129 | table ou structure ; jamais suivi en direct |
| FE03 | 129 | table ou structure ; jamais suivi en direct |
| FE04 | 129 | table ou structure ; jamais suivi en direct |
| FE05 | 129 | table ou structure ; jamais suivi en direct |
| FE06 | 129 | tronquée au balayage : début et fin lus, milieu manquant ; la part lue est presque toute à zéro |
| FE07 | 129 | table ou structure ; jamais suivi en direct |
| FE0A | 129 | table ou structure ; traité comme privé, comme 22FE08 à côté : ne pas publier son contenu ; jamais suivi en direct |
