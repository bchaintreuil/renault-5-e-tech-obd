# ECU 0xD4 : Passerelle sécurisée (Bosch S-GW)

Requête `18DAD4F1`, réponse `18DAF1D4`, service UDS `22`. Nom réseau (`F011`) : `RBOSCSGW02`.

118 DIDs répondent : 15 identifiés, 14 probables, 89 inconnus.

Généré depuis [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) par `tools/build_sheets.py`. Ne pas modifier à la main. Aucune valeur relevée sur la voiture n'est publiée : la colonne *Exemple* contient des valeurs brutes inventées, qui illustrent seulement la formule.

Version anglaise : [ecu-d4-gateway.md](../../en/pids/ecu-d4-gateway.md)

## Identifiés (15)

| DID | Octets | Indice | Signification | Décodage | Exemple | Preuves et remarques |
|---|---|---|---|---|---|---|
| DF01 | 32 | 5/5 | Bitmap des DIDs lisibles du bloc 0x01xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DF06 | 32 | 5/5 | Bitmap des DIDs lisibles du bloc 0x06xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DF07 | 32 | 5/5 | Bitmap des DIDs lisibles du bloc 0x07xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DF08 | 32 | 5/5 | Bitmap des DIDs lisibles du bloc 0x08xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DF09 | 32 | 5/5 | Bitmap des DIDs lisibles du bloc 0x09xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| F182 | 9 | 5/5 | applicationDataIdentification |  |  | DID normalisé ISO 14229 |
| F187 | 10 | 5/5 | vehicleManufacturerSparePartNumber (référence pièce) | 284Z10857R |  | DID normalisé ISO 14229 |
| F188 | 10 | 5/5 | vehicleManufacturerECUSoftwareNumber | 284Z10857R |  | DID normalisé ISO 14229 |
| F18A | 4 | 5/5 | systemSupplierIdentifier (fournisseur) | B408 |  | DID normalisé ISO 14229 |
| F18C | 3 | 5/5 | ECUSerialNumber |  |  | DID normalisé ISO 14229 ; réponse tronquée, à relire |
| F18E | 10 | 5/5 | vehicleManufacturerKitAssemblyPartNumber |  |  | DID normalisé ISO 14229 |
| F190 | 17 | 5/5 | VIN |  |  | DID normalisé ISO 14229 |
| F191 | 10 | 5/5 | vehicleManufacturerECUHardwareNumber | 285J94784R |  | DID normalisé ISO 14229 |
| F194 | 3 | 5/5 | systemSupplierECUSoftwareNumber |  |  | DID normalisé ISO 14229 ; réponse tronquée, à relire |
| F195 | 3 | 5/5 | systemSupplierECUSoftwareVersionNumber |  |  | DID normalisé ISO 14229 ; réponse tronquée, à relire |

## Probables (14)

| DID | Octets | Indice | Signification | Décodage | Exemple | Preuves et remarques |
|---|---|---|---|---|---|---|
| DF02 | 32 | 4/5 | Bitmap des DIDs du bloc 0x02xx |  |  | même structure que les bitmaps DFxx vérifiées ; ne correspond pas exactement au scan |
| DF03 | 32 | 4/5 | Bitmap des DIDs du bloc 0x03xx |  |  | même structure que les bitmaps DFxx vérifiées ; ne correspond pas exactement au scan |
| DF04 | 32 | 4/5 | Bitmap des DIDs du bloc 0x04xx |  |  | même structure que les bitmaps DFxx vérifiées ; ne correspond pas exactement au scan |
| DF05 | 32 | 4/5 | Bitmap des DIDs du bloc 0x05xx |  |  | même structure que les bitmaps DFxx vérifiées ; ne correspond pas exactement au scan |
| F010 | 16 | 4/5 | Fingerprint (empreinte de programmation) |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F011 | 10 | 4/5 | IndexSrvData (nom de la base diag du calculateur) | RBOSCSGW02 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F012 | 10 | 4/5 | Numéro de logiciel constructeur (Ref C) | 284Z38733R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A0 | 1 | 4/5 | diagnosticVersion (version de diagnostic) | 0C |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A1 | 10 | 4/5 | Référence pièce (variante Nissan) | 284Z10857R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A2 | 10 | 4/5 | Référence du fichier de configuration |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| C001 | 3 | 3/5 | Kilométrage véhicule (km) | raw [km] | 0x003039 -> 12345 km | égal à l'odomètre |
| F0D2 | 1 | 3/5 | BaterryVoltage |  |  | même DID nommé dans CanZE (MIU) |
| 0112 | 3 | 2/5 | Kilométrage véhicule (km) en tête de réponse | 3 premiers octets = odomètre (km) ; réponse tronquée |  | début de trame égal à l'odomètre ; réponse tronquée, à relire |
| EE02 | 32 | 2/5 | Bitmap de DIDs du bloc 0x02xx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |

## Inconnus (89)

