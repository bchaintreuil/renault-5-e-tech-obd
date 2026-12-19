# ECU 0xDD : Chargeur embarqué et DC/DC

Requête `18DADDF1`, réponse `18DAF1DD`, service UDS `22`. Nom réseau (`F011`) : `RZJEVDCDC2`.

133 DIDs répondent : 30 identifiés, 53 probables, 50 inconnus.

Généré depuis [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) par `tools/build_sheets.py`. Ne pas modifier à la main. Aucune valeur relevée sur la voiture n'est publiée : la colonne *Exemple* contient des valeurs brutes inventées, qui illustrent seulement la formule.

Version anglaise : [ecu-dd-charger-dcdc.md](../../en/pids/ecu-dd-charger-dcdc.md)

## Identifiés (30)

| DID | Octets | Indice | Signification | Décodage | Exemple | Preuves et remarques |
|---|---|---|---|---|---|---|
| 3002 | 2 | 5/5 | Tension HT (V) | raw/10 [V] | 0x0E10 -> 360 V | comme la tension du pack lue sur le BMS ; varie entre deux lectures ; égale à la tension du Mode 01 en suivi direct |
| 3004 | 2 | 5/5 | Tension de sortie DC/DC 12 V (V) | raw/1000 [V] | 0x34BC -> 13.5 V | varie entre deux lectures ; plus élevée en charge que hors charge, comme la tension mesurée par l'adaptateur |
| 3032 | 2 | 5/5 | Tension HT, 2e mesure (V) | raw/10 [V] | 0x0E10 -> 360 V | comme la tension du pack lue sur le BMS ; varie entre deux lectures ; égale à la tension du Mode 01 en suivi direct |
| 5000 | 2 | 5/5 | Tension secteur AC (V) | raw/10 [V] | 0x0E10 -> 360 V | valeur de l'ordre du secteur, qui bouge légèrement entre deux lectures ; voiture branchée en alternatif pendant le scan ; varie entre deux lectures ; tension du secteur en charge, proche de zéro dès l'arrêt de la charge, même câble branché |
| 5002 | 2 | 5/5 | Tension secteur AC, 2e mesure (V) | raw/10 [V] | 0x0E10 -> 360 V | valeur de l'ordre du secteur, voiture branchée en alternatif ; varie entre deux lectures ; tension du secteur en charge, proche de zéro dès l'arrêt de la charge, même câble branché |
| 5008 | 2 | 5/5 | Tension HT vue par le chargeur (V) | raw/10 [V] | 0x0E10 -> 360 V | comme la tension du pack lue sur le BMS ; égale à la tension du Mode 01 en suivi direct |
| 5024 | 2 | 5/5 | Fréquence secteur (Hz) | raw/10 [Hz] | 0x01F4 -> 50 Hz | fréquence du secteur, voiture branchée en alternatif ; fréquence du secteur en charge, nulle sinon |
| 5036 | 2 | 5/5 | Tension HT vue par le chargeur, 2e mesure (V) | raw/10 [V] | 0x0E10 -> 360 V | comme la tension du pack lue sur le BMS ; égale à la tension du Mode 01 en suivi direct |
| DF01 | 32 | 5/5 | Bitmap des DIDs lisibles du bloc 0x01xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DF03 | 32 | 5/5 | Bitmap des DIDs lisibles du bloc 0x03xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DF30 | 32 | 5/5 | Bitmap des DIDs lisibles du bloc 0x30xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DF50 | 32 | 5/5 | Bitmap des DIDs lisibles du bloc 0x50xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DFDF | 32 | 5/5 | Bitmap des DIDs lisibles du bloc 0xDFxx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DFEC | 32 | 5/5 | Bitmap des DIDs lisibles du bloc 0xECxx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DFEE | 32 | 5/5 | Bitmap des DIDs lisibles du bloc 0xEExx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DFF0 | 32 | 5/5 | Bitmap des DIDs lisibles du bloc 0xF0xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DFF1 | 32 | 5/5 | Bitmap des DIDs lisibles du bloc 0xF1xx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| DFFD | 32 | 5/5 | Bitmap des DIDs lisibles du bloc 0xFDxx |  |  | vérifié : la bitmap annonce exactement les DIDs qui ont répondu au scan |
| F182 | 10 | 5/5 | applicationDataIdentification |  |  | DID normalisé ISO 14229 |
| F187 | 10 | 5/5 | vehicleManufacturerSparePartNumber (référence pièce) | 296054290R |  | DID normalisé ISO 14229 |
| F188 | 10 | 5/5 | vehicleManufacturerECUSoftwareNumber | 296E27502R |  | DID normalisé ISO 14229 |
| F18A | 10 | 5/5 | systemSupplierIdentifier (fournisseur) | EVTECH |  | DID normalisé ISO 14229 |
| F18C | 20 | 5/5 | ECUSerialNumber |  |  | DID normalisé ISO 14229 |
| F18E | 10 | 5/5 | vehicleManufacturerKitAssemblyPartNumber |  |  | DID normalisé ISO 14229 |
| F190 | 17 | 5/5 | VIN |  |  | DID normalisé ISO 14229 |
| F191 | 10 | 5/5 | vehicleManufacturerECUHardwareNumber | 296052212R |  | DID normalisé ISO 14229 |
| F194 | 10 | 5/5 | systemSupplierECUSoftwareNumber | D200 |  | DID normalisé ISO 14229 |
| F195 | 32 | 5/5 | systemSupplierECUSoftwareVersionNumber | 3077 |  | DID normalisé ISO 14229 |
| F196 | 10 | 5/5 | exhaustRegulationOrTypeApprovalNumber | HMLGTXXXXX |  | DID normalisé ISO 14229 |
| F197 | 32 | 5/5 | systemNameOrEngineType | 296054290R |  | DID normalisé ISO 14229 |

