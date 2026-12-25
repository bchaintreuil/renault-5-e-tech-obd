# ECU 0xDF: Traction inverter (Vitesco)

Request `18DADFF1`, response `18DAF1DF`, UDS service `22`. Network name (`F011`): `RVITESPEB2`.

663 DIDs answer: 173 identified, 40 probable, 450 unknown. Evidence for the first two: 10 measured, 182 from a source or a standard alone, 21 hypotheses.

Generated from [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) by `tools/build_sheets.py`. Do not edit by hand. No value read on the car is published: the *Example* column holds made-up raw values that only illustrate the formula.

French version: [ecu-df-inverter.md](../../fr/pids/ecu-df-inverter.md)

## Identified (173)

| DID | Bytes | Confidence | Evidence | Meaning | Decoding | Example | Remarks |
|---|---|---|---|---|---|---|---|
| 0100 | 4 | 5/5 | source | Mask of supported DIDs 0101 to 0120 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 0120 | 4 | 5/5 | source | Mask of supported DIDs 0121 to 0140 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 0140 | 4 | 5/5 | source | Mask of supported DIDs 0141 to 0160 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 0160 | 4 | 5/5 | source | Mask of supported DIDs 0161 to 0180 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 0180 | 4 | 5/5 | source | Mask of supported DIDs 0181 to 01A0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 01A0 | 4 | 5/5 | source | Mask of supported DIDs 01A1 to 01C0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 01C0 | 4 | 5/5 | source | Mask of supported DIDs 01C1 to 01E0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 01E0 | 4 | 5/5 | source | Mask of supported DIDs 01E1 to 0200 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 0200 | 4 | 5/5 | source | Mask of supported DIDs 0201 to 0220 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 0220 | 4 | 5/5 | source | Mask of supported DIDs 0221 to 0240 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 0240 | 4 | 5/5 | source | Mask of supported DIDs 0241 to 0260 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 0260 | 4 | 5/5 | source | Mask of supported DIDs 0261 to 0280 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 0280 | 4 | 5/5 | source | Mask of supported DIDs 0281 to 02A0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 02A0 | 4 | 5/5 | source | Mask of supported DIDs 02A1 to 02C0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 02C0 | 4 | 5/5 | source | Mask of supported DIDs 02C1 to 02E0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 02E0 | 4 | 5/5 | source | Mask of supported DIDs 02E1 to 0300 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 0300 | 4 | 5/5 | source | Mask of supported DIDs 0301 to 0320 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 0320 | 4 | 5/5 | source | Mask of supported DIDs 0321 to 0340 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 0340 | 4 | 5/5 | source | Mask of supported DIDs 0341 to 0360 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 0360 | 4 | 5/5 | source | Mask of supported DIDs 0361 to 0380 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 0380 | 4 | 5/5 | source | Mask of supported DIDs 0381 to 03A0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 03A0 | 4 | 5/5 | source | Mask of supported DIDs 03A1 to 03C0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 03C0 | 4 | 5/5 | source | Mask of supported DIDs 03C1 to 03E0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 03E0 | 4 | 5/5 | source | Mask of supported DIDs 03E1 to 0400 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 0400 | 4 | 5/5 | source | Mask of supported DIDs 0401 to 0420 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 0420 | 4 | 5/5 | source | Mask of supported DIDs 0421 to 0440 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 0440 | 4 | 5/5 | source | Mask of supported DIDs 0441 to 0460 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 1000 | 4 | 5/5 | source | Mask of supported DIDs 1001 to 1020 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 1020 | 4 | 5/5 | source | Mask of supported DIDs 1021 to 1040 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 1040 | 4 | 5/5 | source | Mask of supported DIDs 1041 to 1060 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 1060 | 4 | 5/5 | source | Mask of supported DIDs 1061 to 1080 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 1080 | 4 | 5/5 | source | Mask of supported DIDs 1081 to 10A0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 10A0 | 4 | 5/5 | source | Mask of supported DIDs 10A1 to 10C0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 10C0 | 4 | 5/5 | source | Mask of supported DIDs 10C1 to 10E0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 10E0 | 4 | 5/5 | source | Mask of supported DIDs 10E1 to 1100 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 1100 | 4 | 5/5 | source | Mask of supported DIDs 1101 to 1120 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 1120 | 4 | 5/5 | source | Mask of supported DIDs 1121 to 1140 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 1140 | 4 | 5/5 | source | Mask of supported DIDs 1141 to 1160 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 1160 | 4 | 5/5 | source | Mask of supported DIDs 1161 to 1180 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 1180 | 4 | 5/5 | source | Mask of supported DIDs 1181 to 11A0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 11A0 | 4 | 5/5 | source | Mask of supported DIDs 11A1 to 11C0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 11C0 | 4 | 5/5 | source | Mask of supported DIDs 11C1 to 11E0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 11E0 | 4 | 5/5 | source | Mask of supported DIDs 11E1 to 1200 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 1200 | 4 | 5/5 | source | Mask of supported DIDs 1201 to 1220 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 1220 | 4 | 5/5 | source | Mask of supported DIDs 1221 to 1240 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 2000 | 4 | 5/5 | source | Mask of supported DIDs 2001 to 2020 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 2020 | 4 | 5/5 | source | Mask of supported DIDs 2021 to 2040 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 2040 | 4 | 5/5 | source | Mask of supported DIDs 2041 to 2060 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 2060 | 4 | 5/5 | source | Mask of supported DIDs 2061 to 2080 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 2080 | 4 | 5/5 | source | Mask of supported DIDs 2081 to 20A0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 20A0 | 4 | 5/5 | source | Mask of supported DIDs 20A1 to 20C0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 20C0 | 4 | 5/5 | source | Mask of supported DIDs 20C1 to 20E0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 20E0 | 4 | 5/5 | source | Mask of supported DIDs 20E1 to 2100 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 2100 | 4 | 5/5 | source | Mask of supported DIDs 2101 to 2120 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 2120 | 4 | 5/5 | source | Mask of supported DIDs 2121 to 2140 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 2140 | 4 | 5/5 | source | Mask of supported DIDs 2141 to 2160 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 2160 | 4 | 5/5 | source | Mask of supported DIDs 2161 to 2180 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 3000 | 4 | 5/5 | source | Mask of supported DIDs 3001 to 3020 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 3020 | 4 | 5/5 | source | Mask of supported DIDs 3021 to 3040 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 3040 | 4 | 5/5 | source | Mask of supported DIDs 3041 to 3060 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 3060 | 4 | 5/5 | source | Mask of supported DIDs 3061 to 3080 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 3080 | 4 | 5/5 | source | Mask of supported DIDs 3081 to 30A0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 30A0 | 4 | 5/5 | source | Mask of supported DIDs 30A1 to 30C0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 30C0 | 4 | 5/5 | source | Mask of supported DIDs 30C1 to 30E0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 30E0 | 4 | 5/5 | source | Mask of supported DIDs 30E1 to 3100 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 3100 | 4 | 5/5 | source | Mask of supported DIDs 3101 to 3120 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 3120 | 4 | 5/5 | source | Mask of supported DIDs 3121 to 3140 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 3140 | 4 | 5/5 | source | Mask of supported DIDs 3141 to 3160 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 3160 | 4 | 5/5 | source | Mask of supported DIDs 3161 to 3180 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 3180 | 4 | 5/5 | source | Mask of supported DIDs 3181 to 31A0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 31A0 | 4 | 5/5 | source | Mask of supported DIDs 31A1 to 31C0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 31C0 | 4 | 5/5 | source | Mask of supported DIDs 31C1 to 31E0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 31E0 | 4 | 5/5 | source | Mask of supported DIDs 31E1 to 3200 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 3480 | 4 | 5/5 | source | Mask of supported DIDs 3481 to 34A0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 4000 | 4 | 5/5 | source | Mask of supported DIDs 4001 to 4020 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 4020 | 4 | 5/5 | source | Mask of supported DIDs 4021 to 4040 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 4040 | 4 | 5/5 | source | Mask of supported DIDs 4041 to 4060 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 4060 | 4 | 5/5 | source | Mask of supported DIDs 4061 to 4080 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 4080 | 4 | 5/5 | source | Mask of supported DIDs 4081 to 40A0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 40A0 | 4 | 5/5 | source | Mask of supported DIDs 40A1 to 40C0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 40C0 | 4 | 5/5 | source | Mask of supported DIDs 40C1 to 40E0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 40E0 | 4 | 5/5 | source | Mask of supported DIDs 40E1 to 4100 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 4100 | 4 | 5/5 | source | Mask of supported DIDs 4101 to 4120 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 4120 | 4 | 5/5 | source | Mask of supported DIDs 4121 to 4140 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 4140 | 4 | 5/5 | source | Mask of supported DIDs 4141 to 4160 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 4160 | 4 | 5/5 | source | Mask of supported DIDs 4161 to 4180 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 4180 | 4 | 5/5 | source | Mask of supported DIDs 4181 to 41A0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 41A0 | 4 | 5/5 | source | Mask of supported DIDs 41A1 to 41C0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 41C0 | 4 | 5/5 | source | Mask of supported DIDs 41C1 to 41E0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 41E0 | 4 | 5/5 | source | Mask of supported DIDs 41E1 to 4200 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 4200 | 4 | 5/5 | source | Mask of supported DIDs 4201 to 4220 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 5000 | 4 | 5/5 | source | Mask of supported DIDs 5001 to 5020 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 5020 | 4 | 5/5 | source | Mask of supported DIDs 5021 to 5040 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 6000 | 4 | 5/5 | source | Mask of supported DIDs 6001 to 6020 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 6020 | 4 | 5/5 | source | Mask of supported DIDs 6021 to 6040 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 6040 | 4 | 5/5 | source | Mask of supported DIDs 6041 to 6060 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 6060 | 4 | 5/5 | source | Mask of supported DIDs 6061 to 6080 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 6080 | 4 | 5/5 | source | Mask of supported DIDs 6081 to 60A0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 7000 | 4 | 5/5 | source | Mask of supported DIDs 7001 to 7020 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 7020 | 4 | 5/5 | source | Mask of supported DIDs 7021 to 7040 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 7040 | 4 | 5/5 | source | Mask of supported DIDs 7041 to 7060 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 7060 | 4 | 5/5 | source | Mask of supported DIDs 7061 to 7080 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 7080 | 4 | 5/5 | source | Mask of supported DIDs 7081 to 70A0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 7100 | 4 | 5/5 | source | Mask of supported DIDs 7101 to 7120 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 8000 | 4 | 5/5 | source | Mask of supported DIDs 8001 to 8020 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 8020 | 4 | 5/5 | source | Mask of supported DIDs 8021 to 8040 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 8040 | 4 | 5/5 | source | Mask of supported DIDs 8041 to 8060 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 8060 | 4 | 5/5 | source | Mask of supported DIDs 8061 to 8080 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 8080 | 4 | 5/5 | source | Mask of supported DIDs 8081 to 80A0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 80A0 | 4 | 5/5 | source | Mask of supported DIDs 80A1 to 80C0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 80C0 | 4 | 5/5 | source | Mask of supported DIDs 80C1 to 80E0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 80E0 | 4 | 5/5 | source | Mask of supported DIDs 80E1 to 8100 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 8100 | 4 | 5/5 | source | Mask of supported DIDs 8101 to 8120 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 8120 | 4 | 5/5 | source | Mask of supported DIDs 8121 to 8140 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 8140 | 4 | 5/5 | source | Mask of supported DIDs 8141 to 8160 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| 8160 | 4 | 5/5 | source | Mask of supported DIDs 8161 to 8180 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| A0E0 | 4 | 5/5 | source | Mask of supported DIDs A0E1 to A100 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| A100 | 4 | 5/5 | source | Mask of supported DIDs A101 to A120 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| E000 | 4 | 5/5 | source | Mask of supported DIDs E001 to E020 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| E100 | 4 | 5/5 | source | Mask of supported DIDs E101 to E120 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| E120 | 4 | 5/5 | source | Mask of supported DIDs E121 to E140 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| E140 | 4 | 5/5 | source | Mask of supported DIDs E141 to E160 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| E160 | 4 | 5/5 | source | Mask of supported DIDs E161 to E180 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| E180 | 4 | 5/5 | source | Mask of supported DIDs E181 to E1A0 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| EB00 | 4 | 5/5 | source | Mask of supported DIDs EB01 to EB20 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| EBE0 | 4 | 5/5 | source | Mask of supported DIDs EBE1 to EC00 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| F000 | 4 | 5/5 | source | Mask of supported DIDs F001 to F020 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| F040 | 4 | 5/5 | source | Mask of supported DIDs F041 to F060 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| F060 | 4 | 5/5 | source | Mask of supported DIDs F061 to F080 |  |  | verified: within the ranges they cover, the 138 masks of this ECU announce exactly the DIDs that answered |
| F180 | 32 | 5/5 | source | bootSoftwareIdentification | .VitescoBoot-FS_REH00_0L0_725 |  | ISO 14229 standard DID |
| F182 | 10 | 5/5 | source | applicationDataIdentification |  |  | ISO 14229 standard DID |
| F186 | 1 | 5/5 | source | activeDiagnosticSession |  |  | ISO 14229 standard DID |
| F187 | 10 | 5/5 | source | vehicleManufacturerSparePartNumber (part number) | 291A51801R |  | ISO 14229 standard DID |
| F188 | 10 | 5/5 | source | vehicleManufacturerECUSoftwareNumber | 291D71598R |  | ISO 14229 standard DID |
| F18A | 10 | 5/5 | source | systemSupplierIdentifier (supplier) | Vitesco_ES |  | ISO 14229 standard DID |
| F18C | 20 | 5/5 | source | ECUSerialNumber |  |  | ISO 14229 standard DID ; serial number: do not publish it |
| F18E | 10 | 5/5 | source | vehicleManufacturerKitAssemblyPartNumber |  |  | ISO 14229 standard DID |
| F190 | 17 | 5/5 | source | VIN |  |  | ISO 14229 standard DID ; identifies the car: never publish its content |
| F191 | 10 | 5/5 | source | vehicleManufacturerECUHardwareNumber | 291A53019R |  | ISO 14229 standard DID |
| F194 | 10 | 5/5 | source | systemSupplierECUSoftwareNumber | E001 |  | ISO 14229 standard DID |
| F195 | 32 | 5/5 | source | systemSupplierECUSoftwareVersionNumber | 7500 |  | ISO 14229 standard DID |
| F196 | 10 | 5/5 | source | exhaustRegulationOrTypeApprovalNumber | HMLGT5462R |  | ISO 14229 standard DID |
| F197 | 32 | 5/5 | source | systemNameOrEngineType | DMCM-DriveMotorCtrl |  | ISO 14229 standard DID |
| F40D | 1 | 5/5 | measured | OBD PID $0D: vehicle speed (km/h) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; whole km/h ; follows the wheel speed (DA2D 224B00) and the Mode 01 PID $0D on two road logs |
| F4A6 | 4 | 5/5 | measured | OBD PID $A6: odometer (km, raw/10) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; equals the odometer of the supervisor (DADA 22F4A6) in the full scan and in a second survey several days and drives later ; two surveys only |
| F400 | 4 | 4/5 | source | OBD PID $00: supported PIDs 01-20 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F401 | 4 | 4/5 | source | OBD PID $01: monitor status since DTCs cleared |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; standard only, not measured |
| F402 | 2 | 4/5 | source | OBD PID $02: DTC that caused the freeze frame |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; standard only, not measured |
| F41C | 1 | 4/5 | source | OBD PID $1C: OBD standard of the vehicle |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; standard only, not measured |
| F41F | 2 | 4/5 | source | OBD PID $1F: run time since start (s) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; standard only, not measured |
| F420 | 4 | 4/5 | source | OBD PID $20: supported PIDs 21-40 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F421 | 2 | 4/5 | source | OBD PID $21: distance travelled with MIL on (km) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; standard only, not measured |
| F430 | 1 | 4/5 | source | OBD PID $30: warm-ups since DTCs cleared |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; standard only, not measured |
| F431 | 2 | 4/5 | source | OBD PID $31: distance since DTCs cleared (km) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; standard only, not measured |
| F440 | 4 | 4/5 | source | OBD PID $40: supported PIDs 41-60 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F441 | 4 | 4/5 | source | OBD PID $41: monitor status, this drive cycle |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; standard only, not measured |
| F442 | 2 | 4/5 | source | OBD PID $42: control module voltage (V, raw/1000) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; value consistent with the other ECUs ; changes between two reads ; standard only, not measured |
| F449 | 1 | 4/5 | source | OBD PID $49: accelerator pedal position D (%, raw/2.55) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; standard only, not measured |
| F44A | 1 | 4/5 | source | OBD PID $4A: accelerator pedal position E (%, raw/2.55) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; standard only, not measured |
| F44D | 2 | 4/5 | source | OBD PID $4D: run time with MIL on (min) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; standard only, not measured |
| F44E | 2 | 4/5 | source | OBD PID $4E: time since DTCs cleared (min) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; standard only, not measured |
| F460 | 4 | 4/5 | source | OBD PID $60: supported PIDs 61-80 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F480 | 4 | 4/5 | source | OBD PID $80: supported PIDs 81-A0 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F491 | 5 | 4/5 | source | OBD PID $91: PID $91 (J1979DA, not decoded) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; standard only, not measured |
| F4A0 | 4 | 4/5 | source | OBD PID $A0: supported PIDs A1-C0 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F4C0 | 4 | 4/5 | source | OBD PID $C0: supported PIDs C1-E0 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F800 | 4 | 4/5 | source | OBD InfoType $00: supported InfoTypes |  |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) |
| F802 | 18 | 4/5 | source | OBD InfoType $02: VIN |  |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) ; identifies the car: never publish its content |
| F804 | 81 | 4/5 | source | OBD InfoType $04: calibration identifiers (CALID) | 291D71598R |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) |
| F806 | 21 | 4/5 | source | OBD InfoType $06: calibration verification numbers (CVN) |  |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) |
| F80A | 21 | 4/5 | source | OBD InfoType $0A: ECU name | DMCM-DriveMotorCtrl |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) |
| F80F | 18 | 4/5 | source | OBD InfoType $0F: type approval number |  |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) ; name given by the manual of an OBD simulator, not checked in the standard itself |
| F880 | 4 | 4/5 | source | OBD InfoType $80: supported InfoTypes 81-A0 |  |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) ; announces exactly the InfoTypes that answered (22F88D and 22F896) |

