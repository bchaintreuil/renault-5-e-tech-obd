# ECU 0x98 : HVAC2, second calculateur thermique

Requête `18DA98F1`, réponse `18DAF198`, service UDS `22`. Nom réseau (`F011`) : `RDENSHVAC2`.

82 DIDs répondent : 15 identifiés, 24 probables, 43 inconnus.

Généré depuis [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) par `tools/build_sheets.py`. Ne pas modifier à la main. Aucune valeur relevée sur la voiture n'est publiée : la colonne *Exemple* contient des valeurs brutes inventées, qui illustrent seulement la formule.

Version anglaise : [ecu-98-hvac2.md](../../en/pids/ecu-98-hvac2.md)

## Identifiés (15)

| DID | Octets | Indice | Signification | Décodage | Exemple | Preuves et remarques |
|---|---|---|---|---|---|---|
| DF06 | 32 | 5/5 | Bitmap des DIDs lisibles du bloc 0x06xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DF30 | 32 | 5/5 | Bitmap des DIDs lisibles du bloc 0x30xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DFDF | 32 | 5/5 | Bitmap des DIDs lisibles du bloc 0xDFxx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DFEE | 32 | 5/5 | Bitmap des DIDs lisibles du bloc 0xEExx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DFF0 | 32 | 5/5 | Bitmap des DIDs lisibles du bloc 0xF0xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DFF1 | 32 | 5/5 | Bitmap des DIDs lisibles du bloc 0xF1xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DFFD | 32 | 5/5 | Bitmap des DIDs lisibles du bloc 0xFDxx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| F187 | 10 | 5/5 | vehicleManufacturerSparePartNumber (référence pièce) | 285259091R |  | DID normalisé ISO 14229 |
| F188 | 10 | 5/5 | vehicleManufacturerECUSoftwareNumber |  |  | DID normalisé ISO 14229 |
| F18A | 10 | 5/5 | systemSupplierIdentifier (fournisseur) | A427 |  | DID normalisé ISO 14229 |
| F18C | 20 | 5/5 | ECUSerialNumber |  |  | DID normalisé ISO 14229 |
| F190 | 17 | 5/5 | VIN |  |  | DID normalisé ISO 14229 |
| F191 | 10 | 5/5 | vehicleManufacturerECUHardwareNumber | 285J94992R |  | DID normalisé ISO 14229 |
| F194 | 32 | 5/5 | systemSupplierECUSoftwareNumber | 275315893R |  | DID normalisé ISO 14229 |
| F195 | 32 | 5/5 | systemSupplierECUSoftwareVersionNumber | 81 |  | DID normalisé ISO 14229 |

## Probables (24)

