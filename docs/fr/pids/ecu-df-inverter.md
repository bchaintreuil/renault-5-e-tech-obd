# ECU 0xDF : Onduleur de traction (Vitesco)

Requête `18DADFF1`, réponse `18DAF1DF`, service UDS `22`. Nom réseau (`F011`) : `RVITESPEB2`.

663 DIDs répondent : 173 identifiés, 40 probables, 450 inconnus. Preuve des deux premiers : 10 mesurés, 182 connus par une source ou une norme seule, 21 hypothèses.

Généré depuis [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) par `tools/build_sheets.py`. Ne pas modifier à la main. Aucune valeur relevée sur la voiture n'est publiée : la colonne *Exemple* contient des valeurs brutes inventées, qui illustrent seulement la formule.

Version anglaise : [ecu-df-inverter.md](../../en/pids/ecu-df-inverter.md)

## Identifiés (173)

| DID | Octets | Indice | Preuve | Signification | Décodage | Exemple | Remarques |
|---|---|---|---|---|---|---|---|
| 0100 | 4 | 5/5 | source | Masque des DIDs supportés 0101 à 0120 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0120 | 4 | 5/5 | source | Masque des DIDs supportés 0121 à 0140 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0140 | 4 | 5/5 | source | Masque des DIDs supportés 0141 à 0160 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0160 | 4 | 5/5 | source | Masque des DIDs supportés 0161 à 0180 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0180 | 4 | 5/5 | source | Masque des DIDs supportés 0181 à 01A0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 01A0 | 4 | 5/5 | source | Masque des DIDs supportés 01A1 à 01C0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 01C0 | 4 | 5/5 | source | Masque des DIDs supportés 01C1 à 01E0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 01E0 | 4 | 5/5 | source | Masque des DIDs supportés 01E1 à 0200 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0200 | 4 | 5/5 | source | Masque des DIDs supportés 0201 à 0220 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0220 | 4 | 5/5 | source | Masque des DIDs supportés 0221 à 0240 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0240 | 4 | 5/5 | source | Masque des DIDs supportés 0241 à 0260 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0260 | 4 | 5/5 | source | Masque des DIDs supportés 0261 à 0280 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0280 | 4 | 5/5 | source | Masque des DIDs supportés 0281 à 02A0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 02A0 | 4 | 5/5 | source | Masque des DIDs supportés 02A1 à 02C0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 02C0 | 4 | 5/5 | source | Masque des DIDs supportés 02C1 à 02E0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 02E0 | 4 | 5/5 | source | Masque des DIDs supportés 02E1 à 0300 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0300 | 4 | 5/5 | source | Masque des DIDs supportés 0301 à 0320 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0320 | 4 | 5/5 | source | Masque des DIDs supportés 0321 à 0340 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0340 | 4 | 5/5 | source | Masque des DIDs supportés 0341 à 0360 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0360 | 4 | 5/5 | source | Masque des DIDs supportés 0361 à 0380 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0380 | 4 | 5/5 | source | Masque des DIDs supportés 0381 à 03A0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 03A0 | 4 | 5/5 | source | Masque des DIDs supportés 03A1 à 03C0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 03C0 | 4 | 5/5 | source | Masque des DIDs supportés 03C1 à 03E0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 03E0 | 4 | 5/5 | source | Masque des DIDs supportés 03E1 à 0400 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0400 | 4 | 5/5 | source | Masque des DIDs supportés 0401 à 0420 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0420 | 4 | 5/5 | source | Masque des DIDs supportés 0421 à 0440 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0440 | 4 | 5/5 | source | Masque des DIDs supportés 0441 à 0460 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 1000 | 4 | 5/5 | source | Masque des DIDs supportés 1001 à 1020 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 1020 | 4 | 5/5 | source | Masque des DIDs supportés 1021 à 1040 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 1040 | 4 | 5/5 | source | Masque des DIDs supportés 1041 à 1060 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 1060 | 4 | 5/5 | source | Masque des DIDs supportés 1061 à 1080 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 1080 | 4 | 5/5 | source | Masque des DIDs supportés 1081 à 10A0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 10A0 | 4 | 5/5 | source | Masque des DIDs supportés 10A1 à 10C0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 10C0 | 4 | 5/5 | source | Masque des DIDs supportés 10C1 à 10E0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 10E0 | 4 | 5/5 | source | Masque des DIDs supportés 10E1 à 1100 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 1100 | 4 | 5/5 | source | Masque des DIDs supportés 1101 à 1120 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 1120 | 4 | 5/5 | source | Masque des DIDs supportés 1121 à 1140 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 1140 | 4 | 5/5 | source | Masque des DIDs supportés 1141 à 1160 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 1160 | 4 | 5/5 | source | Masque des DIDs supportés 1161 à 1180 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 1180 | 4 | 5/5 | source | Masque des DIDs supportés 1181 à 11A0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 11A0 | 4 | 5/5 | source | Masque des DIDs supportés 11A1 à 11C0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 11C0 | 4 | 5/5 | source | Masque des DIDs supportés 11C1 à 11E0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 11E0 | 4 | 5/5 | source | Masque des DIDs supportés 11E1 à 1200 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 1200 | 4 | 5/5 | source | Masque des DIDs supportés 1201 à 1220 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 1220 | 4 | 5/5 | source | Masque des DIDs supportés 1221 à 1240 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 2000 | 4 | 5/5 | source | Masque des DIDs supportés 2001 à 2020 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 2020 | 4 | 5/5 | source | Masque des DIDs supportés 2021 à 2040 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 2040 | 4 | 5/5 | source | Masque des DIDs supportés 2041 à 2060 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 2060 | 4 | 5/5 | source | Masque des DIDs supportés 2061 à 2080 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 2080 | 4 | 5/5 | source | Masque des DIDs supportés 2081 à 20A0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 20A0 | 4 | 5/5 | source | Masque des DIDs supportés 20A1 à 20C0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 20C0 | 4 | 5/5 | source | Masque des DIDs supportés 20C1 à 20E0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 20E0 | 4 | 5/5 | source | Masque des DIDs supportés 20E1 à 2100 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 2100 | 4 | 5/5 | source | Masque des DIDs supportés 2101 à 2120 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 2120 | 4 | 5/5 | source | Masque des DIDs supportés 2121 à 2140 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 2140 | 4 | 5/5 | source | Masque des DIDs supportés 2141 à 2160 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 2160 | 4 | 5/5 | source | Masque des DIDs supportés 2161 à 2180 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 3000 | 4 | 5/5 | source | Masque des DIDs supportés 3001 à 3020 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 3020 | 4 | 5/5 | source | Masque des DIDs supportés 3021 à 3040 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 3040 | 4 | 5/5 | source | Masque des DIDs supportés 3041 à 3060 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 3060 | 4 | 5/5 | source | Masque des DIDs supportés 3061 à 3080 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 3080 | 4 | 5/5 | source | Masque des DIDs supportés 3081 à 30A0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 30A0 | 4 | 5/5 | source | Masque des DIDs supportés 30A1 à 30C0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 30C0 | 4 | 5/5 | source | Masque des DIDs supportés 30C1 à 30E0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 30E0 | 4 | 5/5 | source | Masque des DIDs supportés 30E1 à 3100 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 3100 | 4 | 5/5 | source | Masque des DIDs supportés 3101 à 3120 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 3120 | 4 | 5/5 | source | Masque des DIDs supportés 3121 à 3140 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 3140 | 4 | 5/5 | source | Masque des DIDs supportés 3141 à 3160 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 3160 | 4 | 5/5 | source | Masque des DIDs supportés 3161 à 3180 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 3180 | 4 | 5/5 | source | Masque des DIDs supportés 3181 à 31A0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 31A0 | 4 | 5/5 | source | Masque des DIDs supportés 31A1 à 31C0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 31C0 | 4 | 5/5 | source | Masque des DIDs supportés 31C1 à 31E0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 31E0 | 4 | 5/5 | source | Masque des DIDs supportés 31E1 à 3200 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 3480 | 4 | 5/5 | source | Masque des DIDs supportés 3481 à 34A0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 4000 | 4 | 5/5 | source | Masque des DIDs supportés 4001 à 4020 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 4020 | 4 | 5/5 | source | Masque des DIDs supportés 4021 à 4040 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 4040 | 4 | 5/5 | source | Masque des DIDs supportés 4041 à 4060 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 4060 | 4 | 5/5 | source | Masque des DIDs supportés 4061 à 4080 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 4080 | 4 | 5/5 | source | Masque des DIDs supportés 4081 à 40A0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 40A0 | 4 | 5/5 | source | Masque des DIDs supportés 40A1 à 40C0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 40C0 | 4 | 5/5 | source | Masque des DIDs supportés 40C1 à 40E0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 40E0 | 4 | 5/5 | source | Masque des DIDs supportés 40E1 à 4100 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 4100 | 4 | 5/5 | source | Masque des DIDs supportés 4101 à 4120 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 4120 | 4 | 5/5 | source | Masque des DIDs supportés 4121 à 4140 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 4140 | 4 | 5/5 | source | Masque des DIDs supportés 4141 à 4160 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 4160 | 4 | 5/5 | source | Masque des DIDs supportés 4161 à 4180 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 4180 | 4 | 5/5 | source | Masque des DIDs supportés 4181 à 41A0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 41A0 | 4 | 5/5 | source | Masque des DIDs supportés 41A1 à 41C0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 41C0 | 4 | 5/5 | source | Masque des DIDs supportés 41C1 à 41E0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 41E0 | 4 | 5/5 | source | Masque des DIDs supportés 41E1 à 4200 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 4200 | 4 | 5/5 | source | Masque des DIDs supportés 4201 à 4220 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 5000 | 4 | 5/5 | source | Masque des DIDs supportés 5001 à 5020 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 5020 | 4 | 5/5 | source | Masque des DIDs supportés 5021 à 5040 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 6000 | 4 | 5/5 | source | Masque des DIDs supportés 6001 à 6020 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 6020 | 4 | 5/5 | source | Masque des DIDs supportés 6021 à 6040 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 6040 | 4 | 5/5 | source | Masque des DIDs supportés 6041 à 6060 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 6060 | 4 | 5/5 | source | Masque des DIDs supportés 6061 à 6080 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 6080 | 4 | 5/5 | source | Masque des DIDs supportés 6081 à 60A0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 7000 | 4 | 5/5 | source | Masque des DIDs supportés 7001 à 7020 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 7020 | 4 | 5/5 | source | Masque des DIDs supportés 7021 à 7040 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 7040 | 4 | 5/5 | source | Masque des DIDs supportés 7041 à 7060 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 7060 | 4 | 5/5 | source | Masque des DIDs supportés 7061 à 7080 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 7080 | 4 | 5/5 | source | Masque des DIDs supportés 7081 à 70A0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 7100 | 4 | 5/5 | source | Masque des DIDs supportés 7101 à 7120 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 8000 | 4 | 5/5 | source | Masque des DIDs supportés 8001 à 8020 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 8020 | 4 | 5/5 | source | Masque des DIDs supportés 8021 à 8040 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 8040 | 4 | 5/5 | source | Masque des DIDs supportés 8041 à 8060 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 8060 | 4 | 5/5 | source | Masque des DIDs supportés 8061 à 8080 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 8080 | 4 | 5/5 | source | Masque des DIDs supportés 8081 à 80A0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 80A0 | 4 | 5/5 | source | Masque des DIDs supportés 80A1 à 80C0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 80C0 | 4 | 5/5 | source | Masque des DIDs supportés 80C1 à 80E0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 80E0 | 4 | 5/5 | source | Masque des DIDs supportés 80E1 à 8100 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 8100 | 4 | 5/5 | source | Masque des DIDs supportés 8101 à 8120 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 8120 | 4 | 5/5 | source | Masque des DIDs supportés 8121 à 8140 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 8140 | 4 | 5/5 | source | Masque des DIDs supportés 8141 à 8160 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 8160 | 4 | 5/5 | source | Masque des DIDs supportés 8161 à 8180 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| A0E0 | 4 | 5/5 | source | Masque des DIDs supportés A0E1 à A100 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| A100 | 4 | 5/5 | source | Masque des DIDs supportés A101 à A120 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| E000 | 4 | 5/5 | source | Masque des DIDs supportés E001 à E020 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| E100 | 4 | 5/5 | source | Masque des DIDs supportés E101 à E120 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| E120 | 4 | 5/5 | source | Masque des DIDs supportés E121 à E140 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| E140 | 4 | 5/5 | source | Masque des DIDs supportés E141 à E160 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| E160 | 4 | 5/5 | source | Masque des DIDs supportés E161 à E180 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| E180 | 4 | 5/5 | source | Masque des DIDs supportés E181 à E1A0 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| EB00 | 4 | 5/5 | source | Masque des DIDs supportés EB01 à EB20 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| EBE0 | 4 | 5/5 | source | Masque des DIDs supportés EBE1 à EC00 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| F000 | 4 | 5/5 | source | Masque des DIDs supportés F001 à F020 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| F040 | 4 | 5/5 | source | Masque des DIDs supportés F041 à F060 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| F060 | 4 | 5/5 | source | Masque des DIDs supportés F061 à F080 |  |  | vérifié : dans les plages qu'ils couvrent, les 138 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| F180 | 32 | 5/5 | source | bootSoftwareIdentification | .VitescoBoot-FS_REH00_0L0_725 |  | DID normalisé ISO 14229 |
| F182 | 10 | 5/5 | source | applicationDataIdentification |  |  | DID normalisé ISO 14229 |
| F186 | 1 | 5/5 | source | activeDiagnosticSession |  |  | DID normalisé ISO 14229 |
| F187 | 10 | 5/5 | source | vehicleManufacturerSparePartNumber (référence pièce) | 291A51801R |  | DID normalisé ISO 14229 |
| F188 | 10 | 5/5 | source | vehicleManufacturerECUSoftwareNumber | 291D71598R |  | DID normalisé ISO 14229 |
| F18A | 10 | 5/5 | source | systemSupplierIdentifier (fournisseur) | Vitesco_ES |  | DID normalisé ISO 14229 |
| F18C | 20 | 5/5 | source | ECUSerialNumber |  |  | DID normalisé ISO 14229 ; numéro de série : ne pas le publier |
| F18E | 10 | 5/5 | source | vehicleManufacturerKitAssemblyPartNumber |  |  | DID normalisé ISO 14229 |
| F190 | 17 | 5/5 | source | VIN |  |  | DID normalisé ISO 14229 ; identifie la voiture : ne jamais publier son contenu |
| F191 | 10 | 5/5 | source | vehicleManufacturerECUHardwareNumber | 291A53019R |  | DID normalisé ISO 14229 |
| F194 | 10 | 5/5 | source | systemSupplierECUSoftwareNumber | E001 |  | DID normalisé ISO 14229 |
| F195 | 32 | 5/5 | source | systemSupplierECUSoftwareVersionNumber | 7500 |  | DID normalisé ISO 14229 |
| F196 | 10 | 5/5 | source | exhaustRegulationOrTypeApprovalNumber | HMLGT5462R |  | DID normalisé ISO 14229 |
| F197 | 32 | 5/5 | source | systemNameOrEngineType | DMCM-DriveMotorCtrl |  | DID normalisé ISO 14229 |
| F40D | 1 | 5/5 | mesuré | PID OBD $0D : Vitesse véhicule (km/h) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; km/h entiers ; suit la vitesse de roue (DA2D 224B00) et le PID $0D du Mode 01 sur deux relevés de route |
| F4A6 | 4 | 5/5 | mesuré | PID OBD $A6 : Odomètre (km, raw/10) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; égal à l'odomètre du superviseur (DADA 22F4A6) dans le balayage complet et dans un second sondage, plusieurs jours et trajets plus tard ; deux sondages seulement |
| F400 | 4 | 4/5 | source | PID OBD $00 : PIDs supportés 01-20 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F401 | 4 | 4/5 | source | PID OBD $01 : État des moniteurs depuis effacement des DTC |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; norme seule, non mesuré |
| F402 | 2 | 4/5 | source | PID OBD $02 : DTC ayant figé la trame |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; norme seule, non mesuré |
| F41C | 1 | 4/5 | source | PID OBD $1C : Norme OBD du véhicule |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; norme seule, non mesuré |
| F41F | 2 | 4/5 | source | PID OBD $1F : Temps depuis le démarrage (s) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; norme seule, non mesuré |
| F420 | 4 | 4/5 | source | PID OBD $20 : PIDs supportés 21-40 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F421 | 2 | 4/5 | source | PID OBD $21 : Distance parcourue MIL allumé (km) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; norme seule, non mesuré |
| F430 | 1 | 4/5 | source | PID OBD $30 : Cycles de chauffe depuis effacement DTC |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; norme seule, non mesuré |
| F431 | 2 | 4/5 | source | PID OBD $31 : Distance depuis effacement des DTC (km) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; norme seule, non mesuré |
| F440 | 4 | 4/5 | source | PID OBD $40 : PIDs supportés 41-60 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F441 | 4 | 4/5 | source | PID OBD $41 : État des moniteurs, cycle en cours |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; norme seule, non mesuré |
| F442 | 2 | 4/5 | source | PID OBD $42 : Tension du calculateur (V, raw/1000) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; valeur cohérente avec les autres calculateurs ; varie entre deux lectures ; norme seule, non mesuré |
| F449 | 1 | 4/5 | source | PID OBD $49 : Position pédale d'accélérateur D (%, raw/2.55) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; norme seule, non mesuré |
| F44A | 1 | 4/5 | source | PID OBD $4A : Position pédale d'accélérateur E (%, raw/2.55) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; norme seule, non mesuré |
| F44D | 2 | 4/5 | source | PID OBD $4D : Temps moteur tournant MIL allumé (min) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; norme seule, non mesuré |
| F44E | 2 | 4/5 | source | PID OBD $4E : Temps depuis effacement des DTC (min) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; norme seule, non mesuré |
| F460 | 4 | 4/5 | source | PID OBD $60 : PIDs supportés 61-80 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F480 | 4 | 4/5 | source | PID OBD $80 : PIDs supportés 81-A0 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F491 | 5 | 4/5 | source | PID OBD $91 : PID $91 (J1979DA, non décodé) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; norme seule, non mesuré |
| F4A0 | 4 | 4/5 | source | PID OBD $A0 : PIDs supportés A1-C0 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F4C0 | 4 | 4/5 | source | PID OBD $C0 : PIDs supportés C1-E0 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F800 | 4 | 4/5 | source | InfoType OBD $00 : InfoTypes supportés |  |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) |
| F802 | 18 | 4/5 | source | InfoType OBD $02 : VIN |  |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) ; identifie la voiture : ne jamais publier son contenu |
| F804 | 81 | 4/5 | source | InfoType OBD $04 : Identifiants de calibration (CALID) | 291D71598R |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) |
| F806 | 21 | 4/5 | source | InfoType OBD $06 : Numéros de vérification de calibration (CVN) |  |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) |
| F80A | 21 | 4/5 | source | InfoType OBD $0A : Nom du calculateur | DMCM-DriveMotorCtrl |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) |
| F80F | 18 | 4/5 | source | InfoType OBD $0F : Numéro d'homologation |  |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) ; nom donné par le manuel d'un simulateur OBD, non vérifié dans la norme elle-même |
| F880 | 4 | 4/5 | source | InfoType OBD $80 : InfoTypes supportés 81-A0 |  |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) ; annonce exactement les InfoTypes qui ont répondu (22F88D et 22F896) |