## Probable (40)

| DID | Bytes | Confidence | Evidence | Meaning | Decoding | Example | Remarks |
|---|---|---|---|---|---|---|---|
| 015A | 4 | 4/5 | measured | Absolute time since first power-up (min) | raw-0xFF800000 [min] |  | same DID on the HEVC ; offset equal to the time elapsed between the two scans ; agrees with 22015B, in seconds, and with 22F0D3 ; still equal to the clock of the supervisor (DADA 22F0D3) in a second survey several days later ; two surveys only |
| 015B | 4 | 4/5 | measured | Absolute time since first power-up (s) | raw-0x80000000 [s] |  | same DID on the HEVC ; offset equal to the time elapsed between the two scans ; agrees with 22015A, in minutes ; still within about two minutes of the clock of the supervisor (DADA 22F0D3) in a second survey several days later ; the values read are all multiples of 128 s ; two surveys only |
| F010 | 16 | 4/5 | source | Fingerprint (programming fingerprint) |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) ; may hold part of a serial number: do not publish its content |
| F011 | 10 | 4/5 | source | IndexSrvData (name of the ECU diagnostic database) | RVITESPEB2 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F012 | 10 | 4/5 | source | Manufacturer software number (Ref C) | 291D71598R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F0D0 | 3 | 4/5 | measured | Vehicle odometer (km) | raw [km] | 0x003039 -> 12345 km | equals the odometer of the supervisor (DADA 22F0D0) in the full scan and in a second survey several days and drives later ; two surveys only |
| F0D1 | 1 | 4/5 | source | Cycle count (fault-related counter) |  |  | DID common to Renault ECUs (CanZE Zoe Ph2 name) ; a counter, not identification data ; source only, not measured |
| F0D3 | 3 | 4/5 | measured | Absolute time since first power-up (min) | raw [min] |  | same counter as 22015A and as DADA 22F0D3: the gaps between their reads in the full scan are the times elapsed ; the name 'Display_Temperature', taken from another ECU, is withdrawn ; still equal to the clock of the supervisor (DADA 22F0D3) in a second survey several days later ; two surveys only |
| F1A0 | 1 | 4/5 | source | diagnosticVersion | 20 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A1 | 10 | 4/5 | source | Part number (Nissan variant) | 291A51801R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A2 | 10 | 4/5 | source | Configuration file reference |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| 7091 | 2 | 3/5 | measured | High voltage seen by the inverter (V) | raw/10 [V] | 0x0E10 -> 360 V | stays slightly below the pack voltage at three distant charge levels, up to a full battery ; four moments only ; 227092, 22E136 and 22E137 follow it within a volt or two |
| 7092 | 2 | 3/5 | measured | HV voltage, second measurement, side not established (V) | raw/10 [V] | 0x0E10 -> 360 V | close to 227091 in the full scan, at mid charge, and with a full battery ; two surveys only |
| E136 | 4 | 3/5 | measured | HV voltage as an IEEE 754 float32, side not established (V) | float32 big-endian [V] |  | close to 227091 and 227092 in the full scan, at mid charge, and with a full battery ; changes between two reads ; the floats of this ECU are all in the E1xx block, where 32 of the 56 answers of 4 bytes read as one ; two surveys only |
| E137 | 4 | 3/5 | measured | HV voltage as an IEEE 754 float32, second reading, side not established (V) | float32 big-endian [V] |  | close to 22E136 in the full scan, at mid charge, and with a full battery ; two surveys only |
| F013 | 10 | 3/5 | source | Secondary Operational Reference |  |  | same DID named in CanZE (ABS-VDC) |
| 0129 | 2 | 2/5 | hypothesis | 12 V network voltage? (V) | raw/100 [V] | 0x0546 -> 13.5 V | same DID on the HEVC ; changes between two reads ; the '12 V' readings of this ECU form three groups in the same scan: different measuring points, or different quantities ; never followed live |
| 0159 | 2 | 2/5 | hypothesis | 12 V network voltage, second measurement? (V) | raw/100 [V] | 0x0546 -> 13.5 V | same DID on the HEVC ; changes between two reads ; same group as 220129 ; never followed live |
| 7079 | 1 | 2/5 | hypothesis | Electronics temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C | group 7079 to 7083, in a plausible temperature range ; drops by several degrees within minutes after the car stops, as a temperature would, seen once ; offset of 40 not checked |
| 707E | 1 | 2/5 | hypothesis | Electronics temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C | group 7079 to 7083 ; drops by several degrees within minutes after the car stops, as a temperature would, seen once ; offset of 40 not checked |
| 7082 | 1 | 2/5 | hypothesis | Electronics temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C | group 7079 to 7083 ; drops by several degrees within minutes after the car stops, as a temperature would, seen once ; offset of 40 not checked |
| E166 | 2 | 2/5 | hypothesis | 12 V network voltage? (V) | raw/1000 [V] |  | value within the plausible range for this quantity during the scan, no other evidence ; changes between two reads ; the '12 V' readings of this ECU form three groups, see 220129 ; never followed live |
| E16E | 2 | 2/5 | hypothesis | 12 V network voltage? (V) | raw/1000 [V] |  | value within the plausible range for this quantity during the scan, no other evidence ; changes between two reads ; the '12 V' readings of this ECU form three groups, see 220129 ; never followed live |
| F0A5 | 1 | 2/5 | hypothesis | FOTA cancel counter |  |  | same DID named in CanZE (LBC2) ; never followed live: not testable |
| F816 | 17 | 2/5 | source | OBD InfoType $16 (content not decoded) |  |  | F8xx range mirrors the OBD InfoTypes ; the supervisor keeps a counter of ready-to-drive starts under this number (DADA 22F816), not checked here ; no source read names this InfoType |
| F88D | 16 | 2/5 | source | OBD InfoType $8D (content not decoded) |  |  | F8xx range mirrors the OBD InfoTypes ; no source read names this one |
| F896 | 8 | 2/5 | source | OBD InfoType $96 (content not decoded) |  |  | F8xx range mirrors the OBD InfoTypes ; the supervisor keeps a counter of ready-to-drive starts under this number (DADA 22F896), not checked here ; no source read names this InfoType |
| FD45 | 2 | 2/5 | hypothesis | 12 V network voltage? (V) | raw/100 [V] |  | value within the plausible range for this quantity during the scan, no other evidence ; changes between two reads ; the '12 V' readings of this ECU form three groups, see 220129 ; never followed live |
| FD55 | 2 | 2/5 | hypothesis | 12 V network voltage? (V) | raw/1000 [V] |  | value within the plausible range for this quantity during the scan, no other evidence ; the '12 V' readings of this ECU form three groups, see 220129 ; never followed live |
| FD76 | 2 | 2/5 | hypothesis | 12 V network voltage? (V) | raw/100 [V] |  | value within the plausible range for this quantity during the scan, no other evidence ; the '12 V' readings of this ECU form three groups, see 220129 ; never followed live |
| FD7F | 2 | 2/5 | hypothesis | 12 V network voltage? (V) | raw/1000 [V] |  | value within the plausible range for this quantity during the scan, no other evidence ; the '12 V' readings of this ECU form three groups, see 220129 ; never followed live |
| FDA1 | 2 | 2/5 | hypothesis | 12 V network voltage? (V) | raw/1000 [V] |  | value within the plausible range for this quantity during the scan, no other evidence ; changes between two reads ; the '12 V' readings of this ECU form three groups, see 220129 ; never followed live |
| FDA3 | 2 | 2/5 | hypothesis | 12 V network voltage? (V) | raw/100 [V] |  | value within the plausible range for this quantity during the scan, no other evidence ; the '12 V' readings of this ECU form three groups, see 220129 ; never followed live |
| 7006 | 1 | 1/5 | hypothesis | Temperature (°C) | raw-40 [°C] |  | value within the plausible range for this quantity during the scan, no other evidence |
| 7010 | 1 | 1/5 | hypothesis | Temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C | within the range of the temperatures read elsewhere ; after a charge, unplugged and with the ignition off, reads colder than the outside air ; during an AC charge with the ignition off, it still read exactly the same as while the car was ready, when the neighbouring temperatures had fallen: a default value, or not a temperature |
| 7011 | 1 | 1/5 | hypothesis | Temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C | within the range of the temperatures read elsewhere, no other evidence ; with the ignition off, reads colder than the outside air: a default value, or not a temperature |
| 707A | 1 | 1/5 | hypothesis | Electronics temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C | group 7079 to 7083 |
| 707F | 1 | 1/5 | hypothesis | Electronics temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C | group 7079 to 7083 |
| 7083 | 1 | 1/5 | hypothesis | Electronics temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C | group 7079 to 7083 |
| 7085 | 1 | 1/5 | hypothesis | Temperature (°C) | raw-40 [°C] |  | value within the plausible range for this quantity during the scan, no other evidence |