| DID | Octets | Remarques |
|---|---|---|
| 0100 | 1 | tout à 0xFF |
| 0111 | 3 | réponse tronquée, à relire |
| 0200 | 1 | tout à zéro au scan à l'arrêt |
| 0210 | 1 | tout à zéro au scan à l'arrêt |
| 0211 | 1 | tout à zéro au scan à l'arrêt |
| 0220 | 2 | tout à zéro au scan à l'arrêt |
| 0221 | 3 | réponse tronquée, à relire |
| 0222 | 3 | réponse tronquée, à relire |
| 0223 | 3 | réponse tronquée, à relire |
| 0224 | 3 | réponse tronquée, à relire |
| 0225 | 3 | réponse tronquée, à relire |
| 06FE | 4 | tout à zéro au scan à l'arrêt |
| 06FF | 1 |  |
| 0701 | 2 |  |
| 0706 | 3 | réponse tronquée, à relire |
| 0801 | 2 | tout à zéro au scan à l'arrêt |
| 0802 | 3 | réponse tronquée, à relire |
| 0803 | 3 | réponse tronquée, à relire |
| 0804 | 3 | réponse tronquée, à relire |
| 0805 | 3 | réponse tronquée, à relire |
| 0901 | 3 | réponse tronquée, à relire |
| 0902 | 3 | réponse tronquée, à relire |
| 0903 | 3 | réponse tronquée, à relire |
| 1111 | 3 | réponse tronquée, à relire |
| 1200 | 3 | réponse tronquée, à relire |
| 1210 | 3 | réponse tronquée, à relire |
| 1215 | 3 | réponse tronquée, à relire |
| 1220 | 3 | réponse tronquée, à relire |
| 1230 | 3 | réponse tronquée, à relire |
| 1235 | 3 | réponse tronquée, à relire |
| 1240 | 3 | réponse tronquée, à relire |
| 1300 | 11 | table ou structure |
| 1310 | 3 | réponse tronquée, à relire |
| DA00 | 3 | réponse tronquée, à relire |
| DA10 | 3 | réponse tronquée, à relire |
| DA11 | 3 | réponse tronquée, à relire |
| DA12 | 3 | réponse tronquée, à relire |
| DA13 | 3 | réponse tronquée, à relire |
| DA14 | 3 | réponse tronquée, à relire |
| DF11 | 3 | réponse tronquée, à relire |
| DF12 | 3 | réponse tronquée, à relire |
| DF13 | 3 | réponse tronquée, à relire |
| DFC0 | 3 | réponse tronquée, à relire |
| DFDA | 3 | réponse tronquée, à relire |
| DFDF | 3 | réponse tronquée, à relire |
| DFEC | 3 | réponse tronquée, à relire |
| DFEE | 3 | réponse tronquée, à relire |
| DFF0 | 3 | réponse tronquée, à relire |
| DFF1 | 3 | réponse tronquée, à relire |
| DFFD | 3 | réponse tronquée, à relire |
| EC01 | 3 | réponse tronquée, à relire |
| EC02 | 3 | réponse tronquée, à relire |
| EC07 | 3 | réponse tronquée, à relire |
| ECDF | 3 | réponse tronquée, à relire |
| ECF0 | 3 | réponse tronquée, à relire |
| ECF1 | 3 | réponse tronquée, à relire |
| EEDF | 3 | réponse tronquée, à relire |
| F055 | 24 | table ou structure |
| F056 | 31 | table ou structure |
| F057 | 7 |  |
| F058 | 8 |  |
| F05A | 1 | tout à zéro au scan à l'arrêt |
| F05B | 19 | table ou structure |
| F05C | 3 | réponse tronquée, à relire |
| F05D | 2 | tout à zéro au scan à l'arrêt |
| F05E | 3 | réponse tronquée, à relire |
| F05F | 10 | table ou structure |
| F060 | 3 | réponse tronquée, à relire |
| F0A2 | 1 |  |
| F0A6 | 1 | tout à zéro au scan à l'arrêt |
| F1F0 | 3 | réponse tronquée, à relire |
| F1F1 | 2 |  |
| F1F3 | 3 | réponse tronquée, à relire |
| F1F4 | 1 |  |
| F1F5 | 1 | tout à zéro au scan à l'arrêt |
| F1F6 | 1 | tout à zéro au scan à l'arrêt |
| F1F7 | 1 |  |
| F1F9 | 1 | tout à zéro au scan à l'arrêt |
| F1FB | 1 | tout à zéro au scan à l'arrêt |
| FD01 | 3 | réponse tronquée, à relire |
| FD02 | 3 | réponse tronquée, à relire |
| FD10 | 3 | réponse tronquée, à relire |
| FD11 | 3 | réponse tronquée, à relire |
| FD12 | 3 | réponse tronquée, à relire |
| FD13 | 3 | réponse tronquée, à relire |
| FD14 | 3 | réponse tronquée, à relire |
| FD15 | 3 | réponse tronquée, à relire |
| FD16 | 3 | réponse tronquée, à relire |
| FD20 | 3 | réponse tronquée, à relire |
