# ECU 0xDF : Onduleur de traction (Vitesco)

Requête `18DADFF1`, réponse `18DAF1DF`, service UDS `22`. Nom réseau (`F011`) : `RVITESPEB2`.

663 DIDs répondent : 170 identifiés, 44 probables, 449 inconnus.

Généré depuis [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) par `tools/build_sheets.py`. Ne pas modifier à la main. Aucune valeur relevée sur la voiture n'est publiée : la colonne *Exemple* contient des valeurs brutes inventées, qui illustrent seulement la formule.

Version anglaise : [ecu-df-inverter.md](../../en/pids/ecu-df-inverter.md)

## Identifiés (170)

| DID | Octets | Indice | Signification | Décodage | Exemple | Preuves et remarques |
|---|---|---|---|---|---|---|
| 0100 | 4 | 5/5 | Masque des DIDs supportés 0101 à 0120 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0120 | 4 | 5/5 | Masque des DIDs supportés 0121 à 0140 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0140 | 4 | 5/5 | Masque des DIDs supportés 0141 à 0160 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0160 | 4 | 5/5 | Masque des DIDs supportés 0161 à 0180 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0180 | 4 | 5/5 | Masque des DIDs supportés 0181 à 01A0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 01A0 | 4 | 5/5 | Masque des DIDs supportés 01A1 à 01C0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 01C0 | 4 | 5/5 | Masque des DIDs supportés 01C1 à 01E0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 01E0 | 4 | 5/5 | Masque des DIDs supportés 01E1 à 0200 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0200 | 4 | 5/5 | Masque des DIDs supportés 0201 à 0220 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0220 | 4 | 5/5 | Masque des DIDs supportés 0221 à 0240 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0240 | 4 | 5/5 | Masque des DIDs supportés 0241 à 0260 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0260 | 4 | 5/5 | Masque des DIDs supportés 0261 à 0280 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0280 | 4 | 5/5 | Masque des DIDs supportés 0281 à 02A0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 02A0 | 4 | 5/5 | Masque des DIDs supportés 02A1 à 02C0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 02C0 | 4 | 5/5 | Masque des DIDs supportés 02C1 à 02E0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 02E0 | 4 | 5/5 | Masque des DIDs supportés 02E1 à 0300 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0300 | 4 | 5/5 | Masque des DIDs supportés 0301 à 0320 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0320 | 4 | 5/5 | Masque des DIDs supportés 0321 à 0340 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0340 | 4 | 5/5 | Masque des DIDs supportés 0341 à 0360 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0360 | 4 | 5/5 | Masque des DIDs supportés 0361 à 0380 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0380 | 4 | 5/5 | Masque des DIDs supportés 0381 à 03A0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 03A0 | 4 | 5/5 | Masque des DIDs supportés 03A1 à 03C0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 03C0 | 4 | 5/5 | Masque des DIDs supportés 03C1 à 03E0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 03E0 | 4 | 5/5 | Masque des DIDs supportés 03E1 à 0400 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0400 | 4 | 5/5 | Masque des DIDs supportés 0401 à 0420 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0420 | 4 | 5/5 | Masque des DIDs supportés 0421 à 0440 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 0440 | 4 | 5/5 | Masque des DIDs supportés 0441 à 0460 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 1000 | 4 | 5/5 | Masque des DIDs supportés 1001 à 1020 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 1020 | 4 | 5/5 | Masque des DIDs supportés 1021 à 1040 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 1040 | 4 | 5/5 | Masque des DIDs supportés 1041 à 1060 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 1060 | 4 | 5/5 | Masque des DIDs supportés 1061 à 1080 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 1080 | 4 | 5/5 | Masque des DIDs supportés 1081 à 10A0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 10A0 | 4 | 5/5 | Masque des DIDs supportés 10A1 à 10C0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 10C0 | 4 | 5/5 | Masque des DIDs supportés 10C1 à 10E0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 10E0 | 4 | 5/5 | Masque des DIDs supportés 10E1 à 1100 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 1100 | 4 | 5/5 | Masque des DIDs supportés 1101 à 1120 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 1120 | 4 | 5/5 | Masque des DIDs supportés 1121 à 1140 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 1140 | 4 | 5/5 | Masque des DIDs supportés 1141 à 1160 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 1160 | 4 | 5/5 | Masque des DIDs supportés 1161 à 1180 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 1180 | 4 | 5/5 | Masque des DIDs supportés 1181 à 11A0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 11A0 | 4 | 5/5 | Masque des DIDs supportés 11A1 à 11C0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 11C0 | 4 | 5/5 | Masque des DIDs supportés 11C1 à 11E0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 11E0 | 4 | 5/5 | Masque des DIDs supportés 11E1 à 1200 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 1200 | 4 | 5/5 | Masque des DIDs supportés 1201 à 1220 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 1220 | 4 | 5/5 | Masque des DIDs supportés 1221 à 1240 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 2000 | 4 | 5/5 | Masque des DIDs supportés 2001 à 2020 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 2020 | 4 | 5/5 | Masque des DIDs supportés 2021 à 2040 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 2040 | 4 | 5/5 | Masque des DIDs supportés 2041 à 2060 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 2060 | 4 | 5/5 | Masque des DIDs supportés 2061 à 2080 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 2080 | 4 | 5/5 | Masque des DIDs supportés 2081 à 20A0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 20A0 | 4 | 5/5 | Masque des DIDs supportés 20A1 à 20C0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 20C0 | 4 | 5/5 | Masque des DIDs supportés 20C1 à 20E0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 20E0 | 4 | 5/5 | Masque des DIDs supportés 20E1 à 2100 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 2100 | 4 | 5/5 | Masque des DIDs supportés 2101 à 2120 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 2120 | 4 | 5/5 | Masque des DIDs supportés 2121 à 2140 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 2140 | 4 | 5/5 | Masque des DIDs supportés 2141 à 2160 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 2160 | 4 | 5/5 | Masque des DIDs supportés 2161 à 2180 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 3000 | 4 | 5/5 | Masque des DIDs supportés 3001 à 3020 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 3020 | 4 | 5/5 | Masque des DIDs supportés 3021 à 3040 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 3040 | 4 | 5/5 | Masque des DIDs supportés 3041 à 3060 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 3060 | 4 | 5/5 | Masque des DIDs supportés 3061 à 3080 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 3080 | 4 | 5/5 | Masque des DIDs supportés 3081 à 30A0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 30A0 | 4 | 5/5 | Masque des DIDs supportés 30A1 à 30C0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 30C0 | 4 | 5/5 | Masque des DIDs supportés 30C1 à 30E0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 30E0 | 4 | 5/5 | Masque des DIDs supportés 30E1 à 3100 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 3100 | 4 | 5/5 | Masque des DIDs supportés 3101 à 3120 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 3120 | 4 | 5/5 | Masque des DIDs supportés 3121 à 3140 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 3140 | 4 | 5/5 | Masque des DIDs supportés 3141 à 3160 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 3160 | 4 | 5/5 | Masque des DIDs supportés 3161 à 3180 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 3180 | 4 | 5/5 | Masque des DIDs supportés 3181 à 31A0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 31A0 | 4 | 5/5 | Masque des DIDs supportés 31A1 à 31C0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 31C0 | 4 | 5/5 | Masque des DIDs supportés 31C1 à 31E0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 31E0 | 4 | 5/5 | Masque des DIDs supportés 31E1 à 3200 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 3480 | 4 | 5/5 | Masque des DIDs supportés 3481 à 34A0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 4000 | 4 | 5/5 | Masque des DIDs supportés 4001 à 4020 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 4020 | 4 | 5/5 | Masque des DIDs supportés 4021 à 4040 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 4040 | 4 | 5/5 | Masque des DIDs supportés 4041 à 4060 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 4060 | 4 | 5/5 | Masque des DIDs supportés 4061 à 4080 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 4080 | 4 | 5/5 | Masque des DIDs supportés 4081 à 40A0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 40A0 | 4 | 5/5 | Masque des DIDs supportés 40A1 à 40C0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 40C0 | 4 | 5/5 | Masque des DIDs supportés 40C1 à 40E0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 40E0 | 4 | 5/5 | Masque des DIDs supportés 40E1 à 4100 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 4100 | 4 | 5/5 | Masque des DIDs supportés 4101 à 4120 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 4120 | 4 | 5/5 | Masque des DIDs supportés 4121 à 4140 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 4140 | 4 | 5/5 | Masque des DIDs supportés 4141 à 4160 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 4160 | 4 | 5/5 | Masque des DIDs supportés 4161 à 4180 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 4180 | 4 | 5/5 | Masque des DIDs supportés 4181 à 41A0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 41A0 | 4 | 5/5 | Masque des DIDs supportés 41A1 à 41C0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 41C0 | 4 | 5/5 | Masque des DIDs supportés 41C1 à 41E0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 41E0 | 4 | 5/5 | Masque des DIDs supportés 41E1 à 4200 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 4200 | 4 | 5/5 | Masque des DIDs supportés 4201 à 4220 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 5000 | 4 | 5/5 | Masque des DIDs supportés 5001 à 5020 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 5020 | 4 | 5/5 | Masque des DIDs supportés 5021 à 5040 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 6000 | 4 | 5/5 | Masque des DIDs supportés 6001 à 6020 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 6020 | 4 | 5/5 | Masque des DIDs supportés 6021 à 6040 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 6040 | 4 | 5/5 | Masque des DIDs supportés 6041 à 6060 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 6060 | 4 | 5/5 | Masque des DIDs supportés 6061 à 6080 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 6080 | 4 | 5/5 | Masque des DIDs supportés 6081 à 60A0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 7000 | 4 | 5/5 | Masque des DIDs supportés 7001 à 7020 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 7020 | 4 | 5/5 | Masque des DIDs supportés 7021 à 7040 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 7040 | 4 | 5/5 | Masque des DIDs supportés 7041 à 7060 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 7060 | 4 | 5/5 | Masque des DIDs supportés 7061 à 7080 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 7080 | 4 | 5/5 | Masque des DIDs supportés 7081 à 70A0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 7100 | 4 | 5/5 | Masque des DIDs supportés 7101 à 7120 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 8000 | 4 | 5/5 | Masque des DIDs supportés 8001 à 8020 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 8020 | 4 | 5/5 | Masque des DIDs supportés 8021 à 8040 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 8040 | 4 | 5/5 | Masque des DIDs supportés 8041 à 8060 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 8060 | 4 | 5/5 | Masque des DIDs supportés 8061 à 8080 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 8080 | 4 | 5/5 | Masque des DIDs supportés 8081 à 80A0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 80A0 | 4 | 5/5 | Masque des DIDs supportés 80A1 à 80C0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 80C0 | 4 | 5/5 | Masque des DIDs supportés 80C1 à 80E0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 80E0 | 4 | 5/5 | Masque des DIDs supportés 80E1 à 8100 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 8100 | 4 | 5/5 | Masque des DIDs supportés 8101 à 8120 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 8120 | 4 | 5/5 | Masque des DIDs supportés 8121 à 8140 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 8140 | 4 | 5/5 | Masque des DIDs supportés 8141 à 8160 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| 8160 | 4 | 5/5 | Masque des DIDs supportés 8161 à 8180 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| A0E0 | 4 | 5/5 | Masque des DIDs supportés A0E1 à A100 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| A100 | 4 | 5/5 | Masque des DIDs supportés A101 à A120 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| E000 | 4 | 5/5 | Masque des DIDs supportés E001 à E020 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| E100 | 4 | 5/5 | Masque des DIDs supportés E101 à E120 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| E120 | 4 | 5/5 | Masque des DIDs supportés E121 à E140 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| E140 | 4 | 5/5 | Masque des DIDs supportés E141 à E160 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| E160 | 4 | 5/5 | Masque des DIDs supportés E161 à E180 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| E180 | 4 | 5/5 | Masque des DIDs supportés E181 à E1A0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| EB00 | 4 | 5/5 | Masque des DIDs supportés EB01 à EB20 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| EBE0 | 4 | 5/5 | Masque des DIDs supportés EBE1 à EC00 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| F180 | 32 | 5/5 | bootSoftwareIdentification | .VitescoBoot-FS_REH00_0L0_725 |  | DID normalisé ISO 14229 |
| F182 | 10 | 5/5 | applicationDataIdentification |  |  | DID normalisé ISO 14229 |
| F186 | 1 | 5/5 | activeDiagnosticSession |  |  | DID normalisé ISO 14229 |
| F187 | 10 | 5/5 | vehicleManufacturerSparePartNumber (référence pièce) | 291A51801R |  | DID normalisé ISO 14229 |
| F188 | 10 | 5/5 | vehicleManufacturerECUSoftwareNumber | 291D71598R |  | DID normalisé ISO 14229 |
| F18A | 10 | 5/5 | systemSupplierIdentifier (fournisseur) | Vitesco_ES |  | DID normalisé ISO 14229 |
| F18C | 20 | 5/5 | ECUSerialNumber |  |  | DID normalisé ISO 14229 |
| F18E | 10 | 5/5 | vehicleManufacturerKitAssemblyPartNumber |  |  | DID normalisé ISO 14229 |
| F190 | 17 | 5/5 | VIN |  |  | DID normalisé ISO 14229 |
| F191 | 10 | 5/5 | vehicleManufacturerECUHardwareNumber | 291A53019R |  | DID normalisé ISO 14229 |
| F194 | 10 | 5/5 | systemSupplierECUSoftwareNumber | E001 |  | DID normalisé ISO 14229 |
| F195 | 32 | 5/5 | systemSupplierECUSoftwareVersionNumber | 7500 |  | DID normalisé ISO 14229 |
| F196 | 10 | 5/5 | exhaustRegulationOrTypeApprovalNumber | HMLGT5462R |  | DID normalisé ISO 14229 |
| F197 | 32 | 5/5 | systemNameOrEngineType | DMCM-DriveMotorCtrl |  | DID normalisé ISO 14229 |
| F40D | 1 | 5/5 | PID OBD $0D : Vitesse véhicule (km/h) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; valeur cohérente avec les autres calculateurs |
| F442 | 2 | 5/5 | PID OBD $42 : Tension du calculateur (V, raw/1000) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; valeur cohérente avec les autres calculateurs ; varie entre deux lectures |
| F4A6 | 4 | 5/5 | PID OBD $A6 : Odomètre (km, raw/10) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 ; valeur cohérente avec les autres calculateurs |
| FD80 | 4 | 5/5 | Masque des DIDs supportés FD81 à FDA0 |  |  | vérifié : les 135 masques de ce calculateur annoncent exactement les DIDs qui ont répondu |
| F400 | 4 | 4/5 | PID OBD $00 : PIDs supportés 01-20 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F401 | 4 | 4/5 | PID OBD $01 : État des moniteurs depuis effacement des DTC |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F402 | 2 | 4/5 | PID OBD $02 : DTC ayant figé la trame |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F41C | 1 | 4/5 | PID OBD $1C : Norme OBD du véhicule |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F41F | 2 | 4/5 | PID OBD $1F : Temps depuis le démarrage (s) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F420 | 4 | 4/5 | PID OBD $20 : PIDs supportés 21-40 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F421 | 2 | 4/5 | PID OBD $21 : Distance parcourue MIL allumé (km) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F430 | 1 | 4/5 | PID OBD $30 : Cycles de chauffe depuis effacement DTC |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F431 | 2 | 4/5 | PID OBD $31 : Distance depuis effacement des DTC (km) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F440 | 4 | 4/5 | PID OBD $40 : PIDs supportés 41-60 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F441 | 4 | 4/5 | PID OBD $41 : État des moniteurs, cycle en cours |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F449 | 1 | 4/5 | PID OBD $49 : Position pédale d'accélérateur D (%, raw/2.55) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F44A | 1 | 4/5 | PID OBD $4A : Position pédale d'accélérateur E (%, raw/2.55) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F44D | 2 | 4/5 | PID OBD $4D : Temps moteur tournant MIL allumé (min) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F44E | 2 | 4/5 | PID OBD $4E : Temps depuis effacement des DTC (min) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F460 | 4 | 4/5 | PID OBD $60 : PIDs supportés 61-80 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F480 | 4 | 4/5 | PID OBD $80 : PIDs supportés 81-A0 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F491 | 5 | 4/5 | PID OBD $91 : PID $91 (J1979DA, non décodé) |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F4A0 | 4 | 4/5 | PID OBD $A0 : PIDs supportés A1-C0 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F4C0 | 4 | 4/5 | PID OBD $C0 : PIDs supportés C1-E0 |  |  | miroir UDS (22 F4xx) des PIDs SAE J1979 |
| F800 | 4 | 4/5 | InfoType OBD $00 : InfoTypes supportés |  |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) |
| F802 | 18 | 4/5 | InfoType OBD $02 : VIN |  |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) |
| F804 | 81 | 4/5 | InfoType OBD $04 : Identifiants de calibration (CALID) | 291D71598R |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) |
| F806 | 21 | 4/5 | InfoType OBD $06 : Numéros de vérification de calibration (CVN) |  |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) |
| F80A | 21 | 4/5 | InfoType OBD $0A : Nom du calculateur | DMCM-DriveMotorCtrl |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) |
| F80F | 18 | 4/5 | InfoType OBD $0F : Numéro d'homologation |  |  | miroir UDS (22 F8xx) des InfoTypes SAE J1979 (service 09) |