## Unknown (450)

| DID | Bytes | Remarks |
|---|---|---|
| 0116 | 2 | all zero in the standstill scan ; never followed live |
| 017D | 4 | never followed live |
| 01A2 | 4 | never followed live |
| 01E3 | 10 | all zero in the standstill scan ; never followed live |
| 01E4 | 40 | table or structure ; never followed live |
| 01E8 | 1 | never followed live |
| 01E9 | 1 | all zero in the standstill scan ; never followed live |
| 01F0 | 2 | all zero in the standstill scan ; never followed live |
| 01F5 | 2 | all zero in the standstill scan ; never followed live |
| 0239 | 1 | all zero in the standstill scan ; never followed live |
| 026B | 1 | all zero in the standstill scan ; never followed live |
| 0295 | 1 | never followed live |
| 029F | 1 | all zero in the standstill scan ; never followed live |
| 02D3 | 1 | never followed live |
| 0355 | 1 | all zero in the standstill scan ; never followed live |
| 037D | 1 | all zero in the standstill scan ; never followed live |
| 037E | 1 | never followed live |
| 03F5 | 1 | never followed live |
| 0445 | 1 | all zero in the standstill scan ; never followed live |
| 0447 | 1 | all zero in the standstill scan ; never followed live |
| 1002 | 1 | never followed live |
| 1003 | 1 | all zero in the standstill scan ; never followed live |
| 1004 | 1 | all zero in the standstill scan ; never followed live |
| 1005 | 1 | all zero in the standstill scan ; never followed live |
| 1006 | 1 | all zero in the standstill scan ; never followed live |
| 1007 | 1 | all zero in the standstill scan ; never followed live |
| 1008 | 1 | never followed live |
| 1009 | 1 | earlier reading as a temperature withdrawn: with the car cold and the ignition off, it reads far above all the other temperatures of this ECU |
| 100A | 1 | never followed live |
| 11C8 | 2 | all zero in the standstill scan ; never followed live |
| 11CD | 1 | all zero in the standstill scan ; never followed live |
| 11F4 | 1 | all zero in the standstill scan ; never followed live |
| 314C | 2 | all zero in the standstill scan ; never followed live |
| 3481 | 2 | never followed live |
| 7002 | 1 | all zero in the standstill scan ; never followed live |
| 7004 | 2 | all zero in the standstill scan ; never followed live |
| 7005 | 2 | never followed live |
| 7007 | 2 | all zero in the standstill scan ; never followed live |
| 7008 | 1 | never followed live |
| 7009 | 2 | all zero in the standstill scan ; never followed live |
| 700A | 1 | all zero in the standstill scan ; never followed live |
| 700B | 1 | all zero in the standstill scan ; never followed live |
| 700C | 1 | all zero in the standstill scan ; never followed live |
| 700D | 1 | all zero in the standstill scan ; never followed live |
| 700E | 1 | all zero in the standstill scan ; never followed live |
| 700F | 1 | all zero in the standstill scan ; never followed live |
| 7012 | 1 | all zero in the standstill scan ; never followed live |
| 7013 | 2 | never followed live |
| 7015 | 1 | all zero in the standstill scan ; never followed live |
| 7016 | 1 | all zero in the standstill scan ; never followed live |
| 7017 | 1 | all zero in the standstill scan ; never followed live |
| 7018 | 1 | all zero in the standstill scan ; never followed live |
| 7019 | 1 | never followed live |
| 701A | 1 | never followed live |
| 701B | 1 | never followed live |
| 701C | 1 | all zero in the standstill scan ; never followed live |
| 701D | 1 | never followed live |
| 701E | 2 | all zero in the standstill scan ; never followed live |
| 701F | 2 | all zero in the standstill scan ; never followed live |
| 7021 | 1 | all zero in the standstill scan ; never followed live |
| 7022 | 1 | never followed live |
| 7023 | 1 | never followed live |
| 7024 | 1 | all zero in the standstill scan ; never followed live |
| 7025 | 1 | all zero in the standstill scan ; never followed live |
| 7026 | 1 | all zero in the standstill scan ; never followed live |
| 7027 | 1 | never followed live |
| 7028 | 1 | never followed live |
| 7029 | 1 | all zero in the standstill scan ; never followed live |
| 702A | 2 | changes between two reads ; never followed live |
| 702B | 2 | never followed live |
| 702C | 1 | all zero in the standstill scan ; never followed live |
| 702D | 2 | changes between two reads ; never followed live |
| 702E | 2 | changes between two reads ; never followed live |
| 7031 | 2 | all zero in the standstill scan ; never followed live |
| 7032 | 2 | never followed live |
| 7033 | 2 | never followed live |
| 7034 | 2 | changes between two reads ; never followed live |
| 7036 | 2 | never followed live |
| 7037 | 2 | never followed live |
| 7038 | 4 | signed 32-bit integer, oscillates around zero between the two reads of the scan ; never followed live |
| 7039 | 4 | signed 32-bit integer, oscillates around zero between the two reads of the scan ; never followed live |
| 703A | 2 | changes between two reads ; never followed live |
| 703B | 2 | changes between two reads ; never followed live |
| 703C | 4 | signed 32-bit integer, oscillates around zero between the two reads of the scan ; never followed live |
| 703D | 4 | signed 32-bit integer, oscillates around zero between the two reads of the scan ; never followed live |
| 703E | 4 | signed 32-bit integer, oscillates around zero between the two reads of the scan ; never followed live |
| 703F | 4 | all zero in the standstill scan ; never followed live |
| 7041 | 2 | never followed live |
| 7042 | 4 | never followed live |
| 7043 | 4 | never followed live |
| 7044 | 2 | never followed live |
| 7045 | 2 | never followed live |
| 7046 | 4 | changes between two reads ; never followed live |
| 7047 | 4 | never followed live |
| 7048 | 2 | never followed live |
| 7049 | 4 | signed 32-bit integer, oscillates around zero between the two reads of the scan ; never followed live |
| 7052 | 2 | all zero in the standstill scan ; never followed live |
| 7053 | 2 | all zero in the standstill scan ; never followed live |
| 7054 | 4 | signed 32-bit integer, oscillates around zero between the two reads of the scan ; never followed live |
| 7055 | 2 | never followed live |
| 7056 | 2 | never followed live |
| 7057 | 2 | changes between two reads ; never followed live |
| 7058 | 1 | never followed live |
| 7059 | 1 | all zero in the standstill scan ; never followed live |
| 705A | 1 | all zero in the standstill scan ; never followed live |
| 705B | 1 | all zero in the standstill scan ; never followed live |
| 705C | 1 | all zero in the standstill scan ; never followed live |
| 705D | 1 | all zero in the standstill scan ; never followed live |
| 705E | 1 | all zero in the standstill scan ; never followed live |
| 705F | 1 | all zero in the standstill scan ; never followed live |
| 7061 | 1 | all zero in the standstill scan ; never followed live |
| 7062 | 1 | all zero in the standstill scan ; never followed live |
| 7063 | 1 | all zero in the standstill scan ; never followed live |
| 7064 | 1 | all zero in the standstill scan ; never followed live |
| 7065 | 2 | all zero in the standstill scan ; never followed live |
| 7066 | 2 | all zero in the standstill scan ; never followed live |
| 7067 | 2 | all zero in the standstill scan ; never followed live |
| 7068 | 2 | all zero in the standstill scan ; never followed live |
| 7069 | 2 | all zero in the standstill scan ; never followed live |
| 706C | 2 | never followed live |
| 7071 | 2 | never followed live |
| 7072 | 4 | all zero in the standstill scan ; never followed live |
| 7073 | 1 | all zero in the standstill scan ; never followed live |
| 7074 | 1 | never followed live |
| 7075 | 1 | never followed live |
| 7076 | 1 | never followed live |
| 7078 | 2 | never followed live |
| 707B | 1 | never followed live |
| 707C | 1 | never followed live |
| 707D | 1 | never followed live |
| 7081 | 1 | never followed live |
| 7084 | 1 | never followed live |
| 7086 | 5 | never followed live |
| 7087 | 4 | signed 32-bit integer, oscillates around zero between the two reads of the scan ; never followed live |
| 7088 | 4 | signed 32-bit integer, oscillates around zero between the two reads of the scan ; never followed live |
| 7089 | 4 | signed 32-bit integer, oscillates around zero between the two reads of the scan ; never followed live |
| 708A | 2 | all zero in the standstill scan ; never followed live |
| 708B | 2 | all zero in the standstill scan ; never followed live |
| 708C | 2 | never followed live |
| 708D | 2 | never followed live |
| 708E | 2 | all zero in the standstill scan ; never followed live |
| 708F | 1 | never followed live |
| 7090 | 1 | never followed live |
| 7093 | 2 | never followed live |
| 7094 | 1 | all zero in the standstill scan ; never followed live |
| 7095 | 2 | changes between two reads ; never followed live |
| 7096 | 4 | all zero in the standstill scan ; never followed live |
| 7097 | 4 | never followed live |
| 7098 | 2 | never followed live |
| 709C | 1 | all zero in the standstill scan ; never followed live |
| 70AA | 2 | all zero in the standstill scan ; never followed live |
| 70AB | 2 | all zero in the standstill scan ; never followed live |
| 7110 | 1 | all zero in the standstill scan ; never followed live |
| 7111 | 1 | all zero in the standstill scan ; never followed live |
| A0F1 | 280 | all 0xFF ; never followed live |
| A0F2 | 280 | all 0xFF ; never followed live |
| A0F3 | 280 | all 0xFF ; never followed live |
| A0F4 | 280 | all 0xFF ; never followed live |
| E005 | 2 | all zero in the standstill scan ; never followed live |
| E006 | 2 | all zero in the standstill scan ; never followed live |
| E007 | 2 | all zero in the standstill scan ; never followed live |
| E008 | 2 | all zero in the standstill scan ; never followed live |
| E015 | 36 | table or structure ; never followed live |
| E021 | 1 | all zero in the standstill scan ; never followed live |
| E022 | 1 | never followed live |
| E023 | 1 | all zero in the standstill scan ; never followed live |
| E024 | 2 | never followed live |
| E025 | 2 | changes between two reads ; never followed live |
| E026 | 2 | all zero in the standstill scan ; never followed live |
| E027 | 2 | never followed live |
| E028 | 2 | changes between two reads ; never followed live |
| E029 | 2 | changes between two reads ; never followed live |
| E02A | 2 | changes between two reads ; never followed live |
| E02B | 2 | changes between two reads ; never followed live |
| E02C | 2 | all zero in the standstill scan ; never followed live |
| E02D | 2 | changes between two reads ; never followed live |
| E02E | 2 | never followed live |
| E02F | 2 | never followed live |
| E030 | 2 | never followed live |
| E031 | 2 | never followed live |
| E032 | 2 | never followed live |
| E033 | 2 | all zero in the standstill scan ; never followed live |
| E034 | 2 | all zero in the standstill scan ; never followed live |
| E035 | 2 | never followed live |
| E036 | 2 | changes between two reads ; never followed live |
| E037 | 2 | changes between two reads ; never followed live |
| E038 | 2 | changes between two reads ; never followed live |
| E039 | 2 | never followed live |
| E03A | 2 | never followed live |
| E03B | 2 | changes between two reads ; never followed live |
| E070 | 1 | all zero in the standstill scan ; never followed live |
| E073 | 4 | never followed live |
| E101 | 1 | never followed live |
| E102 | 4 | changes between two reads ; never followed live |
| E103 | 4 | changes between two reads ; never followed live |
| E104 | 4 | never followed live |
| E105 | 4 | changes between two reads ; never followed live |
| E106 | 4 | changes between two reads ; never followed live |
| E107 | 4 | changes between two reads ; never followed live |
| E108 | 4 | changes between two reads ; never followed live |
| E109 | 4 | changes between two reads ; never followed live |
| E10A | 4 | changes between two reads ; never followed live |
| E10B | 2 | all zero in the standstill scan ; never followed live |
| E10C | 2 | all zero in the standstill scan ; never followed live |
| E10D | 2 | all zero in the standstill scan ; never followed live |
| E10E | 2 | all zero in the standstill scan ; never followed live |
| E10F | 2 | all zero in the standstill scan ; never followed live |
| E110 | 2 | all zero in the standstill scan ; never followed live |
| E111 | 2 | all zero in the standstill scan ; never followed live |
| E112 | 2 | all zero in the standstill scan ; never followed live |
| E113 | 2 | all zero in the standstill scan ; never followed live |
| E114 | 2 | all zero in the standstill scan ; never followed live |
| E115 | 2 | all zero in the standstill scan ; never followed live |
| E116 | 2 | changes between two reads ; never followed live |
| E117 | 2 | changes between two reads ; never followed live |
| E118 | 2 | changes between two reads ; never followed live |
| E119 | 2 | changes between two reads ; never followed live |
| E11A | 4 | changes between two reads ; never followed live |
| E11B | 2 | changes between two reads ; never followed live |
| E11C | 4 | changes between two reads ; never followed live |
| E11D | 4 | changes between two reads ; never followed live |
| E11E | 4 | changes between two reads ; never followed live |
| E11F | 2 | never followed live |
| E121 | 2 | never followed live |
| E122 | 2 | never followed live |
| E123 | 2 | never followed live |
| E124 | 2 | changes between two reads ; never followed live |
| E125 | 4 | all zero in the standstill scan ; never followed live |
| E126 | 4 | never followed live |
| E127 | 1 | all zero in the standstill scan ; never followed live |
| E128 | 1 | never followed live |
| E129 | 1 | all zero in the standstill scan ; never followed live |
| E12A | 1 | never followed live |
| E12B | 1 | all zero in the standstill scan ; never followed live |
| E12C | 1 | never followed live |
| E12D | 1 | never followed live |
| E12E | 1 | never followed live |
| E12F | 1 | never followed live |
| E130 | 1 | never followed live |
| E131 | 1 | all zero in the standstill scan ; never followed live |
| E132 | 1 | never followed live |
| E133 | 1 | never followed live |
| E134 | 4 | changes between two reads ; never followed live |
| E135 | 4 | changes between two reads ; never followed live |
| E138 | 4 | changes between two reads ; never followed live |
| E139 | 4 | never followed live |
| E13A | 4 | changes between two reads ; never followed live |
| E13B | 4 | changes between two reads ; never followed live |
| E13C | 2 | never followed live |
| E13D | 2 | all zero in the standstill scan ; never followed live |
| E13E | 2 | all zero in the standstill scan ; never followed live |
| E13F | 2 | changes between two reads ; never followed live |
| E141 | 2 | changes between two reads ; never followed live |
| E142 | 2 | changes between two reads ; never followed live |
| E143 | 2 | all zero in the standstill scan ; never followed live |
| E144 | 2 | all zero in the standstill scan ; never followed live |
| E145 | 2 | never followed live |
| E146 | 4 | changes between two reads ; never followed live |
| E147 | 4 | changes between two reads ; never followed live |
| E148 | 4 | changes between two reads ; never followed live |
| E149 | 4 | changes between two reads ; never followed live |
| E14A | 4 | all zero in the standstill scan ; never followed live |
| E14B | 1 | never followed live |
| E14C | 4 | changes between two reads ; never followed live |
| E14D | 4 | changes between two reads ; never followed live |
| E14E | 4 | changes between two reads ; never followed live |
| E14F | 4 | changes between two reads ; never followed live |
| E150 | 1 | all zero in the standstill scan ; never followed live |
| E151 | 2 | changes between two reads ; never followed live |
| E152 | 2 | changes between two reads ; never followed live |
| E153 | 2 | never followed live |
| E154 | 2 | never followed live |
| E155 | 2 | never followed live |
| E156 | 2 | never followed live |
| E157 | 2 | never followed live |
| E158 | 2 | never followed live |
| E159 | 2 | never followed live |
| E15A | 2 | never followed live |
| E15B | 2 | never followed live |
| E15C | 2 | never followed live |
| E15D | 2 | never followed live |
| E15E | 2 | never followed live |
| E15F | 2 | never followed live |
| E161 | 2 | never followed live |
| E162 | 2 | changes between two reads ; never followed live |
| E163 | 2 | changes between two reads ; never followed live |
| E164 | 2 | changes between two reads ; never followed live |
| E165 | 4 | never followed live |
| E167 | 2 | changes between two reads ; never followed live |
| E168 | 2 | changes between two reads ; never followed live |
| E169 | 2 | changes between two reads ; never followed live |
| E16A | 2 | never followed live |
| E16B | 2 | changes between two reads ; never followed live |
| E16C | 2 | changes between two reads ; never followed live |
| E16D | 2 | all zero in the standstill scan ; never followed live |
| E16F | 4 | never followed live |
| E170 | 4 | changes between two reads ; never followed live |
| E171 | 4 | changes between two reads ; never followed live |
| E172 | 1 | never followed live |
| E173 | 1 | never followed live |
| E174 | 1 | all zero in the standstill scan ; never followed live |
| E175 | 1 | never followed live |
| E176 | 1 | never followed live |
| E177 | 2 | changes between two reads ; never followed live |
| E178 | 2 | changes between two reads ; never followed live |
| E179 | 2 | changes between two reads ; never followed live |
| E17A | 2 | never followed live |
| E17B | 1 | never followed live |
| E17C | 2 | all zero in the standstill scan ; never followed live |
| E17D | 4 | changes between two reads ; never followed live |
| E17E | 2 | all zero in the standstill scan ; never followed live |
| E17F | 2 | all zero in the standstill scan ; never followed live |
| E181 | 8 | never followed live |
| E182 | 4 | changes between two reads ; never followed live |
| E183 | 4 | changes between two reads ; never followed live |
| E184 | 1 | all zero in the standstill scan ; never followed live |
| E185 | 4 | changes between two reads ; never followed live |
| E186 | 4 | changes between two reads ; never followed live |
| E187 | 4 | changes between two reads ; never followed live |
| E188 | 4 | changes between two reads ; never followed live |
| E189 | 4 | all zero in the standstill scan ; never followed live |
| E18A | 4 | never followed live |
| E18B | 4 | never followed live |
| E18C | 4 | all zero in the standstill scan ; never followed live |
| E18D | 4 | all zero in the standstill scan ; never followed live |
| E18E | 4 | all zero in the standstill scan ; never followed live |
| E18F | 4 | all zero in the standstill scan ; never followed live |
| E190 | 4 | all zero in the standstill scan ; never followed live |
| E191 | 4 | all zero in the standstill scan ; never followed live |
| E192 | 4 | all zero in the standstill scan ; never followed live |
| E193 | 4 | changes between two reads ; never followed live |
| E194 | 4 | all zero in the standstill scan ; never followed live |
| E195 | 4 | all zero in the standstill scan ; never followed live |
| E196 | 8 | never followed live |
| EBF9 | 2 | all zero in the standstill scan ; never followed live |
| EBFA | 1 | never followed live |
| EBFB | 4 | all zero in the standstill scan ; never followed live |
| EBFC | 4 | all zero in the standstill scan ; never followed live |
| EBFD | 4 | changes between two reads ; never followed live |
| EBFE | 2300 | truncated in the scan: only its first 3 bytes were read |
| EBFF | 1 | never followed live |
| F062 | 1 | all 0xFF ; never followed live |
| F075 | 20 | constant text of the model, 'INV-ECHO' ; never followed live |
| F0AB | 6 | all zero in the standstill scan ; never followed live |
| FD01 | 256 | table or structure ; never followed live |
| FD02 | 256 | table or structure ; never followed live |
| FD06 | 2 | never followed live |
| FD07 | 2 | never followed live |
| FD08 | 2 | never followed live |
| FD09 | 2 | never followed live |
| FD0A | 20 | ASCII string ; never followed live |
| FD0D | 1 | all zero in the standstill scan ; never followed live |
| FD0E | 2 | all zero in the standstill scan ; never followed live |
| FD0F | 2 | all zero in the standstill scan ; never followed live |
| FD10 | 2 | never followed live |
| FD16 | 2 | never followed live |
| FD17 | 2 | changes between two reads ; never followed live |
| FD18 | 2 | changes between two reads ; never followed live |
| FD19 | 2 | changes between two reads ; never followed live |
| FD1A | 2 | never followed live |
| FD1C | 2 | changes between two reads ; never followed live |
| FD1E | 2 | all zero in the standstill scan ; never followed live |
| FD1F | 2 | all zero in the standstill scan ; never followed live |
| FD21 | 2 | earlier reading as the user state of charge withdrawn: with a full battery it reads far above 100 % ; changes between two reads |
| FD22 | 2 | all zero in the standstill scan ; never followed live |
| FD23 | 2 | all zero in the standstill scan ; never followed live |
| FD24 | 2 | all zero in the standstill scan ; never followed live |
| FD25 | 2 | all zero in the standstill scan ; never followed live |
| FD26 | 2 | all zero in the standstill scan ; never followed live |
| FD27 | 2 | all zero in the standstill scan ; never followed live |
| FD28 | 2 | all zero in the standstill scan ; never followed live |
| FD29 | 1 | all zero in the standstill scan ; never followed live |
| FD2A | 2 | all zero in the standstill scan ; never followed live |
| FD2B | 2 | all zero in the standstill scan ; never followed live |
| FD2C | 1 | all zero in the standstill scan ; never followed live |
| FD2D | 1 | all zero in the standstill scan ; never followed live |
| FD2E | 2 | all zero in the standstill scan ; never followed live |
| FD2F | 2 | all zero in the standstill scan ; never followed live |
| FD30 | 2 | all zero in the standstill scan ; never followed live |
| FD31 | 1 | never followed live |
| FD32 | 1 | never followed live |
| FD33 | 2 | never followed live |
| FD34 | 2 | changes between two reads ; never followed live |
| FD35 | 2 | changes between two reads ; never followed live |
| FD3A | 1 | all zero in the standstill scan ; never followed live |
| FD3D | 1 | all zero in the standstill scan ; never followed live |
| FD40 | 2 | changes between two reads ; never followed live |
| FD43 | 1 | never followed live |
| FD47 | 2 | all zero in the standstill scan ; never followed live |
| FD4A | 1 | all zero in the standstill scan ; never followed live |
| FD4D | 1 | all zero in the standstill scan ; never followed live |
| FD51 | 1 | all zero in the standstill scan ; never followed live |
| FD52 | 1 | all zero in the standstill scan ; never followed live |
| FD58 | 2 | never followed live |
| FD5F | 2 | all zero in the standstill scan ; never followed live |
| FD60 | 2 | all zero in the standstill scan ; never followed live |
| FD61 | 2 | all zero in the standstill scan ; never followed live |
| FD65 | 2 | never followed live |
| FD66 | 1 | all zero in the standstill scan ; never followed live |
| FD67 | 52 | all zero in the standstill scan ; never followed live |
| FD68 | 848 | truncated in the scan: start and end read, middle missing ; a header, then zeros: not decoded |
| FD69 | 10 | table or structure ; never followed live |
| FD6A | 2 | changes between two reads ; never followed live |
| FD6B | 2 | changes between two reads ; never followed live |
| FD6C | 2 | never followed live |
| FD6D | 2 | changes between two reads ; never followed live |
| FD6E | 2 | changes between two reads ; never followed live |
| FD6F | 2 | all zero in the standstill scan ; never followed live |
| FD70 | 2 | changes between two reads ; never followed live |
| FD71 | 2 | never followed live |
| FD73 | 2 | never followed live |
| FD74 | 2 | never followed live |
| FD77 | 2 | never followed live |
| FD78 | 1 | all zero in the standstill scan ; never followed live |
| FD79 | 4 | all zero in the standstill scan ; never followed live |
| FD7A | 4 | never followed live |
| FD7B | 4 | never followed live |
| FD7C | 4 | never followed live |
| FD7D | 4 | never followed live |
| FD7E | 2 | all zero in the standstill scan ; never followed live |
| FD80 | 4 | earlier reading as a mask of supported DIDs withdrawn: it does not announce the DIDs that answered ; never followed live |
| FD81 | 4 | never followed live |
| FD82 | 4 | never followed live |
| FD83 | 4 | all zero in the standstill scan ; never followed live |
| FD88 | 2 | never followed live |
| FD8A | 1 | never followed live |
| FD8C | 2 | changes between two reads ; never followed live |
| FD8D | 2 | changes between two reads ; never followed live |
| FD8E | 1 | all zero in the standstill scan ; never followed live |
| FD8F | 4 | all zero in the standstill scan ; never followed live |
| FD90 | 2 | all zero in the standstill scan ; never followed live |
| FD91 | 2 | all zero in the standstill scan ; never followed live |
| FD92 | 1 | all zero in the standstill scan ; never followed live |
| FD94 | 2 | never followed live |
| FD95 | 1 | never followed live |
| FD96 | 2 | never followed live |
| FD97 | 2 | never followed live |
| FDA0 | 2 | all zero in the standstill scan ; never followed live |
| FDA2 | 2 | changes between two reads ; never followed live |
| FDA4 | 2 | never followed live |
| FDA5 | 2 | all zero in the standstill scan ; never followed live |
| FDA6 | 2 | changes between two reads ; never followed live |
| FDA7 | 2 | never followed live |
| FDF3 | 2 | never followed live |
| FDF4 | 2 | changes between two reads ; never followed live |
| FDF5 | 2 | all zero in the standstill scan ; never followed live |
| FDF6 | 2 | changes between two reads ; never followed live |
| FDF7 | 1 | never followed live |
| FDF8 | 2 | all zero in the standstill scan ; never followed live |
| FDF9 | 2 | all zero in the standstill scan ; never followed live |
