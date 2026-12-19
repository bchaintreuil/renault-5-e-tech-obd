# ECU 0xDF: Traction inverter (Vitesco)

Request `18DADFF1`, response `18DAF1DF`, UDS service `22`. Network name (`F011`): `RVITESPEB2`.

663 DIDs answer: 170 identified, 44 probable, 449 unknown.

Generated from [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) by `tools/build_sheets.py`. Do not edit by hand. No value read on the car is published: the *Example* column holds made-up raw values that only illustrate the formula.

French version: [ecu-df-inverter.md](../../fr/pids/ecu-df-inverter.md)

## Identified (170)

| DID | Bytes | Confidence | Meaning | Decoding | Example | Evidence and remarks |
|---|---|---|---|---|---|---|
| 0100 | 4 | 5/5 | Mask of supported DIDs 0101 to 0120 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 0120 | 4 | 5/5 | Mask of supported DIDs 0121 to 0140 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 0140 | 4 | 5/5 | Mask of supported DIDs 0141 to 0160 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 0160 | 4 | 5/5 | Mask of supported DIDs 0161 to 0180 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 0180 | 4 | 5/5 | Mask of supported DIDs 0181 to 01A0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 01A0 | 4 | 5/5 | Mask of supported DIDs 01A1 to 01C0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 01C0 | 4 | 5/5 | Mask of supported DIDs 01C1 to 01E0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 01E0 | 4 | 5/5 | Mask of supported DIDs 01E1 to 0200 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 0200 | 4 | 5/5 | Mask of supported DIDs 0201 to 0220 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 0220 | 4 | 5/5 | Mask of supported DIDs 0221 to 0240 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 0240 | 4 | 5/5 | Mask of supported DIDs 0241 to 0260 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 0260 | 4 | 5/5 | Mask of supported DIDs 0261 to 0280 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 0280 | 4 | 5/5 | Mask of supported DIDs 0281 to 02A0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 02A0 | 4 | 5/5 | Mask of supported DIDs 02A1 to 02C0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 02C0 | 4 | 5/5 | Mask of supported DIDs 02C1 to 02E0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 02E0 | 4 | 5/5 | Mask of supported DIDs 02E1 to 0300 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 0300 | 4 | 5/5 | Mask of supported DIDs 0301 to 0320 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 0320 | 4 | 5/5 | Mask of supported DIDs 0321 to 0340 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 0340 | 4 | 5/5 | Mask of supported DIDs 0341 to 0360 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 0360 | 4 | 5/5 | Mask of supported DIDs 0361 to 0380 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 0380 | 4 | 5/5 | Mask of supported DIDs 0381 to 03A0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 03A0 | 4 | 5/5 | Mask of supported DIDs 03A1 to 03C0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 03C0 | 4 | 5/5 | Mask of supported DIDs 03C1 to 03E0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 03E0 | 4 | 5/5 | Mask of supported DIDs 03E1 to 0400 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 0400 | 4 | 5/5 | Mask of supported DIDs 0401 to 0420 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 0420 | 4 | 5/5 | Mask of supported DIDs 0421 to 0440 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 0440 | 4 | 5/5 | Mask of supported DIDs 0441 to 0460 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 1000 | 4 | 5/5 | Mask of supported DIDs 1001 to 1020 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 1020 | 4 | 5/5 | Mask of supported DIDs 1021 to 1040 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 1040 | 4 | 5/5 | Mask of supported DIDs 1041 to 1060 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 1060 | 4 | 5/5 | Mask of supported DIDs 1061 to 1080 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 1080 | 4 | 5/5 | Mask of supported DIDs 1081 to 10A0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 10A0 | 4 | 5/5 | Mask of supported DIDs 10A1 to 10C0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 10C0 | 4 | 5/5 | Mask of supported DIDs 10C1 to 10E0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 10E0 | 4 | 5/5 | Mask of supported DIDs 10E1 to 1100 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 1100 | 4 | 5/5 | Mask of supported DIDs 1101 to 1120 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 1120 | 4 | 5/5 | Mask of supported DIDs 1121 to 1140 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 1140 | 4 | 5/5 | Mask of supported DIDs 1141 to 1160 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 1160 | 4 | 5/5 | Mask of supported DIDs 1161 to 1180 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 1180 | 4 | 5/5 | Mask of supported DIDs 1181 to 11A0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 11A0 | 4 | 5/5 | Mask of supported DIDs 11A1 to 11C0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 11C0 | 4 | 5/5 | Mask of supported DIDs 11C1 to 11E0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 11E0 | 4 | 5/5 | Mask of supported DIDs 11E1 to 1200 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 1200 | 4 | 5/5 | Mask of supported DIDs 1201 to 1220 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 1220 | 4 | 5/5 | Mask of supported DIDs 1221 to 1240 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 2000 | 4 | 5/5 | Mask of supported DIDs 2001 to 2020 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 2020 | 4 | 5/5 | Mask of supported DIDs 2021 to 2040 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 2040 | 4 | 5/5 | Mask of supported DIDs 2041 to 2060 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 2060 | 4 | 5/5 | Mask of supported DIDs 2061 to 2080 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 2080 | 4 | 5/5 | Mask of supported DIDs 2081 to 20A0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 20A0 | 4 | 5/5 | Mask of supported DIDs 20A1 to 20C0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 20C0 | 4 | 5/5 | Mask of supported DIDs 20C1 to 20E0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 20E0 | 4 | 5/5 | Mask of supported DIDs 20E1 to 2100 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 2100 | 4 | 5/5 | Mask of supported DIDs 2101 to 2120 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 2120 | 4 | 5/5 | Mask of supported DIDs 2121 to 2140 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 2140 | 4 | 5/5 | Mask of supported DIDs 2141 to 2160 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 2160 | 4 | 5/5 | Mask of supported DIDs 2161 to 2180 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 3000 | 4 | 5/5 | Mask of supported DIDs 3001 to 3020 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 3020 | 4 | 5/5 | Mask of supported DIDs 3021 to 3040 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 3040 | 4 | 5/5 | Mask of supported DIDs 3041 to 3060 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 3060 | 4 | 5/5 | Mask of supported DIDs 3061 to 3080 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 3080 | 4 | 5/5 | Mask of supported DIDs 3081 to 30A0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 30A0 | 4 | 5/5 | Mask of supported DIDs 30A1 to 30C0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 30C0 | 4 | 5/5 | Mask of supported DIDs 30C1 to 30E0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 30E0 | 4 | 5/5 | Mask of supported DIDs 30E1 to 3100 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 3100 | 4 | 5/5 | Mask of supported DIDs 3101 to 3120 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 3120 | 4 | 5/5 | Mask of supported DIDs 3121 to 3140 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 3140 | 4 | 5/5 | Mask of supported DIDs 3141 to 3160 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 3160 | 4 | 5/5 | Mask of supported DIDs 3161 to 3180 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 3180 | 4 | 5/5 | Mask of supported DIDs 3181 to 31A0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 31A0 | 4 | 5/5 | Mask of supported DIDs 31A1 to 31C0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 31C0 | 4 | 5/5 | Mask of supported DIDs 31C1 to 31E0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 31E0 | 4 | 5/5 | Mask of supported DIDs 31E1 to 3200 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 3480 | 4 | 5/5 | Mask of supported DIDs 3481 to 34A0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 4000 | 4 | 5/5 | Mask of supported DIDs 4001 to 4020 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 4020 | 4 | 5/5 | Mask of supported DIDs 4021 to 4040 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 4040 | 4 | 5/5 | Mask of supported DIDs 4041 to 4060 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 4060 | 4 | 5/5 | Mask of supported DIDs 4061 to 4080 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 4080 | 4 | 5/5 | Mask of supported DIDs 4081 to 40A0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 40A0 | 4 | 5/5 | Mask of supported DIDs 40A1 to 40C0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 40C0 | 4 | 5/5 | Mask of supported DIDs 40C1 to 40E0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 40E0 | 4 | 5/5 | Mask of supported DIDs 40E1 to 4100 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 4100 | 4 | 5/5 | Mask of supported DIDs 4101 to 4120 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 4120 | 4 | 5/5 | Mask of supported DIDs 4121 to 4140 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 4140 | 4 | 5/5 | Mask of supported DIDs 4141 to 4160 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 4160 | 4 | 5/5 | Mask of supported DIDs 4161 to 4180 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 4180 | 4 | 5/5 | Mask of supported DIDs 4181 to 41A0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 41A0 | 4 | 5/5 | Mask of supported DIDs 41A1 to 41C0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 41C0 | 4 | 5/5 | Mask of supported DIDs 41C1 to 41E0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 41E0 | 4 | 5/5 | Mask of supported DIDs 41E1 to 4200 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 4200 | 4 | 5/5 | Mask of supported DIDs 4201 to 4220 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 5000 | 4 | 5/5 | Mask of supported DIDs 5001 to 5020 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 5020 | 4 | 5/5 | Mask of supported DIDs 5021 to 5040 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 6000 | 4 | 5/5 | Mask of supported DIDs 6001 to 6020 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 6020 | 4 | 5/5 | Mask of supported DIDs 6021 to 6040 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 6040 | 4 | 5/5 | Mask of supported DIDs 6041 to 6060 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 6060 | 4 | 5/5 | Mask of supported DIDs 6061 to 6080 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 6080 | 4 | 5/5 | Mask of supported DIDs 6081 to 60A0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 7000 | 4 | 5/5 | Mask of supported DIDs 7001 to 7020 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 7020 | 4 | 5/5 | Mask of supported DIDs 7021 to 7040 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 7040 | 4 | 5/5 | Mask of supported DIDs 7041 to 7060 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 7060 | 4 | 5/5 | Mask of supported DIDs 7061 to 7080 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 7080 | 4 | 5/5 | Mask of supported DIDs 7081 to 70A0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 7100 | 4 | 5/5 | Mask of supported DIDs 7101 to 7120 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 8000 | 4 | 5/5 | Mask of supported DIDs 8001 to 8020 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 8020 | 4 | 5/5 | Mask of supported DIDs 8021 to 8040 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 8040 | 4 | 5/5 | Mask of supported DIDs 8041 to 8060 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 8060 | 4 | 5/5 | Mask of supported DIDs 8061 to 8080 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 8080 | 4 | 5/5 | Mask of supported DIDs 8081 to 80A0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 80A0 | 4 | 5/5 | Mask of supported DIDs 80A1 to 80C0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 80C0 | 4 | 5/5 | Mask of supported DIDs 80C1 to 80E0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 80E0 | 4 | 5/5 | Mask of supported DIDs 80E1 to 8100 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 8100 | 4 | 5/5 | Mask of supported DIDs 8101 to 8120 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 8120 | 4 | 5/5 | Mask of supported DIDs 8121 to 8140 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 8140 | 4 | 5/5 | Mask of supported DIDs 8141 to 8160 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| 8160 | 4 | 5/5 | Mask of supported DIDs 8161 to 8180 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| A0E0 | 4 | 5/5 | Mask of supported DIDs A0E1 to A100 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| A100 | 4 | 5/5 | Mask of supported DIDs A101 to A120 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| E000 | 4 | 5/5 | Mask of supported DIDs E001 to E020 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| E100 | 4 | 5/5 | Mask of supported DIDs E101 to E120 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| E120 | 4 | 5/5 | Mask of supported DIDs E121 to E140 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| E140 | 4 | 5/5 | Mask of supported DIDs E141 to E160 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| E160 | 4 | 5/5 | Mask of supported DIDs E161 to E180 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| E180 | 4 | 5/5 | Mask of supported DIDs E181 to E1A0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| EB00 | 4 | 5/5 | Mask of supported DIDs EB01 to EB20 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| EBE0 | 4 | 5/5 | Mask of supported DIDs EBE1 to EC00 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| F180 | 32 | 5/5 | bootSoftwareIdentification | .VitescoBoot-FS_REH00_0L0_725 |  | ISO 14229 standard DID |
| F182 | 10 | 5/5 | applicationDataIdentification |  |  | ISO 14229 standard DID |
| F186 | 1 | 5/5 | activeDiagnosticSession |  |  | ISO 14229 standard DID |
| F187 | 10 | 5/5 | vehicleManufacturerSparePartNumber (part number) | 291A51801R |  | ISO 14229 standard DID |
| F188 | 10 | 5/5 | vehicleManufacturerECUSoftwareNumber | 291D71598R |  | ISO 14229 standard DID |
| F18A | 10 | 5/5 | systemSupplierIdentifier (supplier) | Vitesco_ES |  | ISO 14229 standard DID |
| F18C | 20 | 5/5 | ECUSerialNumber |  |  | ISO 14229 standard DID |
| F18E | 10 | 5/5 | vehicleManufacturerKitAssemblyPartNumber |  |  | ISO 14229 standard DID |
| F190 | 17 | 5/5 | VIN |  |  | ISO 14229 standard DID |
| F191 | 10 | 5/5 | vehicleManufacturerECUHardwareNumber | 291A53019R |  | ISO 14229 standard DID |
| F194 | 10 | 5/5 | systemSupplierECUSoftwareNumber | E001 |  | ISO 14229 standard DID |
| F195 | 32 | 5/5 | systemSupplierECUSoftwareVersionNumber | 7500 |  | ISO 14229 standard DID |
| F196 | 10 | 5/5 | exhaustRegulationOrTypeApprovalNumber | HMLGT5462R |  | ISO 14229 standard DID |
| F197 | 32 | 5/5 | systemNameOrEngineType | DMCM-DriveMotorCtrl |  | ISO 14229 standard DID |
| F40D | 1 | 5/5 | OBD PID $0D: vehicle speed (km/h) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; value consistent with the other ECUs |
| F442 | 2 | 5/5 | OBD PID $42: control module voltage (V, raw/1000) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; value consistent with the other ECUs ; changes between two reads |
| F4A6 | 4 | 5/5 | OBD PID $A6: odometer (km, raw/10) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; value consistent with the other ECUs |
| FD80 | 4 | 5/5 | Mask of supported DIDs FD81 to FDA0 |  |  | verified: the 135 masks of this ECU announce exactly the DIDs that answered |
| F400 | 4 | 4/5 | OBD PID $00: supported PIDs 01-20 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F401 | 4 | 4/5 | OBD PID $01: monitor status since DTCs cleared |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F402 | 2 | 4/5 | OBD PID $02: DTC that caused the freeze frame |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F41C | 1 | 4/5 | OBD PID $1C: OBD standard of the vehicle |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F41F | 2 | 4/5 | OBD PID $1F: run time since start (s) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F420 | 4 | 4/5 | OBD PID $20: supported PIDs 21-40 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F421 | 2 | 4/5 | OBD PID $21: distance travelled with MIL on (km) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F430 | 1 | 4/5 | OBD PID $30: warm-ups since DTCs cleared |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F431 | 2 | 4/5 | OBD PID $31: distance since DTCs cleared (km) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F440 | 4 | 4/5 | OBD PID $40: supported PIDs 41-60 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F441 | 4 | 4/5 | OBD PID $41: monitor status, this drive cycle |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F449 | 1 | 4/5 | OBD PID $49: accelerator pedal position D (%, raw/2.55) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F44A | 1 | 4/5 | OBD PID $4A: accelerator pedal position E (%, raw/2.55) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F44D | 2 | 4/5 | OBD PID $4D: run time with MIL on (min) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F44E | 2 | 4/5 | OBD PID $4E: time since DTCs cleared (min) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F460 | 4 | 4/5 | OBD PID $60: supported PIDs 61-80 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F480 | 4 | 4/5 | OBD PID $80: supported PIDs 81-A0 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F491 | 5 | 4/5 | OBD PID $91: PID $91 (J1979DA, not decoded) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F4A0 | 4 | 4/5 | OBD PID $A0: supported PIDs A1-C0 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F4C0 | 4 | 4/5 | OBD PID $C0: supported PIDs C1-E0 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F800 | 4 | 4/5 | OBD InfoType $00: supported InfoTypes |  |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) |
| F802 | 18 | 4/5 | OBD InfoType $02: VIN |  |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) |
| F804 | 81 | 4/5 | OBD InfoType $04: calibration identifiers (CALID) | 291D71598R |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) |
| F806 | 21 | 4/5 | OBD InfoType $06: calibration verification numbers (CVN) |  |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) |
| F80A | 21 | 4/5 | OBD InfoType $0A: ECU name | DMCM-DriveMotorCtrl |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) |
| F80F | 18 | 4/5 | OBD InfoType $0F: type approval number |  |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) |