## Probables (53)

| DID | Octets | Indice | Signification | Décodage | Exemple | Preuves et remarques |
|---|---|---|---|---|---|---|
| 3010 | 2 | 4/5 | Tension 12 V (V) | raw/1000 [V] | 0x34BC -> 13.5 V | varie entre deux lectures ; suit 223004, légèrement en dessous |
| 3023 | 2 | 4/5 | Tension 12 V (V) | raw/1000 [V] | 0x34BC -> 13.5 V | suit 223004, légèrement en dessous |
| 5032 | 2 | 4/5 | Courant AC maximal autorisé (A) | raw/10 [A] | 0x0064 -> 10 A | valeur usuelle d'une prise ou borne monophasée ; égal au calibre de la prise en charge, nul débranché, légèrement supérieur câble branché en attente |
| F010 | 16 | 4/5 | Fingerprint (empreinte de programmation) |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F011 | 10 | 4/5 | IndexSrvData (nom de la base diag du calculateur) | RZJEVDCDC2 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F012 | 10 | 4/5 | Numéro de logiciel constructeur (Ref C) | 296E27502R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A0 | 1 | 4/5 | diagnosticVersion (version de diagnostic) | 11 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A1 | 10 | 4/5 | Référence pièce (variante Nissan) | 296054290R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A2 | 10 | 4/5 | Référence du fichier de configuration | 296054290R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| 3005 | 2 | 3/5 | Courant de sortie DC/DC 12 V (A) | raw/10 [A] | 0x0064 -> 10 A | varie entre deux lectures ; varie avec la charge du réseau 12 V en suivi direct, non recoupé |
| 5001 | 2 | 3/5 | État du chargeur | 131 en charge, 133 arrêté ou débranché, 134 branché en attente, 132 transition |  | suit l'arrêt, le débranchement, le rebranchement et la reprise annoncés |
| 5009 | 2 | 3/5 | Courant de sortie haute tension du chargeur (A) | raw/100 |  | légèrement au-dessus du courant reçu par la batterie en charge alternative ; proche de zéro hors charge |
| 5011 | 2 | 3/5 | Puissance de charge (W) | raw-30000 |  | à quelques pour cent de la puissance de charge affichée au tableau de bord ; nul hors charge |
| 5015 | 1 | 3/5 | Charge en cours | 1 en charge, 0 sinon |  | suit l'arrêt et la reprise annoncés de la charge |
| 5020 | 1 | 3/5 | Charge en cours | 1 en charge, 0 sinon |  | suit l'arrêt et la reprise annoncés de la charge |
| F013 | 10 | 3/5 | Secondary Operational Reference |  |  | même DID nommé dans CanZE (ABS-VDC) |
| F0A0 | 1 | 3/5 | FOTA Status |  |  | même DID nommé dans CanZE (LBC2) |
| F0A1 | 10 | 3/5 | FOTA_Resume flag and Address |  |  | même DID nommé dans CanZE (S-GW3) |
| F0A5 | 1 | 3/5 | FOTA cancel counter |  |  | même DID nommé dans CanZE (LBC2) |
| F111 | 10 | 3/5 | VehicleManufacturerECUHardwareNumber_DAI |  |  | même DID nommé dans CanZE (ABS-VDC) |
| F121 | 20 | 3/5 | VehicleManufacturerECUSoftwareNumber_DAI |  |  | même DID nommé dans CanZE (ABS-VDC) |
| 3015 | 2 | 2/5 | État lié à la charge | une valeur en charge, une autre sinon |  | suit l'arrêt et la reprise annoncés de la charge |
| 3020 | 1 | 2/5 | État lié à la charge | 132 en charge, 92 puis 52 à l'arrêt, 0 au rebranchement |  | pas une température |
| 3021 | 1 | 2/5 | État lié à la charge | 133 en charge, 116 à l'arrêt, 100 au rebranchement |  | suit 223020 |
| 5005 | 2 | 2/5 | Grandeur qui suit la charge | raw-32768 |  | non nuls en charge, nuls sinon ; échelle inconnue |
| 5006 | 2 | 2/5 | Grandeur qui suit la charge | raw-32768 |  | non nuls en charge, nuls sinon ; échelle inconnue |
| 500B | 1 | 2/5 | État lié à la charge | 5 en charge, 3 sinon |  | suit l'arrêt et la reprise annoncés de la charge |
| 5017 | 2 | 2/5 | Fréquence nominale du secteur (Hz) | raw/10 [Hz] | 0x01F4 -> 50 Hz | fréquence du secteur, voiture branchée en alternatif ; valeur fixe, peut aussi être une consigne ; constant y compris débranché : valeur nominale, pas une mesure |
| 5025 | 1 | 2/5 | Tension nominale du secteur (V) ? | raw [V] |  | constant en suivi direct, y compris débranché : valeur nominale, pas une mesure |
| 5029 | 2 | 2/5 | État lié à la charge | une valeur en charge, une autre sinon |  | suit l'arrêt et la reprise annoncés de la charge |
| 5030 | 1 | 2/5 | État lié à la charge | 1 en charge, 4 sinon |  | suit l'arrêt et la reprise annoncés de la charge |
| EC01 | 32 | 2/5 | Bitmap de DIDs du bloc 0x01xx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| EC03 | 32 | 2/5 | Bitmap de DIDs du bloc 0x03xx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| ECDF | 32 | 2/5 | Bitmap de DIDs du bloc 0xDFxx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| ECF0 | 32 | 2/5 | Bitmap de DIDs du bloc 0xF0xx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| ECF1 | 32 | 2/5 | Bitmap de DIDs du bloc 0xF1xx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| ECFD | 32 | 2/5 | Bitmap de DIDs du bloc 0xFDxx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| EE02 | 32 | 2/5 | Bitmap de DIDs du bloc 0x02xx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| EEDF | 32 | 2/5 | Bitmap de DIDs du bloc 0xDFxx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| EEFF | 32 | 2/5 | Bitmap de DIDs du bloc 0xFFxx, autre attribut (écriture, contrôle d'E/S ?) |  |  | même structure que DFxx |
| 3007 | 1 | 1/5 | État réinitialisé au branchement | valeurs stables en temps normal |  | passent par d'autres valeurs pendant quelques secondes au rebranchement du câble |
| 3022 | 2 | 1/5 | Température DC/DC (°C) | raw/10-40 [°C] |  | proche de 3024 décodé en raw-40 ; varie entre deux lectures |
| 3024 | 1 | 1/5 | Température DC/DC (°C) | raw-40 [°C] | 0x3C -> 20 °C |  |
| 3030 | 1 | 1/5 | État réinitialisé au branchement | valeurs stables en temps normal |  | passent par d'autres valeurs pendant quelques secondes au rebranchement du câble |
| 3033 | 1 | 1/5 | État réinitialisé au branchement | valeurs stables en temps normal |  | passent par d'autres valeurs pendant quelques secondes au rebranchement du câble |
| 3034 | 1 | 1/5 | État réinitialisé au branchement | valeurs stables en temps normal |  | passent par d'autres valeurs pendant quelques secondes au rebranchement du câble |
| 5003 | 2 | 1/5 | Grandeur qui suit la charge | raw |  | non nuls en charge, proches de zéro sinon (22500A flotte) ; échelle inconnue |
| 5004 | 2 | 1/5 | Grandeur qui suit la charge | raw |  | non nuls en charge, proches de zéro sinon (22500A flotte) ; échelle inconnue |
| 500A | 2 | 1/5 | Grandeur qui suit la charge | raw |  | non nuls en charge, proches de zéro sinon (22500A flotte) ; échelle inconnue |
| 5010 | 2 | 1/5 | Grandeur qui suit la charge | raw |  | non nuls en charge, proches de zéro sinon (22500A flotte) ; échelle inconnue |
| 5021 | 2 | 1/5 | Température chargeur (°C) | raw/10-40 [°C] |  | 5021 à 5023 sont groupés dans une plage de température plausible ; varie entre deux lectures |
| 5022 | 2 | 1/5 | Température chargeur (°C) | raw/10-40 [°C] |  | 5021 à 5023 sont groupés dans une plage de température plausible |
| 5023 | 2 | 1/5 | Température chargeur (°C) | raw/10-40 [°C] |  | 5021 à 5023 sont groupés dans une plage de température plausible ; varie entre deux lectures |

## Inconnus (50)

| DID | Octets | Remarques |
|---|---|---|
| 0147 | 68 | table ou structure |
| 0148 | 1 | tout à zéro au scan à l'arrêt |
| 0300 | 1 | tout à 0xFF |
| 0301 | 1 | tout à zéro au scan à l'arrêt |
| 3000 | 2 | tout à zéro au scan à l'arrêt |
| 3001 | 2 |  |
| 3003 | 2 |  |
| 3006 | 2 | constant alors que le courant du convertisseur double : pas sa puissance de sortie |
| 3011 | 2 | constant alors que la tension du réseau 12 V change : pas la tension du réseau 12 V |
| 3012 | 2 | varie entre deux lectures |
| 3013 | 2 | varie entre deux lectures |
| 3016 | 1 |  |
| 3017 | 1 | tout à zéro au scan à l'arrêt |
| 3031 | 1 |  |
| 3035 | 2 | varie entre deux lectures |
| 3036 | 2 | varie entre deux lectures |
| 5007 | 2 |  |
| 5012 | 2 |  |
| 5013 | 1 |  |
| 5014 | 1 | tout à zéro au scan à l'arrêt |
| 5016 | 1 | tout à zéro au scan à l'arrêt |
| 5018 | 2 | tout à zéro au scan à l'arrêt |
| 5019 | 1 |  |
| 501A | 1 |  |
| 501B | 1 |  |
| 501C | 1 |  |
| 501D | 1 |  |
| 501E | 1 | tout à zéro au scan à l'arrêt |
| 501F | 1 |  |
| 5026 | 2 | varie entre deux lectures |
| 5027 | 2 | tout à zéro au scan à l'arrêt |
| 5028 | 2 | tout à zéro au scan à l'arrêt |
| 5031 | 2 | tout à zéro au scan à l'arrêt |
| 5033 | 1 | tout à zéro au scan à l'arrêt |
| 5034 | 1 | tout à zéro au scan à l'arrêt |
| 5035 | 1 |  |
| 5037 | 2 |  |
| 5070 | 5 | chaîne ASCII |
| 5071 | 5 | chaîne ASCII |
| 5072 | 5 | chaîne ASCII |
| 5073 | 5 | chaîne ASCII |
| 5074 | 5 | chaîne ASCII |
| 5075 | 5 | chaîne ASCII |
| F062 | 1 | tout à 0xFF |
| F0A2 | 1 |  |
| F0AA | 6 |  |
| F0AB | 6 |  |
| FD01 | 256 | bloc opaque (signature ou certificat ?) |
| FD02 | 256 | bloc opaque (signature ou certificat ?) |
| FD03 | 256 | bloc opaque (signature ou certificat ?) |