## Probables (40)

| DID | Octets | Indice | Preuve | Signification | Décodage | Exemple | Remarques |
|---|---|---|---|---|---|---|---|
| 015A | 4 | 4/5 | mesuré | Temps absolu depuis la 1re mise sous tension (min) | raw-0xFF800000 [min] |  | même DID sur le HEVC ; écart égal au temps écoulé entre les deux scans ; concorde avec 22015B, en secondes, et avec 22F0D3 ; toujours égal à l'horloge du superviseur (DADA 22F0D3) dans un second sondage, plusieurs jours plus tard ; deux sondages seulement |
| 015B | 4 | 4/5 | mesuré | Temps absolu depuis la 1re mise sous tension (s) | raw-0x80000000 [s] |  | même DID sur le HEVC ; écart égal au temps écoulé entre les deux scans ; concorde avec 22015A, en minutes ; toujours à deux minutes près environ de l'horloge du superviseur (DADA 22F0D3) dans un second sondage, plusieurs jours plus tard ; les valeurs lues sont toutes des multiples de 128 s ; deux sondages seulement |
| F010 | 16 | 4/5 | source | Fingerprint (empreinte de programmation) |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) ; peut contenir une partie d'un numéro de série : ne pas publier son contenu |
| F011 | 10 | 4/5 | source | IndexSrvData (nom de la base diag du calculateur) | RVITESPEB2 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F012 | 10 | 4/5 | source | Numéro de logiciel constructeur (Ref C) | 291D71598R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F0D0 | 3 | 4/5 | mesuré | Kilométrage véhicule (km) | raw [km] | 0x003039 -> 12345 km | égal à l'odomètre du superviseur (DADA 22F0D0) dans le balayage complet et dans un second sondage, plusieurs jours et trajets plus tard ; deux sondages seulement |
| F0D1 | 1 | 4/5 | source | Nombre de cycles (compteur lié aux défauts) |  |  | DID commun aux calculateurs Renault (nom CanZE Zoe Ph2) ; un compteur, pas une donnée d'identification ; source seule, non mesuré |
| F0D3 | 3 | 4/5 | mesuré | Temps absolu depuis la 1re mise sous tension (min) | raw [min] |  | même compteur que 22015A et que DADA 22F0D3 : les écarts entre leurs lectures dans le balayage complet sont les temps écoulés ; le nom « Display_Temperature », pris à un autre calculateur, est retiré ; toujours égal à l'horloge du superviseur (DADA 22F0D3) dans un second sondage, plusieurs jours plus tard ; deux sondages seulement |
| F1A0 | 1 | 4/5 | source | diagnosticVersion (version de diagnostic) | 20 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A1 | 10 | 4/5 | source | Référence pièce (variante Nissan) | 291A51801R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A2 | 10 | 4/5 | source | Référence du fichier de configuration |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| 7091 | 2 | 3/5 | mesuré | Tension haute tension vue par l'onduleur (V) | raw/10 [V] | 0x0E10 -> 360 V | reste un peu en dessous de la tension du pack à trois niveaux de charge éloignés, jusqu'à la batterie pleine ; quatre moments seulement ; 227092, 22E136 et 22E137 la suivent à un ou deux volts près |
| 7092 | 2 | 3/5 | mesuré | Tension haute tension, seconde mesure, côté non établi (V) | raw/10 [V] | 0x0E10 -> 360 V | proche de 227091 dans le balayage complet, à mi-charge, et batterie pleine ; deux sondages seulement |
| E136 | 4 | 3/5 | mesuré | Tension haute tension en flottant IEEE 754 sur 32 bits, côté non établi (V) | float32 gros-boutiste [V] |  | proche de 227091 et 227092 dans le balayage complet, à mi-charge, et batterie pleine ; varie entre deux lectures ; les flottants de ce calculateur sont tous dans le bloc E1xx, où 32 des 56 réponses de 4 octets se lisent ainsi ; deux sondages seulement |
| E137 | 4 | 3/5 | mesuré | Tension haute tension en flottant IEEE 754 sur 32 bits, seconde lecture, côté non établi (V) | float32 gros-boutiste [V] |  | proche de 22E136 dans le balayage complet, à mi-charge, et batterie pleine ; deux sondages seulement |
| F013 | 10 | 3/5 | source | Secondary Operational Reference |  |  | même DID nommé dans CanZE (ABS-VDC) |
| 0129 | 2 | 2/5 | hypothèse | Tension du réseau 12 V ? (V) | raw/100 [V] | 0x0546 -> 13.5 V | même DID sur le HEVC ; varie entre deux lectures ; les lectures « 12 V » de ce calculateur forment trois groupes dans le même balayage : points de mesure différents, ou grandeurs différentes ; jamais suivi en direct |
| 0159 | 2 | 2/5 | hypothèse | Tension du réseau 12 V, seconde mesure ? (V) | raw/100 [V] | 0x0546 -> 13.5 V | même DID sur le HEVC ; varie entre deux lectures ; même groupe que 220129 ; jamais suivi en direct |
| 7079 | 1 | 2/5 | hypothèse | Température électronique (°C) | raw-40 [°C] | 0x3C -> 20 °C | groupe 7079 à 7083, dans une plage de température plausible ; baisse de plusieurs degrés dans les minutes qui suivent l'arrêt, comme une température, vu une fois ; décalage de 40 non vérifié |
| 707E | 1 | 2/5 | hypothèse | Température électronique (°C) | raw-40 [°C] | 0x3C -> 20 °C | groupe 7079 à 7083 ; baisse de plusieurs degrés dans les minutes qui suivent l'arrêt, comme une température, vu une fois ; décalage de 40 non vérifié |
| 7082 | 1 | 2/5 | hypothèse | Température électronique (°C) | raw-40 [°C] | 0x3C -> 20 °C | groupe 7079 à 7083 ; baisse de plusieurs degrés dans les minutes qui suivent l'arrêt, comme une température, vu une fois ; décalage de 40 non vérifié |
| E166 | 2 | 2/5 | hypothèse | Tension du réseau 12 V ? (V) | raw/1000 [V] |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve ; varie entre deux lectures ; les lectures « 12 V » de ce calculateur forment trois groupes, voir 220129 ; jamais suivi en direct |
| E16E | 2 | 2/5 | hypothèse | Tension du réseau 12 V ? (V) | raw/1000 [V] |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve ; varie entre deux lectures ; les lectures « 12 V » de ce calculateur forment trois groupes, voir 220129 ; jamais suivi en direct |
| F0A5 | 1 | 2/5 | hypothèse | FOTA cancel counter |  |  | même DID nommé dans CanZE (LBC2) ; jamais suivi en direct : non vérifiable |
| F816 | 17 | 2/5 | source | InfoType OBD $16 (contenu non décodé) |  |  | plage F8xx miroir des InfoTypes OBD ; le superviseur tient un compteur des mises en route sous ce numéro (DADA 22F816), non contrôlé ici ; aucune source lue ne nomme cet InfoType |
| F88D | 16 | 2/5 | source | InfoType OBD $8D (contenu non décodé) |  |  | plage F8xx miroir des InfoTypes OBD ; aucune source lue ne nomme celui-ci |
| F896 | 8 | 2/5 | source | InfoType OBD $96 (contenu non décodé) |  |  | plage F8xx miroir des InfoTypes OBD ; le superviseur tient un compteur des mises en route sous ce numéro (DADA 22F896), non contrôlé ici ; aucune source lue ne nomme cet InfoType |
| FD45 | 2 | 2/5 | hypothèse | Tension du réseau 12 V ? (V) | raw/100 [V] |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve ; varie entre deux lectures ; les lectures « 12 V » de ce calculateur forment trois groupes, voir 220129 ; jamais suivi en direct |
| FD55 | 2 | 2/5 | hypothèse | Tension du réseau 12 V ? (V) | raw/1000 [V] |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve ; les lectures « 12 V » de ce calculateur forment trois groupes, voir 220129 ; jamais suivi en direct |
| FD76 | 2 | 2/5 | hypothèse | Tension du réseau 12 V ? (V) | raw/100 [V] |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve ; les lectures « 12 V » de ce calculateur forment trois groupes, voir 220129 ; jamais suivi en direct |
| FD7F | 2 | 2/5 | hypothèse | Tension du réseau 12 V ? (V) | raw/1000 [V] |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve ; les lectures « 12 V » de ce calculateur forment trois groupes, voir 220129 ; jamais suivi en direct |
| FDA1 | 2 | 2/5 | hypothèse | Tension du réseau 12 V ? (V) | raw/1000 [V] |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve ; varie entre deux lectures ; les lectures « 12 V » de ce calculateur forment trois groupes, voir 220129 ; jamais suivi en direct |
| FDA3 | 2 | 2/5 | hypothèse | Tension du réseau 12 V ? (V) | raw/100 [V] |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve ; les lectures « 12 V » de ce calculateur forment trois groupes, voir 220129 ; jamais suivi en direct |
| 7006 | 1 | 1/5 | hypothèse | Température (°C) | raw-40 [°C] |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve |
| 7010 | 1 | 1/5 | hypothèse | Température (°C) | raw-40 [°C] | 0x3C -> 20 °C | dans la plage des températures lues ailleurs ; après une charge, prise débranchée et contact coupé, lit plus froid que l'air extérieur ; pendant une charge alternative contact coupé, lisait encore exactement la même valeur que voiture prête, alors que les températures voisines avaient baissé : une valeur par défaut, ou pas une température |
| 7011 | 1 | 1/5 | hypothèse | Température (°C) | raw-40 [°C] | 0x3C -> 20 °C | dans la plage des températures lues ailleurs, sans autre preuve ; contact coupé, lit plus froid que l'air extérieur : une valeur par défaut, ou pas une température |
| 707A | 1 | 1/5 | hypothèse | Température électronique (°C) | raw-40 [°C] | 0x3C -> 20 °C | groupe 7079 à 7083 |
| 707F | 1 | 1/5 | hypothèse | Température électronique (°C) | raw-40 [°C] | 0x3C -> 20 °C | groupe 7079 à 7083 |
| 7083 | 1 | 1/5 | hypothèse | Température électronique (°C) | raw-40 [°C] | 0x3C -> 20 °C | groupe 7079 à 7083 |
| 7085 | 1 | 1/5 | hypothèse | Température (°C) | raw-40 [°C] |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve |

## Inconnus (450)

| DID | Octets | Remarques |
|---|---|---|
| 0116 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 017D | 4 | jamais suivi en direct |
| 01A2 | 4 | jamais suivi en direct |
| 01E3 | 10 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 01E4 | 40 | table ou structure ; jamais suivi en direct |
| 01E8 | 1 | jamais suivi en direct |
| 01E9 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 01F0 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 01F5 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 0239 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 026B | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 0295 | 1 | jamais suivi en direct |
| 029F | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 02D3 | 1 | jamais suivi en direct |
| 0355 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 037D | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 037E | 1 | jamais suivi en direct |
| 03F5 | 1 | jamais suivi en direct |
| 0445 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 0447 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 1002 | 1 | jamais suivi en direct |
| 1003 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 1004 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 1005 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 1006 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 1007 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 1008 | 1 | jamais suivi en direct |
| 1009 | 1 | ancienne lecture comme une température retirée : voiture froide et contact coupé, elle lit bien au-dessus de toutes les autres températures de ce calculateur |
| 100A | 1 | jamais suivi en direct |
| 11C8 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 11CD | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 11F4 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 314C | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 3481 | 2 | jamais suivi en direct |
| 7002 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7004 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7005 | 2 | jamais suivi en direct |
| 7007 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7008 | 1 | jamais suivi en direct |
| 7009 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 700A | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 700B | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 700C | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 700D | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 700E | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 700F | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7012 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7013 | 2 | jamais suivi en direct |
| 7015 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7016 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7017 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7018 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7019 | 1 | jamais suivi en direct |
| 701A | 1 | jamais suivi en direct |
| 701B | 1 | jamais suivi en direct |
| 701C | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 701D | 1 | jamais suivi en direct |
| 701E | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 701F | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7021 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7022 | 1 | jamais suivi en direct |
| 7023 | 1 | jamais suivi en direct |
| 7024 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7025 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7026 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7027 | 1 | jamais suivi en direct |
| 7028 | 1 | jamais suivi en direct |
| 7029 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 702A | 2 | varie entre deux lectures ; jamais suivi en direct |
| 702B | 2 | jamais suivi en direct |
| 702C | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 702D | 2 | varie entre deux lectures ; jamais suivi en direct |
| 702E | 2 | varie entre deux lectures ; jamais suivi en direct |
| 7031 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7032 | 2 | jamais suivi en direct |
| 7033 | 2 | jamais suivi en direct |
| 7034 | 2 | varie entre deux lectures ; jamais suivi en direct |
| 7036 | 2 | jamais suivi en direct |
| 7037 | 2 | jamais suivi en direct |
| 7038 | 4 | entier signé de 32 bits, oscille autour de zéro entre les deux lectures du balayage ; jamais suivi en direct |
| 7039 | 4 | entier signé de 32 bits, oscille autour de zéro entre les deux lectures du balayage ; jamais suivi en direct |
| 703A | 2 | varie entre deux lectures ; jamais suivi en direct |
| 703B | 2 | varie entre deux lectures ; jamais suivi en direct |
| 703C | 4 | entier signé de 32 bits, oscille autour de zéro entre les deux lectures du balayage ; jamais suivi en direct |
| 703D | 4 | entier signé de 32 bits, oscille autour de zéro entre les deux lectures du balayage ; jamais suivi en direct |
| 703E | 4 | entier signé de 32 bits, oscille autour de zéro entre les deux lectures du balayage ; jamais suivi en direct |
| 703F | 4 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7041 | 2 | jamais suivi en direct |
| 7042 | 4 | jamais suivi en direct |
| 7043 | 4 | jamais suivi en direct |
| 7044 | 2 | jamais suivi en direct |
| 7045 | 2 | jamais suivi en direct |
| 7046 | 4 | varie entre deux lectures ; jamais suivi en direct |
| 7047 | 4 | jamais suivi en direct |
| 7048 | 2 | jamais suivi en direct |
| 7049 | 4 | entier signé de 32 bits, oscille autour de zéro entre les deux lectures du balayage ; jamais suivi en direct |
| 7052 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7053 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7054 | 4 | entier signé de 32 bits, oscille autour de zéro entre les deux lectures du balayage ; jamais suivi en direct |
| 7055 | 2 | jamais suivi en direct |
| 7056 | 2 | jamais suivi en direct |
| 7057 | 2 | varie entre deux lectures ; jamais suivi en direct |
| 7058 | 1 | jamais suivi en direct |
| 7059 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 705A | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 705B | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 705C | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 705D | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 705E | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 705F | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7061 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7062 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7063 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7064 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7065 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7066 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7067 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7068 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7069 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 706C | 2 | jamais suivi en direct |
| 7071 | 2 | jamais suivi en direct |
| 7072 | 4 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7073 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7074 | 1 | jamais suivi en direct |
| 7075 | 1 | jamais suivi en direct |
| 7076 | 1 | jamais suivi en direct |
| 7078 | 2 | jamais suivi en direct |
| 707B | 1 | jamais suivi en direct |
| 707C | 1 | jamais suivi en direct |
| 707D | 1 | jamais suivi en direct |
| 7081 | 1 | jamais suivi en direct |
| 7084 | 1 | jamais suivi en direct |
| 7086 | 5 | jamais suivi en direct |
| 7087 | 4 | entier signé de 32 bits, oscille autour de zéro entre les deux lectures du balayage ; jamais suivi en direct |
| 7088 | 4 | entier signé de 32 bits, oscille autour de zéro entre les deux lectures du balayage ; jamais suivi en direct |
| 7089 | 4 | entier signé de 32 bits, oscille autour de zéro entre les deux lectures du balayage ; jamais suivi en direct |
| 708A | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 708B | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 708C | 2 | jamais suivi en direct |
| 708D | 2 | jamais suivi en direct |
| 708E | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 708F | 1 | jamais suivi en direct |
| 7090 | 1 | jamais suivi en direct |
| 7093 | 2 | jamais suivi en direct |
| 7094 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7095 | 2 | varie entre deux lectures ; jamais suivi en direct |
| 7096 | 4 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7097 | 4 | jamais suivi en direct |
| 7098 | 2 | jamais suivi en direct |
| 709C | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 70AA | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 70AB | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7110 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 7111 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| A0F1 | 280 | tout à 0xFF ; jamais suivi en direct |
| A0F2 | 280 | tout à 0xFF ; jamais suivi en direct |
| A0F3 | 280 | tout à 0xFF ; jamais suivi en direct |
| A0F4 | 280 | tout à 0xFF ; jamais suivi en direct |
| E005 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E006 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E007 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E008 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E015 | 36 | table ou structure ; jamais suivi en direct |
| E021 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E022 | 1 | jamais suivi en direct |
| E023 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E024 | 2 | jamais suivi en direct |
| E025 | 2 | varie entre deux lectures ; jamais suivi en direct |
| E026 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E027 | 2 | jamais suivi en direct |
| E028 | 2 | varie entre deux lectures ; jamais suivi en direct |
| E029 | 2 | varie entre deux lectures ; jamais suivi en direct |
| E02A | 2 | varie entre deux lectures ; jamais suivi en direct |
| E02B | 2 | varie entre deux lectures ; jamais suivi en direct |
| E02C | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E02D | 2 | varie entre deux lectures ; jamais suivi en direct |
| E02E | 2 | jamais suivi en direct |
| E02F | 2 | jamais suivi en direct |
| E030 | 2 | jamais suivi en direct |
| E031 | 2 | jamais suivi en direct |
| E032 | 2 | jamais suivi en direct |
| E033 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E034 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E035 | 2 | jamais suivi en direct |
| E036 | 2 | varie entre deux lectures ; jamais suivi en direct |
| E037 | 2 | varie entre deux lectures ; jamais suivi en direct |
| E038 | 2 | varie entre deux lectures ; jamais suivi en direct |
| E039 | 2 | jamais suivi en direct |
| E03A | 2 | jamais suivi en direct |
| E03B | 2 | varie entre deux lectures ; jamais suivi en direct |
| E070 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E073 | 4 | jamais suivi en direct |
| E101 | 1 | jamais suivi en direct |
| E102 | 4 | varie entre deux lectures ; jamais suivi en direct |
| E103 | 4 | varie entre deux lectures ; jamais suivi en direct |
| E104 | 4 | jamais suivi en direct |
| E105 | 4 | varie entre deux lectures ; jamais suivi en direct |
| E106 | 4 | varie entre deux lectures ; jamais suivi en direct |
| E107 | 4 | varie entre deux lectures ; jamais suivi en direct |
| E108 | 4 | varie entre deux lectures ; jamais suivi en direct |
| E109 | 4 | varie entre deux lectures ; jamais suivi en direct |
| E10A | 4 | varie entre deux lectures ; jamais suivi en direct |
| E10B | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E10C | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E10D | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E10E | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E10F | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E110 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E111 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E112 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E113 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E114 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E115 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E116 | 2 | varie entre deux lectures ; jamais suivi en direct |
| E117 | 2 | varie entre deux lectures ; jamais suivi en direct |
| E118 | 2 | varie entre deux lectures ; jamais suivi en direct |
| E119 | 2 | varie entre deux lectures ; jamais suivi en direct |
| E11A | 4 | varie entre deux lectures ; jamais suivi en direct |
| E11B | 2 | varie entre deux lectures ; jamais suivi en direct |
| E11C | 4 | varie entre deux lectures ; jamais suivi en direct |
| E11D | 4 | varie entre deux lectures ; jamais suivi en direct |
| E11E | 4 | varie entre deux lectures ; jamais suivi en direct |
| E11F | 2 | jamais suivi en direct |
| E121 | 2 | jamais suivi en direct |
| E122 | 2 | jamais suivi en direct |
| E123 | 2 | jamais suivi en direct |
| E124 | 2 | varie entre deux lectures ; jamais suivi en direct |
| E125 | 4 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E126 | 4 | jamais suivi en direct |
| E127 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E128 | 1 | jamais suivi en direct |
| E129 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E12A | 1 | jamais suivi en direct |
| E12B | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E12C | 1 | jamais suivi en direct |
| E12D | 1 | jamais suivi en direct |
| E12E | 1 | jamais suivi en direct |
| E12F | 1 | jamais suivi en direct |
| E130 | 1 | jamais suivi en direct |
| E131 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E132 | 1 | jamais suivi en direct |
| E133 | 1 | jamais suivi en direct |
| E134 | 4 | varie entre deux lectures ; jamais suivi en direct |
| E135 | 4 | varie entre deux lectures ; jamais suivi en direct |
| E138 | 4 | varie entre deux lectures ; jamais suivi en direct |
| E139 | 4 | jamais suivi en direct |
| E13A | 4 | varie entre deux lectures ; jamais suivi en direct |
| E13B | 4 | varie entre deux lectures ; jamais suivi en direct |
| E13C | 2 | jamais suivi en direct |
| E13D | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E13E | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E13F | 2 | varie entre deux lectures ; jamais suivi en direct |
| E141 | 2 | varie entre deux lectures ; jamais suivi en direct |
| E142 | 2 | varie entre deux lectures ; jamais suivi en direct |
| E143 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E144 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E145 | 2 | jamais suivi en direct |
| E146 | 4 | varie entre deux lectures ; jamais suivi en direct |
| E147 | 4 | varie entre deux lectures ; jamais suivi en direct |
| E148 | 4 | varie entre deux lectures ; jamais suivi en direct |
| E149 | 4 | varie entre deux lectures ; jamais suivi en direct |
| E14A | 4 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E14B | 1 | jamais suivi en direct |
| E14C | 4 | varie entre deux lectures ; jamais suivi en direct |
| E14D | 4 | varie entre deux lectures ; jamais suivi en direct |
| E14E | 4 | varie entre deux lectures ; jamais suivi en direct |
| E14F | 4 | varie entre deux lectures ; jamais suivi en direct |
| E150 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E151 | 2 | varie entre deux lectures ; jamais suivi en direct |
| E152 | 2 | varie entre deux lectures ; jamais suivi en direct |
| E153 | 2 | jamais suivi en direct |
| E154 | 2 | jamais suivi en direct |
| E155 | 2 | jamais suivi en direct |
| E156 | 2 | jamais suivi en direct |
| E157 | 2 | jamais suivi en direct |
| E158 | 2 | jamais suivi en direct |
| E159 | 2 | jamais suivi en direct |
| E15A | 2 | jamais suivi en direct |
| E15B | 2 | jamais suivi en direct |
| E15C | 2 | jamais suivi en direct |
| E15D | 2 | jamais suivi en direct |
| E15E | 2 | jamais suivi en direct |
| E15F | 2 | jamais suivi en direct |
| E161 | 2 | jamais suivi en direct |
| E162 | 2 | varie entre deux lectures ; jamais suivi en direct |
| E163 | 2 | varie entre deux lectures ; jamais suivi en direct |
| E164 | 2 | varie entre deux lectures ; jamais suivi en direct |
| E165 | 4 | jamais suivi en direct |
| E167 | 2 | varie entre deux lectures ; jamais suivi en direct |
| E168 | 2 | varie entre deux lectures ; jamais suivi en direct |
| E169 | 2 | varie entre deux lectures ; jamais suivi en direct |
| E16A | 2 | jamais suivi en direct |
| E16B | 2 | varie entre deux lectures ; jamais suivi en direct |
| E16C | 2 | varie entre deux lectures ; jamais suivi en direct |
| E16D | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E16F | 4 | jamais suivi en direct |
| E170 | 4 | varie entre deux lectures ; jamais suivi en direct |
| E171 | 4 | varie entre deux lectures ; jamais suivi en direct |
| E172 | 1 | jamais suivi en direct |
| E173 | 1 | jamais suivi en direct |
| E174 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E175 | 1 | jamais suivi en direct |
| E176 | 1 | jamais suivi en direct |
| E177 | 2 | varie entre deux lectures ; jamais suivi en direct |
| E178 | 2 | varie entre deux lectures ; jamais suivi en direct |
| E179 | 2 | varie entre deux lectures ; jamais suivi en direct |
| E17A | 2 | jamais suivi en direct |
| E17B | 1 | jamais suivi en direct |
| E17C | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E17D | 4 | varie entre deux lectures ; jamais suivi en direct |
| E17E | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E17F | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E181 | 8 | jamais suivi en direct |
| E182 | 4 | varie entre deux lectures ; jamais suivi en direct |
| E183 | 4 | varie entre deux lectures ; jamais suivi en direct |
| E184 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E185 | 4 | varie entre deux lectures ; jamais suivi en direct |
| E186 | 4 | varie entre deux lectures ; jamais suivi en direct |
| E187 | 4 | varie entre deux lectures ; jamais suivi en direct |
| E188 | 4 | varie entre deux lectures ; jamais suivi en direct |
| E189 | 4 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E18A | 4 | jamais suivi en direct |
| E18B | 4 | jamais suivi en direct |
| E18C | 4 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E18D | 4 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E18E | 4 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E18F | 4 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E190 | 4 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E191 | 4 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E192 | 4 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E193 | 4 | varie entre deux lectures ; jamais suivi en direct |
| E194 | 4 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E195 | 4 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| E196 | 8 | jamais suivi en direct |
| EBF9 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| EBFA | 1 | jamais suivi en direct |
| EBFB | 4 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| EBFC | 4 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| EBFD | 4 | varie entre deux lectures ; jamais suivi en direct |
| EBFE | 2300 | tronquée au balayage : seuls ses 3 premiers octets ont été lus |
| EBFF | 1 | jamais suivi en direct |
| F062 | 1 | tout à 0xFF ; jamais suivi en direct |
| F075 | 20 | texte constant du modèle, « INV-ECHO » ; jamais suivi en direct |
| F0AB | 6 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD01 | 256 | table ou structure ; jamais suivi en direct |
| FD02 | 256 | table ou structure ; jamais suivi en direct |
| FD06 | 2 | jamais suivi en direct |
| FD07 | 2 | jamais suivi en direct |
| FD08 | 2 | jamais suivi en direct |
| FD09 | 2 | jamais suivi en direct |
| FD0A | 20 | chaîne ASCII ; jamais suivi en direct |
| FD0D | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD0E | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD0F | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD10 | 2 | jamais suivi en direct |
| FD16 | 2 | jamais suivi en direct |
| FD17 | 2 | varie entre deux lectures ; jamais suivi en direct |
| FD18 | 2 | varie entre deux lectures ; jamais suivi en direct |
| FD19 | 2 | varie entre deux lectures ; jamais suivi en direct |
| FD1A | 2 | jamais suivi en direct |
| FD1C | 2 | varie entre deux lectures ; jamais suivi en direct |
| FD1E | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD1F | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD21 | 2 | ancienne lecture comme la charge utilisateur retirée : batterie pleine, elle lit bien au-dessus de 100 % ; varie entre deux lectures |
| FD22 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD23 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD24 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD25 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD26 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD27 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD28 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD29 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD2A | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD2B | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD2C | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD2D | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD2E | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD2F | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD30 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD31 | 1 | jamais suivi en direct |
| FD32 | 1 | jamais suivi en direct |
| FD33 | 2 | jamais suivi en direct |
| FD34 | 2 | varie entre deux lectures ; jamais suivi en direct |
| FD35 | 2 | varie entre deux lectures ; jamais suivi en direct |
| FD3A | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD3D | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD40 | 2 | varie entre deux lectures ; jamais suivi en direct |
| FD43 | 1 | jamais suivi en direct |
| FD47 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD4A | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD4D | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD51 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD52 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD58 | 2 | jamais suivi en direct |
| FD5F | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD60 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD61 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD65 | 2 | jamais suivi en direct |
| FD66 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD67 | 52 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD68 | 848 | tronquée au balayage : début et fin lus, milieu manquant ; un en-tête, puis des zéros : non décodé |
| FD69 | 10 | table ou structure ; jamais suivi en direct |
| FD6A | 2 | varie entre deux lectures ; jamais suivi en direct |
| FD6B | 2 | varie entre deux lectures ; jamais suivi en direct |
| FD6C | 2 | jamais suivi en direct |
| FD6D | 2 | varie entre deux lectures ; jamais suivi en direct |
| FD6E | 2 | varie entre deux lectures ; jamais suivi en direct |
| FD6F | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD70 | 2 | varie entre deux lectures ; jamais suivi en direct |
| FD71 | 2 | jamais suivi en direct |
| FD73 | 2 | jamais suivi en direct |
| FD74 | 2 | jamais suivi en direct |
| FD77 | 2 | jamais suivi en direct |
| FD78 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD79 | 4 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD7A | 4 | jamais suivi en direct |
| FD7B | 4 | jamais suivi en direct |
| FD7C | 4 | jamais suivi en direct |
| FD7D | 4 | jamais suivi en direct |
| FD7E | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD80 | 4 | ancienne lecture comme un masque des DIDs supportés retirée : il n'annonce pas les DIDs qui ont répondu ; jamais suivi en direct |
| FD81 | 4 | jamais suivi en direct |
| FD82 | 4 | jamais suivi en direct |
| FD83 | 4 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD88 | 2 | jamais suivi en direct |
| FD8A | 1 | jamais suivi en direct |
| FD8C | 2 | varie entre deux lectures ; jamais suivi en direct |
| FD8D | 2 | varie entre deux lectures ; jamais suivi en direct |
| FD8E | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD8F | 4 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD90 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD91 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD92 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FD94 | 2 | jamais suivi en direct |
| FD95 | 1 | jamais suivi en direct |
| FD96 | 2 | jamais suivi en direct |
| FD97 | 2 | jamais suivi en direct |
| FDA0 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FDA2 | 2 | varie entre deux lectures ; jamais suivi en direct |
| FDA4 | 2 | jamais suivi en direct |
| FDA5 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FDA6 | 2 | varie entre deux lectures ; jamais suivi en direct |
| FDA7 | 2 | jamais suivi en direct |
| FDF3 | 2 | jamais suivi en direct |
| FDF4 | 2 | varie entre deux lectures ; jamais suivi en direct |
| FDF5 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FDF6 | 2 | varie entre deux lectures ; jamais suivi en direct |
| FDF7 | 1 | jamais suivi en direct |
| FDF8 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| FDF9 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