## Probables (44)

| DID | Octets | Indice | Signification | Décodage | Exemple | Preuves et remarques |
|---|---|---|---|---|---|---|
| 015A | 4 | 4/5 | Temps absolu depuis la 1re mise sous tension (min) | raw-0xFF800000 [min] |  | même DID sur le HEVC ; écart égal au temps écoulé entre les deux scans |
| 015B | 4 | 4/5 | Temps absolu depuis la 1re mise sous tension (s) | raw-0x80000000 [s] |  | même DID sur le HEVC ; écart égal au temps écoulé entre les deux scans |
| F010 | 16 | 4/5 | Fingerprint (empreinte de programmation) |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F011 | 10 | 4/5 | IndexSrvData (nom de la base diag du calculateur) | RVITESPEB2 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F012 | 10 | 4/5 | Numéro de logiciel constructeur (Ref C) | 291D71598R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F0D0 | 3 | 4/5 | Kilométrage véhicule (km) | raw [km] | 0x003039 -> 12345 km | égal à l'odomètre |
| F0D1 | 1 | 4/5 | Nombre de cycles (compteur lié aux défauts) |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A0 | 1 | 4/5 | diagnosticVersion (version de diagnostic) | 20 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A1 | 10 | 4/5 | Référence pièce (variante Nissan) | 291A51801R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A2 | 10 | 4/5 | Référence du fichier de configuration |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| 0129 | 2 | 3/5 | Tension réseau 12 V (V) | raw/100 [V] | 0x0546 -> 13.5 V | même DID sur le HEVC ; varie entre deux lectures |
| 0159 | 2 | 3/5 | Tension réseau 12 V, 2e mesure (V) | raw/100 [V] | 0x0546 -> 13.5 V | même DID sur le HEVC ; varie entre deux lectures |
| 7091 | 2 | 3/5 | Tension HT côté onduleur (V) | raw/10 [V] | 0x0E10 -> 360 V | à environ 1 V de la tension du pack lue sur le BMS |
| E136 | 4 | 3/5 | Tension HT en flottant IEEE 754 sur 32 bits (V) ? | float32 gros-boutiste [V] |  | décodée en flottant, égale à la tension HT lue ailleurs au même moment ; à vérifier en roulage ; les autres DIDs de 4 octets de la plage E1xx sont peut-être aussi des flottants |
| E137 | 4 | 3/5 | Tension HT en flottant IEEE 754 sur 32 bits (V) ? | float32 gros-boutiste [V] |  | décodée en flottant, égale à la tension HT lue ailleurs au même moment ; à vérifier en roulage |
| F000 | 4 | 3/5 | DIDs supported in range [$F001 - $F020] |  |  | même DID nommé dans CanZE (EVC-HCM-VCM) |
| F013 | 10 | 3/5 | Secondary Operational Reference |  |  | même DID nommé dans CanZE (ABS-VDC) |
| F0A5 | 1 | 3/5 | FOTA cancel counter |  |  | même DID nommé dans CanZE (LBC2) |
| F0D3 | 3 | 3/5 | Display_Temperature |  |  | même DID nommé dans CanZE (MIU) |
| F816 | 17 | 3/5 | InfoType OBD $16 (compteurs d'usage SAE J1979-2, non décodé) |  |  | plage F8xx = miroir des InfoTypes OBD |
| F880 | 4 | 3/5 | InfoType OBD $80 (compteurs d'usage SAE J1979-2, non décodé) |  |  | plage F8xx = miroir des InfoTypes OBD |
| F88D | 16 | 3/5 | InfoType OBD $8D (compteurs d'usage SAE J1979-2, non décodé) |  |  | plage F8xx = miroir des InfoTypes OBD |
| F896 | 8 | 3/5 | InfoType OBD $96 (compteurs d'usage SAE J1979-2, non décodé) |  |  | plage F8xx = miroir des InfoTypes OBD |
| 7092 | 2 | 2/5 | Tension HT, 2e mesure (V) | raw/10 [V] | 0x0E10 -> 360 V | proche de 7091 |
| E166 | 2 | 2/5 | Tension réseau 12 V (V) | raw/1000 |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve ; varie entre deux lectures |
| E16E | 2 | 2/5 | Tension réseau 12 V (V) | raw/1000 |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve ; varie entre deux lectures |
| FD21 | 2 | 2/5 | SOC utilisateur (%) | raw/100 |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve ; varie entre deux lectures |
| FD45 | 2 | 2/5 | Tension réseau 12 V (V) | raw/100 |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve ; varie entre deux lectures |
| FD55 | 2 | 2/5 | Tension réseau 12 V (V) | raw/1000 |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve |
| FD76 | 2 | 2/5 | Tension réseau 12 V (V) | raw/100 |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve |
| FD7F | 2 | 2/5 | Tension réseau 12 V (V) | raw/1000 |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve |
| FDA1 | 2 | 2/5 | Tension réseau 12 V (V) | raw/1000 |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve ; varie entre deux lectures |
| FDA3 | 2 | 2/5 | Tension réseau 12 V (V) | raw/100 |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve |
| 1009 | 1 | 1/5 | Température (°C) | raw-40 |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve |
| 7006 | 1 | 1/5 | Température (°C) | raw-40 |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve |
| 7010 | 1 | 1/5 | Température (°C) | raw-40 [°C] | 0x3C -> 20 °C | dans la plage des températures lues ailleurs |
| 7011 | 1 | 1/5 | Température (°C) | raw-40 [°C] | 0x3C -> 20 °C |  |
| 7079 | 1 | 1/5 | Température électronique (°C) | raw-40 [°C] | 0x3C -> 20 °C | groupe 7079 à 7083, dans une plage de température plausible |
| 707A | 1 | 1/5 | Température électronique (°C) | raw-40 [°C] | 0x3C -> 20 °C | groupe 7079 à 7083 |
| 707E | 1 | 1/5 | Température électronique (°C) | raw-40 [°C] | 0x3C -> 20 °C | groupe 7079 à 7083 |
| 707F | 1 | 1/5 | Température électronique (°C) | raw-40 [°C] | 0x3C -> 20 °C | groupe 7079 à 7083 |
| 7082 | 1 | 1/5 | Température électronique (°C) | raw-40 [°C] | 0x3C -> 20 °C | groupe 7079 à 7083 |
| 7083 | 1 | 1/5 | Température électronique (°C) | raw-40 [°C] | 0x3C -> 20 °C | groupe 7079 à 7083 |
| 7085 | 1 | 1/5 | Température (°C) | raw-40 |  | valeur dans la plage plausible de cette grandeur au moment du scan, sans autre preuve |

## Inconnus (449)

| DID | Octets | Remarques |
|---|---|---|
| 0116 | 2 | tout à zéro au scan à l'arrêt |
| 017D | 4 |  |
| 01A2 | 4 |  |
| 01E3 | 10 | tout à zéro au scan à l'arrêt |
| 01E4 | 40 | table ou structure |
| 01E8 | 1 |  |
| 01E9 | 1 | tout à zéro au scan à l'arrêt |
| 01F0 | 2 | tout à zéro au scan à l'arrêt |
| 01F5 | 2 | tout à zéro au scan à l'arrêt |
| 0239 | 1 | tout à zéro au scan à l'arrêt |
| 026B | 1 | tout à zéro au scan à l'arrêt |
| 0295 | 1 |  |
| 029F | 1 | tout à zéro au scan à l'arrêt |
| 02D3 | 1 |  |
| 0355 | 1 | tout à zéro au scan à l'arrêt |
| 037D | 1 | tout à zéro au scan à l'arrêt |
| 037E | 1 |  |
| 03F5 | 1 |  |
| 0445 | 1 | tout à zéro au scan à l'arrêt |
| 0447 | 1 | tout à zéro au scan à l'arrêt |
| 1002 | 1 |  |
| 1003 | 1 | tout à zéro au scan à l'arrêt |
| 1004 | 1 | tout à zéro au scan à l'arrêt |
| 1005 | 1 | tout à zéro au scan à l'arrêt |
| 1006 | 1 | tout à zéro au scan à l'arrêt |
| 1007 | 1 | tout à zéro au scan à l'arrêt |
| 1008 | 1 |  |
| 100A | 1 |  |
| 11C8 | 2 | tout à zéro au scan à l'arrêt |
| 11CD | 1 | tout à zéro au scan à l'arrêt |
| 11F4 | 1 | tout à zéro au scan à l'arrêt |
| 314C | 2 | tout à zéro au scan à l'arrêt |
| 3481 | 2 |  |
| 7002 | 1 | tout à zéro au scan à l'arrêt |
| 7004 | 2 | tout à zéro au scan à l'arrêt |
| 7005 | 2 |  |
| 7007 | 2 | tout à zéro au scan à l'arrêt |
| 7008 | 1 |  |
| 7009 | 2 | tout à zéro au scan à l'arrêt |
| 700A | 1 | tout à zéro au scan à l'arrêt |
| 700B | 1 | tout à zéro au scan à l'arrêt |
| 700C | 1 | tout à zéro au scan à l'arrêt |
| 700D | 1 | tout à zéro au scan à l'arrêt |
| 700E | 1 | tout à zéro au scan à l'arrêt |
| 700F | 1 | tout à zéro au scan à l'arrêt |
| 7012 | 1 | tout à zéro au scan à l'arrêt |
| 7013 | 2 |  |
| 7015 | 1 | tout à zéro au scan à l'arrêt |
| 7016 | 1 | tout à zéro au scan à l'arrêt |
| 7017 | 1 | tout à zéro au scan à l'arrêt |
| 7018 | 1 | tout à zéro au scan à l'arrêt |
| 7019 | 1 |  |
| 701A | 1 |  |
| 701B | 1 |  |
| 701C | 1 | tout à zéro au scan à l'arrêt |
| 701D | 1 |  |
| 701E | 2 | tout à zéro au scan à l'arrêt |
| 701F | 2 | tout à zéro au scan à l'arrêt |
| 7021 | 1 | tout à zéro au scan à l'arrêt |
| 7022 | 1 |  |
| 7023 | 1 |  |
| 7024 | 1 | tout à zéro au scan à l'arrêt |
| 7025 | 1 | tout à zéro au scan à l'arrêt |
| 7026 | 1 | tout à zéro au scan à l'arrêt |
| 7027 | 1 |  |
| 7028 | 1 |  |
| 7029 | 1 | tout à zéro au scan à l'arrêt |
| 702A | 2 | varie entre deux lectures |
| 702B | 2 |  |
| 702C | 1 | tout à zéro au scan à l'arrêt |
| 702D | 2 | varie entre deux lectures |
| 702E | 2 | varie entre deux lectures |
| 7031 | 2 | tout à zéro au scan à l'arrêt |
| 7032 | 2 |  |
| 7033 | 2 |  |
| 7034 | 2 | varie entre deux lectures |
| 7036 | 2 |  |
| 7037 | 2 |  |
| 7038 | 4 | varie entre deux lectures |
| 7039 | 4 | varie entre deux lectures |
| 703A | 2 | varie entre deux lectures |
| 703B | 2 | varie entre deux lectures |
| 703C | 4 | varie entre deux lectures |
| 703D | 4 | varie entre deux lectures |
| 703E | 4 | varie entre deux lectures |
| 703F | 4 | tout à zéro au scan à l'arrêt |
| 7041 | 2 |  |
| 7042 | 4 |  |
| 7043 | 4 |  |
| 7044 | 2 |  |
| 7045 | 2 |  |
| 7046 | 4 | varie entre deux lectures |
| 7047 | 4 |  |
| 7048 | 2 |  |
| 7049 | 4 | varie entre deux lectures |
| 7052 | 2 | tout à zéro au scan à l'arrêt |
| 7053 | 2 | tout à zéro au scan à l'arrêt |
| 7054 | 4 | varie entre deux lectures |
| 7055 | 2 |  |
| 7056 | 2 |  |
| 7057 | 2 | varie entre deux lectures |
| 7058 | 1 |  |
| 7059 | 1 | tout à zéro au scan à l'arrêt |
| 705A | 1 | tout à zéro au scan à l'arrêt |
| 705B | 1 | tout à zéro au scan à l'arrêt |
| 705C | 1 | tout à zéro au scan à l'arrêt |
| 705D | 1 | tout à zéro au scan à l'arrêt |
| 705E | 1 | tout à zéro au scan à l'arrêt |
| 705F | 1 | tout à zéro au scan à l'arrêt |
| 7061 | 1 | tout à zéro au scan à l'arrêt |
| 7062 | 1 | tout à zéro au scan à l'arrêt |
| 7063 | 1 | tout à zéro au scan à l'arrêt |
| 7064 | 1 | tout à zéro au scan à l'arrêt |
| 7065 | 2 | tout à zéro au scan à l'arrêt |
| 7066 | 2 | tout à zéro au scan à l'arrêt |
| 7067 | 2 | tout à zéro au scan à l'arrêt |
| 7068 | 2 | tout à zéro au scan à l'arrêt |
| 7069 | 2 | tout à zéro au scan à l'arrêt |
| 706C | 2 |  |
| 7071 | 2 |  |
| 7072 | 4 | tout à zéro au scan à l'arrêt |
| 7073 | 1 | tout à zéro au scan à l'arrêt |
| 7074 | 1 |  |
| 7075 | 1 |  |
| 7076 | 1 |  |
| 7078 | 2 |  |
| 707B | 1 |  |
| 707C | 1 |  |
| 707D | 1 |  |
| 7081 | 1 |  |
| 7084 | 1 |  |
| 7086 | 5 |  |
| 7087 | 4 | varie entre deux lectures |
| 7088 | 4 | varie entre deux lectures |
| 7089 | 4 | varie entre deux lectures |
| 708A | 2 | tout à zéro au scan à l'arrêt |
| 708B | 2 | tout à zéro au scan à l'arrêt |
| 708C | 2 |  |
| 708D | 2 |  |
| 708E | 2 | tout à zéro au scan à l'arrêt |
| 708F | 1 |  |
| 7090 | 1 |  |
| 7093 | 2 |  |
| 7094 | 1 | tout à zéro au scan à l'arrêt |
| 7095 | 2 | varie entre deux lectures |
| 7096 | 4 | tout à zéro au scan à l'arrêt |
| 7097 | 4 |  |
| 7098 | 2 |  |
| 709C | 1 | tout à zéro au scan à l'arrêt |
| 70AA | 2 | tout à zéro au scan à l'arrêt |
| 70AB | 2 | tout à zéro au scan à l'arrêt |
| 7110 | 1 | tout à zéro au scan à l'arrêt |
| 7111 | 1 | tout à zéro au scan à l'arrêt |
| A0F1 | 280 | tout à 0xFF |
| A0F2 | 280 | tout à 0xFF |
| A0F3 | 280 | tout à 0xFF |
| A0F4 | 280 | tout à 0xFF |
| E005 | 2 | tout à zéro au scan à l'arrêt |
| E006 | 2 | tout à zéro au scan à l'arrêt |
| E007 | 2 | tout à zéro au scan à l'arrêt |
| E008 | 2 | tout à zéro au scan à l'arrêt |
| E015 | 36 | table ou structure |
| E021 | 1 | tout à zéro au scan à l'arrêt |
| E022 | 1 |  |
| E023 | 1 | tout à zéro au scan à l'arrêt |
| E024 | 2 |  |
| E025 | 2 | varie entre deux lectures |
| E026 | 2 | tout à zéro au scan à l'arrêt |
| E027 | 2 |  |
| E028 | 2 | varie entre deux lectures |
| E029 | 2 | varie entre deux lectures |
| E02A | 2 | varie entre deux lectures |
| E02B | 2 | varie entre deux lectures |
| E02C | 2 | tout à zéro au scan à l'arrêt |
| E02D | 2 | varie entre deux lectures |
| E02E | 2 |  |
| E02F | 2 |  |
| E030 | 2 |  |
| E031 | 2 |  |
| E032 | 2 |  |
| E033 | 2 | tout à zéro au scan à l'arrêt |
| E034 | 2 | tout à zéro au scan à l'arrêt |
| E035 | 2 |  |
| E036 | 2 | varie entre deux lectures |
| E037 | 2 | varie entre deux lectures |
| E038 | 2 | varie entre deux lectures |
| E039 | 2 |  |
| E03A | 2 |  |
| E03B | 2 | varie entre deux lectures |
| E070 | 1 | tout à zéro au scan à l'arrêt |
| E073 | 4 |  |
| E101 | 1 |  |
| E102 | 4 | varie entre deux lectures |
| E103 | 4 | varie entre deux lectures |
| E104 | 4 |  |
| E105 | 4 | varie entre deux lectures |
| E106 | 4 | varie entre deux lectures |
| E107 | 4 | varie entre deux lectures |
| E108 | 4 | varie entre deux lectures |
| E109 | 4 | varie entre deux lectures |
| E10A | 4 | varie entre deux lectures |
| E10B | 2 | tout à zéro au scan à l'arrêt |
| E10C | 2 | tout à zéro au scan à l'arrêt |
| E10D | 2 | tout à zéro au scan à l'arrêt |
| E10E | 2 | tout à zéro au scan à l'arrêt |
| E10F | 2 | tout à zéro au scan à l'arrêt |
| E110 | 2 | tout à zéro au scan à l'arrêt |
| E111 | 2 | tout à zéro au scan à l'arrêt |
| E112 | 2 | tout à zéro au scan à l'arrêt |
| E113 | 2 | tout à zéro au scan à l'arrêt |
| E114 | 2 | tout à zéro au scan à l'arrêt |
| E115 | 2 | tout à zéro au scan à l'arrêt |
| E116 | 2 | varie entre deux lectures |
| E117 | 2 | varie entre deux lectures |
| E118 | 2 | varie entre deux lectures |
| E119 | 2 | varie entre deux lectures |
| E11A | 4 | varie entre deux lectures |
| E11B | 2 | varie entre deux lectures |
| E11C | 4 | varie entre deux lectures |
| E11D | 4 | varie entre deux lectures |
| E11E | 4 | varie entre deux lectures |
| E11F | 2 |  |
| E121 | 2 |  |
| E122 | 2 |  |
| E123 | 2 |  |
| E124 | 2 | varie entre deux lectures |
| E125 | 4 | tout à zéro au scan à l'arrêt |
| E126 | 4 |  |
| E127 | 1 | tout à zéro au scan à l'arrêt |
| E128 | 1 |  |
| E129 | 1 | tout à zéro au scan à l'arrêt |
| E12A | 1 |  |
| E12B | 1 | tout à zéro au scan à l'arrêt |
| E12C | 1 |  |
| E12D | 1 |  |
| E12E | 1 |  |
| E12F | 1 |  |
| E130 | 1 |  |
| E131 | 1 | tout à zéro au scan à l'arrêt |
| E132 | 1 |  |
| E133 | 1 |  |
| E134 | 4 | varie entre deux lectures |
| E135 | 4 | varie entre deux lectures |
| E138 | 4 | varie entre deux lectures |
| E139 | 4 |  |
| E13A | 4 | varie entre deux lectures |
| E13B | 4 | varie entre deux lectures |
| E13C | 2 |  |
| E13D | 2 | tout à zéro au scan à l'arrêt |
| E13E | 2 | tout à zéro au scan à l'arrêt |
| E13F | 2 | varie entre deux lectures |
| E141 | 2 | varie entre deux lectures |
| E142 | 2 | varie entre deux lectures |
| E143 | 2 | tout à zéro au scan à l'arrêt |
| E144 | 2 | tout à zéro au scan à l'arrêt |
| E145 | 2 |  |
| E146 | 4 | varie entre deux lectures |
| E147 | 4 | varie entre deux lectures |
| E148 | 4 | varie entre deux lectures |
| E149 | 4 | varie entre deux lectures |
| E14A | 4 | tout à zéro au scan à l'arrêt |
| E14B | 1 |  |
| E14C | 4 | varie entre deux lectures |
| E14D | 4 | varie entre deux lectures |
| E14E | 4 | varie entre deux lectures |
| E14F | 4 | varie entre deux lectures |
| E150 | 1 | tout à zéro au scan à l'arrêt |
| E151 | 2 | varie entre deux lectures |
| E152 | 2 | varie entre deux lectures |
| E153 | 2 |  |
| E154 | 2 |  |
| E155 | 2 |  |
| E156 | 2 |  |
| E157 | 2 |  |
| E158 | 2 |  |
| E159 | 2 |  |
| E15A | 2 |  |
| E15B | 2 |  |
| E15C | 2 |  |
| E15D | 2 |  |
| E15E | 2 |  |
| E15F | 2 |  |
| E161 | 2 |  |
| E162 | 2 | varie entre deux lectures |
| E163 | 2 | varie entre deux lectures |
| E164 | 2 | varie entre deux lectures |
| E165 | 4 |  |
| E167 | 2 | varie entre deux lectures |
| E168 | 2 | varie entre deux lectures |
| E169 | 2 | varie entre deux lectures |
| E16A | 2 |  |
| E16B | 2 | varie entre deux lectures |
| E16C | 2 | varie entre deux lectures |
| E16D | 2 | tout à zéro au scan à l'arrêt |
| E16F | 4 |  |
| E170 | 4 | varie entre deux lectures |
| E171 | 4 | varie entre deux lectures |
| E172 | 1 |  |
| E173 | 1 |  |
| E174 | 1 | tout à zéro au scan à l'arrêt |
| E175 | 1 |  |
| E176 | 1 |  |
| E177 | 2 | varie entre deux lectures |
| E178 | 2 | varie entre deux lectures |
| E179 | 2 | varie entre deux lectures |
| E17A | 2 |  |
| E17B | 1 |  |
| E17C | 2 | tout à zéro au scan à l'arrêt |
| E17D | 4 | varie entre deux lectures |
| E17E | 2 | tout à zéro au scan à l'arrêt |
| E17F | 2 | tout à zéro au scan à l'arrêt |
| E181 | 8 |  |
| E182 | 4 | varie entre deux lectures |
| E183 | 4 | varie entre deux lectures |
| E184 | 1 | tout à zéro au scan à l'arrêt |
| E185 | 4 | varie entre deux lectures |
| E186 | 4 | varie entre deux lectures |
| E187 | 4 | varie entre deux lectures |
| E188 | 4 | varie entre deux lectures |
| E189 | 4 | tout à zéro au scan à l'arrêt |
| E18A | 4 |  |
| E18B | 4 |  |
| E18C | 4 | tout à zéro au scan à l'arrêt |
| E18D | 4 | tout à zéro au scan à l'arrêt |
| E18E | 4 | tout à zéro au scan à l'arrêt |
| E18F | 4 | tout à zéro au scan à l'arrêt |
| E190 | 4 | tout à zéro au scan à l'arrêt |
| E191 | 4 | tout à zéro au scan à l'arrêt |
| E192 | 4 | tout à zéro au scan à l'arrêt |
| E193 | 4 | varie entre deux lectures |
| E194 | 4 | tout à zéro au scan à l'arrêt |
| E195 | 4 | tout à zéro au scan à l'arrêt |
| E196 | 8 |  |
| EBF9 | 2 | tout à zéro au scan à l'arrêt |
| EBFA | 1 |  |
| EBFB | 4 | tout à zéro au scan à l'arrêt |
| EBFC | 4 | tout à zéro au scan à l'arrêt |
| EBFD | 4 | varie entre deux lectures |
| EBFE | 3 | réponse tronquée, à relire |
| EBFF | 1 |  |
| F040 | 4 |  |
| F060 | 4 |  |
| F062 | 1 | tout à 0xFF |
| F075 | 20 | chaîne ASCII |
| F0AB | 6 | tout à zéro au scan à l'arrêt |
| FD01 | 256 | table ou structure |
| FD02 | 256 | table ou structure |
| FD06 | 2 |  |
| FD07 | 2 |  |
| FD08 | 2 |  |
| FD09 | 2 |  |
| FD0A | 20 | chaîne ASCII |
| FD0D | 1 | tout à zéro au scan à l'arrêt |
| FD0E | 2 | tout à zéro au scan à l'arrêt |
| FD0F | 2 | tout à zéro au scan à l'arrêt |
| FD10 | 2 |  |
| FD16 | 2 |  |
| FD17 | 2 | varie entre deux lectures |
| FD18 | 2 | varie entre deux lectures |
| FD19 | 2 | varie entre deux lectures |
| FD1A | 2 |  |
| FD1C | 2 | varie entre deux lectures |
| FD1E | 2 | tout à zéro au scan à l'arrêt |
| FD1F | 2 | tout à zéro au scan à l'arrêt |
| FD22 | 2 | tout à zéro au scan à l'arrêt |
| FD23 | 2 | tout à zéro au scan à l'arrêt |
| FD24 | 2 | tout à zéro au scan à l'arrêt |
| FD25 | 2 | tout à zéro au scan à l'arrêt |
| FD26 | 2 | tout à zéro au scan à l'arrêt |
| FD27 | 2 | tout à zéro au scan à l'arrêt |
| FD28 | 2 | tout à zéro au scan à l'arrêt |
| FD29 | 1 | tout à zéro au scan à l'arrêt |
| FD2A | 2 | tout à zéro au scan à l'arrêt |
| FD2B | 2 | tout à zéro au scan à l'arrêt |
| FD2C | 1 | tout à zéro au scan à l'arrêt |
| FD2D | 1 | tout à zéro au scan à l'arrêt |
| FD2E | 2 | tout à zéro au scan à l'arrêt |
| FD2F | 2 | tout à zéro au scan à l'arrêt |
| FD30 | 2 | tout à zéro au scan à l'arrêt |
| FD31 | 1 |  |
| FD32 | 1 |  |
| FD33 | 2 |  |
| FD34 | 2 | varie entre deux lectures |
| FD35 | 2 | varie entre deux lectures |
| FD3A | 1 | tout à zéro au scan à l'arrêt |
| FD3D | 1 | tout à zéro au scan à l'arrêt |
| FD40 | 2 | varie entre deux lectures |
| FD43 | 1 |  |
| FD47 | 2 | tout à zéro au scan à l'arrêt |
| FD4A | 1 | tout à zéro au scan à l'arrêt |
| FD4D | 1 | tout à zéro au scan à l'arrêt |
| FD51 | 1 | tout à zéro au scan à l'arrêt |
| FD52 | 1 | tout à zéro au scan à l'arrêt |
| FD58 | 2 |  |
| FD5F | 2 | tout à zéro au scan à l'arrêt |
| FD60 | 2 | tout à zéro au scan à l'arrêt |
| FD61 | 2 | tout à zéro au scan à l'arrêt |
| FD65 | 2 |  |
| FD66 | 1 | tout à zéro au scan à l'arrêt |
| FD67 | 52 | tout à zéro au scan à l'arrêt |
| FD68 | 3 | réponse tronquée, à relire |
| FD69 | 10 | table ou structure |
| FD6A | 2 | varie entre deux lectures |
| FD6B | 2 | varie entre deux lectures |
| FD6C | 2 |  |
| FD6D | 2 | varie entre deux lectures |
| FD6E | 2 | varie entre deux lectures |
| FD6F | 2 | tout à zéro au scan à l'arrêt |
| FD70 | 2 | varie entre deux lectures |
| FD71 | 2 |  |
| FD73 | 2 |  |
| FD74 | 2 |  |
| FD77 | 2 |  |
| FD78 | 1 | tout à zéro au scan à l'arrêt |
| FD79 | 4 | tout à zéro au scan à l'arrêt |
| FD7A | 4 |  |
| FD7B | 4 |  |
| FD7C | 4 |  |
| FD7D | 4 |  |
| FD7E | 2 | tout à zéro au scan à l'arrêt |
| FD81 | 4 |  |
| FD82 | 4 |  |
| FD83 | 4 | tout à zéro au scan à l'arrêt |
| FD88 | 2 |  |
| FD8A | 1 |  |
| FD8C | 2 | varie entre deux lectures |
| FD8D | 2 | varie entre deux lectures |
| FD8E | 1 | tout à zéro au scan à l'arrêt |
| FD8F | 4 | tout à zéro au scan à l'arrêt |
| FD90 | 2 | tout à zéro au scan à l'arrêt |
| FD91 | 2 | tout à zéro au scan à l'arrêt |
| FD92 | 1 | tout à zéro au scan à l'arrêt |
| FD94 | 2 |  |
| FD95 | 1 |  |
| FD96 | 2 |  |
| FD97 | 2 |  |
| FDA0 | 2 | tout à zéro au scan à l'arrêt |
| FDA2 | 2 | varie entre deux lectures |
| FDA4 | 2 |  |
| FDA5 | 2 | tout à zéro au scan à l'arrêt |
| FDA6 | 2 | varie entre deux lectures |
| FDA7 | 2 |  |
| FDF3 | 2 |  |
| FDF4 | 2 | varie entre deux lectures |
| FDF5 | 2 | tout à zéro au scan à l'arrêt |
| FDF6 | 2 | varie entre deux lectures |
| FDF7 | 1 |  |
| FDF8 | 2 | tout à zéro au scan à l'arrêt |
| FDF9 | 2 | tout à zéro au scan à l'arrêt |