## Probable (44)

| DID | Bytes | Confidence | Meaning | Decoding | Example | Evidence and remarks |
|---|---|---|---|---|---|---|
| 015A | 4 | 4/5 | Absolute time since first power-up (min) | raw-0xFF800000 [min] |  | same DID on the HEVC ; offset equal to the time elapsed between the two scans |
| 015B | 4 | 4/5 | Absolute time since first power-up (s) | raw-0x80000000 [s] |  | same DID on the HEVC ; offset equal to the time elapsed between the two scans |
| F010 | 16 | 4/5 | Fingerprint (programming fingerprint) |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F011 | 10 | 4/5 | IndexSrvData (name of the ECU diagnostic database) | RVITESPEB2 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F012 | 10 | 4/5 | Manufacturer software number (Ref C) | 291D71598R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F0D0 | 3 | 4/5 | Vehicle odometer (km) | raw [km] | 0x003039 -> 12345 km | equals the odometer |
| F0D1 | 1 | 4/5 | Cycle count (fault-related counter) |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A0 | 1 | 4/5 | diagnosticVersion | 20 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A1 | 10 | 4/5 | Part number (Nissan variant) | 291A51801R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A2 | 10 | 4/5 | Configuration file reference |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| 0129 | 2 | 3/5 | 12 V network voltage (V) | raw/100 [V] | 0x0546 -> 13.5 V | same DID on the HEVC ; changes between two reads |
| 0159 | 2 | 3/5 | 12 V network voltage, measurement no. 2 (V) | raw/100 [V] | 0x0546 -> 13.5 V | same DID on the HEVC ; changes between two reads |
| 7091 | 2 | 3/5 | HV voltage on the inverter side (V) | raw/10 [V] | 0x0E10 -> 360 V | within about 1 V of the BMS pack voltage |
| E136 | 4 | 3/5 | HV voltage as an IEEE 754 float32 (V)? | float32 big-endian [V] |  | decoded as a float, equals the HV voltage read elsewhere at the same time; to be checked while driving; the other 4-byte DIDs of the E1xx range may be floats too |
| E137 | 4 | 3/5 | HV voltage as an IEEE 754 float32 (V)? | float32 big-endian [V] |  | decoded as a float, equals the HV voltage read elsewhere at the same time; to be checked while driving |
| F000 | 4 | 3/5 | DIDs supported in range [$F001 - $F020] |  |  | same DID named in CanZE (EVC-HCM-VCM) |
| F013 | 10 | 3/5 | Secondary Operational Reference |  |  | same DID named in CanZE (ABS-VDC) |
| F0A5 | 1 | 3/5 | FOTA cancel counter |  |  | same DID named in CanZE (LBC2) |
| F0D3 | 3 | 3/5 | Display_Temperature |  |  | same DID named in CanZE (MIU) |
| F816 | 17 | 3/5 | OBD InfoType $16 (SAE J1979-2 usage counters, not decoded) |  |  | F8xx range mirrors the OBD InfoTypes |
| F880 | 4 | 3/5 | OBD InfoType $80 (SAE J1979-2 usage counters, not decoded) |  |  | F8xx range mirrors the OBD InfoTypes |
| F88D | 16 | 3/5 | OBD InfoType $8D (SAE J1979-2 usage counters, not decoded) |  |  | F8xx range mirrors the OBD InfoTypes |
| F896 | 8 | 3/5 | OBD InfoType $96 (SAE J1979-2 usage counters, not decoded) |  |  | F8xx range mirrors the OBD InfoTypes |
| 7092 | 2 | 2/5 | HV voltage, measurement no. 2 (V) | raw/10 [V] | 0x0E10 -> 360 V | close to 7091 |
| E166 | 2 | 2/5 | 12 V network voltage (V) | raw/1000 |  | value within the plausible range for this quantity during the scan, no other evidence ; changes between two reads |
| E16E | 2 | 2/5 | 12 V network voltage (V) | raw/1000 |  | value within the plausible range for this quantity during the scan, no other evidence ; changes between two reads |
| FD21 | 2 | 2/5 | User SOC (%) | raw/100 |  | value within the plausible range for this quantity during the scan, no other evidence ; changes between two reads |
| FD45 | 2 | 2/5 | 12 V network voltage (V) | raw/100 |  | value within the plausible range for this quantity during the scan, no other evidence ; changes between two reads |
| FD55 | 2 | 2/5 | 12 V network voltage (V) | raw/1000 |  | value within the plausible range for this quantity during the scan, no other evidence |
| FD76 | 2 | 2/5 | 12 V network voltage (V) | raw/100 |  | value within the plausible range for this quantity during the scan, no other evidence |
| FD7F | 2 | 2/5 | 12 V network voltage (V) | raw/1000 |  | value within the plausible range for this quantity during the scan, no other evidence |
| FDA1 | 2 | 2/5 | 12 V network voltage (V) | raw/1000 |  | value within the plausible range for this quantity during the scan, no other evidence ; changes between two reads |
| FDA3 | 2 | 2/5 | 12 V network voltage (V) | raw/100 |  | value within the plausible range for this quantity during the scan, no other evidence |
| 1009 | 1 | 1/5 | Temperature (°C) | raw-40 |  | value within the plausible range for this quantity during the scan, no other evidence |
| 7006 | 1 | 1/5 | Temperature (°C) | raw-40 |  | value within the plausible range for this quantity during the scan, no other evidence |
| 7010 | 1 | 1/5 | Temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C | within the range of the temperatures read elsewhere |
| 7011 | 1 | 1/5 | Temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C |  |
| 7079 | 1 | 1/5 | Electronics temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C | group 7079 to 7083, in a plausible temperature range |
| 707A | 1 | 1/5 | Electronics temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C | group 7079 to 7083 |
| 707E | 1 | 1/5 | Electronics temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C | group 7079 to 7083 |
| 707F | 1 | 1/5 | Electronics temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C | group 7079 to 7083 |
| 7082 | 1 | 1/5 | Electronics temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C | group 7079 to 7083 |
| 7083 | 1 | 1/5 | Electronics temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C | group 7079 to 7083 |
| 7085 | 1 | 1/5 | Temperature (°C) | raw-40 |  | value within the plausible range for this quantity during the scan, no other evidence |