| DID | Octets | Indice | Signification | Décodage | Exemple | Preuves et remarques |
|---|---|---|---|---|---|---|
| DFEC | 32 | 4/5 | Bitmap des DIDs du bloc 0xECxx |  |  | même structure que les bitmaps DFxx vérifiées ; ne correspond pas exactement au scan |
| DFED | 32 | 4/5 | Bitmap des DIDs du bloc 0xEDxx |  |  | même structure que les bitmaps DFxx vérifiées ; ne correspond pas exactement au scan |
| F011 | 10 | 4/5 | IndexSrvData (nom de la base diag du calculateur) | RDENSHVAC2 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F012 | 10 | 4/5 | Numéro de logiciel constructeur (Ref C) | 285259091R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F0D1 | 1 | 4/5 | Nombre de cycles (compteur lié aux défauts) |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A0 | 1 | 4/5 | diagnosticVersion (version de diagnostic) | 04 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A1 | 10 | 4/5 | Référence pièce (variante Nissan) |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A2 | 10 | 4/5 | Référence du fichier de configuration |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F0D0 | 3 | 3/5 | Mileage |  |  | même DID nommé dans CanZE (AAU) |
| ECDF | 32 | 2/5 | Bitmap de DIDs du bloc 0xDFxx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| ECF0 | 32 | 2/5 | Bitmap de DIDs du bloc 0xF0xx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| ECF1 | 32 | 2/5 | Bitmap de DIDs du bloc 0xF1xx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| ED06 | 32 | 2/5 | Bitmap de DIDs du bloc 0x06xx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| ED30 | 32 | 2/5 | Bitmap de DIDs du bloc 0x30xx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| EDDF | 32 | 2/5 | Bitmap de DIDs du bloc 0xDFxx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| EEDF | 32 | 2/5 | Bitmap de DIDs du bloc 0xDFxx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| FE08 | 129 | 2/5 | Enregistrement de 129 octets contenant le VIN |  |  | VIN lisible dans la trame |
| FE09 | 129 | 2/5 | Enregistrement de 129 octets contenant le kilométrage (octets 8 à 11, /100) |  |  | même valeur que le BMS (DADB 22925F) |
| 3006 | 1 | 1/5 | Température (°C) | raw-40 |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve |
| 3008 | 1 | 1/5 | Température (°C) | raw-40 [°C] | 0x3C -> 20 °C | 3008, 3009, 300A et 301B sont groupés dans la plage des températures lues ailleurs |
| 3009 | 1 | 1/5 | Température (°C) | raw-40 [°C] | 0x3C -> 20 °C | 3008, 3009, 300A et 301B sont groupés dans la plage des températures lues ailleurs |
| 300A | 1 | 1/5 | Température (°C) | raw-40 [°C] | 0x3C -> 20 °C | 3008, 3009, 300A et 301B sont groupés dans la plage des températures lues ailleurs |
| 301B | 1 | 1/5 | Température (°C) | raw-40 [°C] | 0x3C -> 20 °C | 3008, 3009, 300A et 301B sont groupés dans la plage des températures lues ailleurs |
| 3026 | 1 | 1/5 | Température (°C) | raw-40 |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve |

## Inconnus (43)

| DID | Octets | Remarques |
|---|---|---|
| 0604 | 1 | tout à zéro au scan à l'arrêt |
| 3000 | 1 |  |
| 3001 | 1 | tout à zéro au scan à l'arrêt |
| 3002 | 1 | tout à zéro au scan à l'arrêt |
| 3003 | 1 | tout à zéro au scan à l'arrêt |
| 3004 | 1 | tout à zéro au scan à l'arrêt |
| 3005 | 1 |  |
| 3007 | 1 |  |
| 300B | 1 | tout à zéro au scan à l'arrêt |
| 300C | 1 | tout à zéro au scan à l'arrêt |
| 300D | 1 |  |
| 300E | 1 |  |
| 300F | 1 |  |
| 3010 | 1 |  |
| 3011 | 1 | tout à zéro au scan à l'arrêt |
| 3012 | 1 |  |
| 3013 | 1 | tout à zéro au scan à l'arrêt |
| 3014 | 1 |  |
| 3015 | 1 | tout à zéro au scan à l'arrêt |
| 3016 | 1 |  |
| 3017 | 1 | tout à zéro au scan à l'arrêt |
| 3018 | 1 |  |
| 301D | 1 | tout à zéro au scan à l'arrêt |
| 301E | 1 | tout à 0xFF |
| 301F | 1 |  |
| 3020 | 1 |  |
| 3021 | 1 | tout à zéro au scan à l'arrêt |
| 3022 | 1 | tout à zéro au scan à l'arrêt |
| 3023 | 1 |  |
| 3024 | 1 |  |
| 3025 | 1 | tout à zéro au scan à l'arrêt |
| 3027 | 2 | tout à zéro au scan à l'arrêt |
| F062 | 1 | tout à 0xFF |
| FD00 | 3 | réponse tronquée, à relire |
| FE00 | 129 | table ou structure |
| FE01 | 129 | table ou structure |
| FE02 | 129 | table ou structure |
| FE03 | 129 | table ou structure |
| FE04 | 129 | table ou structure |
| FE05 | 129 | table ou structure |
| FE06 | 3 | réponse tronquée, à relire |
| FE07 | 129 | table ou structure |
| FE0A | 129 | table ou structure |