## Unknown (449)

| DID | Bytes | Remarks |
|---|---|---|
| 0116 | 2 | all zero in the standstill scan |
| 017D | 4 |  |
| 01A2 | 4 |  |
| 01E3 | 10 | all zero in the standstill scan |
| 01E4 | 40 | table or structure |
| 01E8 | 1 |  |
| 01E9 | 1 | all zero in the standstill scan |
| 01F0 | 2 | all zero in the standstill scan |
| 01F5 | 2 | all zero in the standstill scan |
| 0239 | 1 | all zero in the standstill scan |
| 026B | 1 | all zero in the standstill scan |
| 0295 | 1 |  |
| 029F | 1 | all zero in the standstill scan |
| 02D3 | 1 |  |
| 0355 | 1 | all zero in the standstill scan |
| 037D | 1 | all zero in the standstill scan |
| 037E | 1 |  |
| 03F5 | 1 |  |
| 0445 | 1 | all zero in the standstill scan |
| 0447 | 1 | all zero in the standstill scan |
| 1002 | 1 |  |
| 1003 | 1 | all zero in the standstill scan |
| 1004 | 1 | all zero in the standstill scan |
| 1005 | 1 | all zero in the standstill scan |
| 1006 | 1 | all zero in the standstill scan |
| 1007 | 1 | all zero in the standstill scan |
| 1008 | 1 |  |
| 100A | 1 |  |
| 11C8 | 2 | all zero in the standstill scan |
| 11CD | 1 | all zero in the standstill scan |
| 11F4 | 1 | all zero in the standstill scan |
| 314C | 2 | all zero in the standstill scan |
| 3481 | 2 |  |
| 7002 | 1 | all zero in the standstill scan |
| 7004 | 2 | all zero in the standstill scan |
| 7005 | 2 |  |
| 7007 | 2 | all zero in the standstill scan |
| 7008 | 1 |  |
| 7009 | 2 | all zero in the standstill scan |
| 700A | 1 | all zero in the standstill scan |
| 700B | 1 | all zero in the standstill scan |
| 700C | 1 | all zero in the standstill scan |
| 700D | 1 | all zero in the standstill scan |
| 700E | 1 | all zero in the standstill scan |
| 700F | 1 | all zero in the standstill scan |
| 7012 | 1 | all zero in the standstill scan |
| 7013 | 2 |  |
| 7015 | 1 | all zero in the standstill scan |
| 7016 | 1 | all zero in the standstill scan |
| 7017 | 1 | all zero in the standstill scan |
| 7018 | 1 | all zero in the standstill scan |
| 7019 | 1 |  |
| 701A | 1 |  |
| 701B | 1 |  |
| 701C | 1 | all zero in the standstill scan |
| 701D | 1 |  |
| 701E | 2 | all zero in the standstill scan |
| 701F | 2 | all zero in the standstill scan |
| 7021 | 1 | all zero in the standstill scan |
| 7022 | 1 |  |
| 7023 | 1 |  |
| 7024 | 1 | all zero in the standstill scan |
| 7025 | 1 | all zero in the standstill scan |
| 7026 | 1 | all zero in the standstill scan |
| 7027 | 1 |  |
| 7028 | 1 |  |
| 7029 | 1 | all zero in the standstill scan |
| 702A | 2 | changes between two reads |
| 702B | 2 |  |
| 702C | 1 | all zero in the standstill scan |
| 702D | 2 | changes between two reads |
| 702E | 2 | changes between two reads |
| 7031 | 2 | all zero in the standstill scan |
| 7032 | 2 |  |
| 7033 | 2 |  |
| 7034 | 2 | changes between two reads |
| 7036 | 2 |  |
| 7037 | 2 |  |
| 7038 | 4 | changes between two reads |
| 7039 | 4 | changes between two reads |
| 703A | 2 | changes between two reads |
| 703B | 2 | changes between two reads |
| 703C | 4 | changes between two reads |
| 703D | 4 | changes between two reads |
| 703E | 4 | changes between two reads |
| 703F | 4 | all zero in the standstill scan |
| 7041 | 2 |  |
| 7042 | 4 |  |
| 7043 | 4 |  |
| 7044 | 2 |  |
| 7045 | 2 |  |
| 7046 | 4 | changes between two reads |
| 7047 | 4 |  |
| 7048 | 2 |  |
| 7049 | 4 | changes between two reads |
| 7052 | 2 | all zero in the standstill scan |
| 7053 | 2 | all zero in the standstill scan |
| 7054 | 4 | changes between two reads |
| 7055 | 2 |  |
| 7056 | 2 |  |
| 7057 | 2 | changes between two reads |
| 7058 | 1 |  |
| 7059 | 1 | all zero in the standstill scan |
| 705A | 1 | all zero in the standstill scan |
| 705B | 1 | all zero in the standstill scan |
| 705C | 1 | all zero in the standstill scan |
| 705D | 1 | all zero in the standstill scan |
| 705E | 1 | all zero in the standstill scan |
| 705F | 1 | all zero in the standstill scan |
| 7061 | 1 | all zero in the standstill scan |
| 7062 | 1 | all zero in the standstill scan |
| 7063 | 1 | all zero in the standstill scan |
| 7064 | 1 | all zero in the standstill scan |
| 7065 | 2 | all zero in the standstill scan |
| 7066 | 2 | all zero in the standstill scan |
| 7067 | 2 | all zero in the standstill scan |
| 7068 | 2 | all zero in the standstill scan |
| 7069 | 2 | all zero in the standstill scan |
| 706C | 2 |  |
| 7071 | 2 |  |
| 7072 | 4 | all zero in the standstill scan |
| 7073 | 1 | all zero in the standstill scan |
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
| 7087 | 4 | changes between two reads |
| 7088 | 4 | changes between two reads |
| 7089 | 4 | changes between two reads |
| 708A | 2 | all zero in the standstill scan |
| 708B | 2 | all zero in the standstill scan |
| 708C | 2 |  |
| 708D | 2 |  |
| 708E | 2 | all zero in the standstill scan |
| 708F | 1 |  |
| 7090 | 1 |  |
| 7093 | 2 |  |
| 7094 | 1 | all zero in the standstill scan |
| 7095 | 2 | changes between two reads |
| 7096 | 4 | all zero in the standstill scan |
| 7097 | 4 |  |
| 7098 | 2 |  |
| 709C | 1 | all zero in the standstill scan |
| 70AA | 2 | all zero in the standstill scan |
| 70AB | 2 | all zero in the standstill scan |
| 7110 | 1 | all zero in the standstill scan |
| 7111 | 1 | all zero in the standstill scan |
| A0F1 | 280 | all 0xFF |
| A0F2 | 280 | all 0xFF |
| A0F3 | 280 | all 0xFF |
| A0F4 | 280 | all 0xFF |
| E005 | 2 | all zero in the standstill scan |
| E006 | 2 | all zero in the standstill scan |
| E007 | 2 | all zero in the standstill scan |
| E008 | 2 | all zero in the standstill scan |
| E015 | 36 | table or structure |
| E021 | 1 | all zero in the standstill scan |
| E022 | 1 |  |
| E023 | 1 | all zero in the standstill scan |
| E024 | 2 |  |
| E025 | 2 | changes between two reads |
| E026 | 2 | all zero in the standstill scan |
| E027 | 2 |  |
| E028 | 2 | changes between two reads |
| E029 | 2 | changes between two reads |
| E02A | 2 | changes between two reads |
| E02B | 2 | changes between two reads |
| E02C | 2 | all zero in the standstill scan |
| E02D | 2 | changes between two reads |
| E02E | 2 |  |
| E02F | 2 |  |
| E030 | 2 |  |
| E031 | 2 |  |
| E032 | 2 |  |
| E033 | 2 | all zero in the standstill scan |
| E034 | 2 | all zero in the standstill scan |
| E035 | 2 |  |
| E036 | 2 | changes between two reads |
| E037 | 2 | changes between two reads |
| E038 | 2 | changes between two reads |
| E039 | 2 |  |
| E03A | 2 |  |
| E03B | 2 | changes between two reads |
| E070 | 1 | all zero in the standstill scan |
| E073 | 4 |  |
| E101 | 1 |  |
| E102 | 4 | changes between two reads |
| E103 | 4 | changes between two reads |
| E104 | 4 |  |
| E105 | 4 | changes between two reads |
| E106 | 4 | changes between two reads |
| E107 | 4 | changes between two reads |
| E108 | 4 | changes between two reads |
| E109 | 4 | changes between two reads |
| E10A | 4 | changes between two reads |
| E10B | 2 | all zero in the standstill scan |
| E10C | 2 | all zero in the standstill scan |
| E10D | 2 | all zero in the standstill scan |
| E10E | 2 | all zero in the standstill scan |
| E10F | 2 | all zero in the standstill scan |
| E110 | 2 | all zero in the standstill scan |
| E111 | 2 | all zero in the standstill scan |
| E112 | 2 | all zero in the standstill scan |
| E113 | 2 | all zero in the standstill scan |
| E114 | 2 | all zero in the standstill scan |
| E115 | 2 | all zero in the standstill scan |
| E116 | 2 | changes between two reads |
| E117 | 2 | changes between two reads |
| E118 | 2 | changes between two reads |
| E119 | 2 | changes between two reads |
| E11A | 4 | changes between two reads |
| E11B | 2 | changes between two reads |
| E11C | 4 | changes between two reads |
| E11D | 4 | changes between two reads |
| E11E | 4 | changes between two reads |
| E11F | 2 |  |
| E121 | 2 |  |
| E122 | 2 |  |
| E123 | 2 |  |
| E124 | 2 | changes between two reads |
| E125 | 4 | all zero in the standstill scan |
| E126 | 4 |  |
| E127 | 1 | all zero in the standstill scan |
| E128 | 1 |  |
| E129 | 1 | all zero in the standstill scan |
| E12A | 1 |  |
| E12B | 1 | all zero in the standstill scan |
| E12C | 1 |  |
| E12D | 1 |  |
| E12E | 1 |  |
| E12F | 1 |  |
| E130 | 1 |  |
| E131 | 1 | all zero in the standstill scan |
| E132 | 1 |  |
| E133 | 1 |  |
| E134 | 4 | changes between two reads |
| E135 | 4 | changes between two reads |
| E138 | 4 | changes between two reads |
| E139 | 4 |  |
| E13A | 4 | changes between two reads |
| E13B | 4 | changes between two reads |
| E13C | 2 |  |
| E13D | 2 | all zero in the standstill scan |
| E13E | 2 | all zero in the standstill scan |
| E13F | 2 | changes between two reads |
| E141 | 2 | changes between two reads |
| E142 | 2 | changes between two reads |
| E143 | 2 | all zero in the standstill scan |
| E144 | 2 | all zero in the standstill scan |
| E145 | 2 |  |
| E146 | 4 | changes between two reads |
| E147 | 4 | changes between two reads |
| E148 | 4 | changes between two reads |
| E149 | 4 | changes between two reads |
| E14A | 4 | all zero in the standstill scan |
| E14B | 1 |  |
| E14C | 4 | changes between two reads |
| E14D | 4 | changes between two reads |
| E14E | 4 | changes between two reads |
| E14F | 4 | changes between two reads |
| E150 | 1 | all zero in the standstill scan |
| E151 | 2 | changes between two reads |
| E152 | 2 | changes between two reads |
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
| E162 | 2 | changes between two reads |
| E163 | 2 | changes between two reads |
| E164 | 2 | changes between two reads |
| E165 | 4 |  |
| E167 | 2 | changes between two reads |
| E168 | 2 | changes between two reads |
| E169 | 2 | changes between two reads |
| E16A | 2 |  |
| E16B | 2 | changes between two reads |
| E16C | 2 | changes between two reads |
| E16D | 2 | all zero in the standstill scan |
| E16F | 4 |  |
| E170 | 4 | changes between two reads |
| E171 | 4 | changes between two reads |
| E172 | 1 |  |
| E173 | 1 |  |
| E174 | 1 | all zero in the standstill scan |
| E175 | 1 |  |
| E176 | 1 |  |
| E177 | 2 | changes between two reads |
| E178 | 2 | changes between two reads |
| E179 | 2 | changes between two reads |
| E17A | 2 |  |
| E17B | 1 |  |
| E17C | 2 | all zero in the standstill scan |
| E17D | 4 | changes between two reads |
| E17E | 2 | all zero in the standstill scan |
| E17F | 2 | all zero in the standstill scan |
| E181 | 8 |  |
| E182 | 4 | changes between two reads |
| E183 | 4 | changes between two reads |
| E184 | 1 | all zero in the standstill scan |
| E185 | 4 | changes between two reads |
| E186 | 4 | changes between two reads |
| E187 | 4 | changes between two reads |
| E188 | 4 | changes between two reads |
| E189 | 4 | all zero in the standstill scan |
| E18A | 4 |  |
| E18B | 4 |  |
| E18C | 4 | all zero in the standstill scan |
| E18D | 4 | all zero in the standstill scan |
| E18E | 4 | all zero in the standstill scan |
| E18F | 4 | all zero in the standstill scan |
| E190 | 4 | all zero in the standstill scan |
| E191 | 4 | all zero in the standstill scan |
| E192 | 4 | all zero in the standstill scan |
| E193 | 4 | changes between two reads |
| E194 | 4 | all zero in the standstill scan |
| E195 | 4 | all zero in the standstill scan |
| E196 | 8 |  |
| EBF9 | 2 | all zero in the standstill scan |
| EBFA | 1 |  |
| EBFB | 4 | all zero in the standstill scan |
| EBFC | 4 | all zero in the standstill scan |
| EBFD | 4 | changes between two reads |
| EBFE | 3 | truncated response, to be read again |
| EBFF | 1 |  |
| F040 | 4 |  |
| F060 | 4 |  |
| F062 | 1 | all 0xFF |
| F075 | 20 | ASCII string |
| F0AB | 6 | all zero in the standstill scan |
| FD01 | 256 | table or structure |
| FD02 | 256 | table or structure |
| FD06 | 2 |  |
| FD07 | 2 |  |
| FD08 | 2 |  |
| FD09 | 2 |  |
| FD0A | 20 | ASCII string |
| FD0D | 1 | all zero in the standstill scan |
| FD0E | 2 | all zero in the standstill scan |
| FD0F | 2 | all zero in the standstill scan |
| FD10 | 2 |  |
| FD16 | 2 |  |
| FD17 | 2 | changes between two reads |
| FD18 | 2 | changes between two reads |
| FD19 | 2 | changes between two reads |
| FD1A | 2 |  |
| FD1C | 2 | changes between two reads |
| FD1E | 2 | all zero in the standstill scan |
| FD1F | 2 | all zero in the standstill scan |
| FD22 | 2 | all zero in the standstill scan |
| FD23 | 2 | all zero in the standstill scan |
| FD24 | 2 | all zero in the standstill scan |
| FD25 | 2 | all zero in the standstill scan |
| FD26 | 2 | all zero in the standstill scan |
| FD27 | 2 | all zero in the standstill scan |
| FD28 | 2 | all zero in the standstill scan |
| FD29 | 1 | all zero in the standstill scan |
| FD2A | 2 | all zero in the standstill scan |
| FD2B | 2 | all zero in the standstill scan |
| FD2C | 1 | all zero in the standstill scan |
| FD2D | 1 | all zero in the standstill scan |
| FD2E | 2 | all zero in the standstill scan |
| FD2F | 2 | all zero in the standstill scan |
| FD30 | 2 | all zero in the standstill scan |
| FD31 | 1 |  |
| FD32 | 1 |  |
| FD33 | 2 |  |
| FD34 | 2 | changes between two reads |
| FD35 | 2 | changes between two reads |
| FD3A | 1 | all zero in the standstill scan |
| FD3D | 1 | all zero in the standstill scan |
| FD40 | 2 | changes between two reads |
| FD43 | 1 |  |
| FD47 | 2 | all zero in the standstill scan |
| FD4A | 1 | all zero in the standstill scan |
| FD4D | 1 | all zero in the standstill scan |
| FD51 | 1 | all zero in the standstill scan |
| FD52 | 1 | all zero in the standstill scan |
| FD58 | 2 |  |
| FD5F | 2 | all zero in the standstill scan |
| FD60 | 2 | all zero in the standstill scan |
| FD61 | 2 | all zero in the standstill scan |
| FD65 | 2 |  |
| FD66 | 1 | all zero in the standstill scan |
| FD67 | 52 | all zero in the standstill scan |
| FD68 | 3 | truncated response, to be read again |
| FD69 | 10 | table or structure |
| FD6A | 2 | changes between two reads |
| FD6B | 2 | changes between two reads |
| FD6C | 2 |  |
| FD6D | 2 | changes between two reads |
| FD6E | 2 | changes between two reads |
| FD6F | 2 | all zero in the standstill scan |
| FD70 | 2 | changes between two reads |
| FD71 | 2 |  |
| FD73 | 2 |  |
| FD74 | 2 |  |
| FD77 | 2 |  |
| FD78 | 1 | all zero in the standstill scan |
| FD79 | 4 | all zero in the standstill scan |
| FD7A | 4 |  |
| FD7B | 4 |  |
| FD7C | 4 |  |
| FD7D | 4 |  |
| FD7E | 2 | all zero in the standstill scan |
| FD81 | 4 |  |
| FD82 | 4 |  |
| FD83 | 4 | all zero in the standstill scan |
| FD88 | 2 |  |
| FD8A | 1 |  |
| FD8C | 2 | changes between two reads |
| FD8D | 2 | changes between two reads |
| FD8E | 1 | all zero in the standstill scan |
| FD8F | 4 | all zero in the standstill scan |
| FD90 | 2 | all zero in the standstill scan |
| FD91 | 2 | all zero in the standstill scan |
| FD92 | 1 | all zero in the standstill scan |
| FD94 | 2 |  |
| FD95 | 1 |  |
| FD96 | 2 |  |
| FD97 | 2 |  |
| FDA0 | 2 | all zero in the standstill scan |
| FDA2 | 2 | changes between two reads |
| FDA4 | 2 |  |
| FDA5 | 2 | all zero in the standstill scan |
| FDA6 | 2 | changes between two reads |
| FDA7 | 2 |  |
| FDF3 | 2 |  |
| FDF4 | 2 | changes between two reads |
| FDF5 | 2 | all zero in the standstill scan |
| FDF6 | 2 | changes between two reads |
| FDF7 | 1 |  |
| FDF8 | 2 | all zero in the standstill scan |
| FDF9 | 2 | all zero in the standstill scan |
