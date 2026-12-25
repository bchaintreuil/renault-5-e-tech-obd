# ECU 0xD4: Secure gateway (Bosch S-GW)

Request `18DAD4F1`, response `18DAF1D4`, UDS service `22`. Network name (`F011`): `RBOSCSGW02`.

118 DIDs answer: 15 identified, 13 probable, 90 unknown. Evidence for the first two: 1 measured, 21 from a source or a standard alone, 6 hypotheses.

Generated from [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) by `tools/build_sheets.py`. Do not edit by hand. No value read on the car is published: the *Example* column holds made-up raw values that only illustrate the formula.

French version: [ecu-d4-gateway.md](../../fr/pids/ecu-d4-gateway.md)

## Identified (15)

| DID | Bytes | Confidence | Evidence | Meaning | Decoding | Example | Remarks |
|---|---|---|---|---|---|---|---|
| DF01 | 32 | 5/5 | source | Bitmap of the readable DIDs of block 0x01xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DF06 | 32 | 5/5 | source | Bitmap of the readable DIDs of block 0x06xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DF07 | 32 | 5/5 | source | Bitmap of the readable DIDs of block 0x07xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DF08 | 32 | 5/5 | source | Bitmap of the readable DIDs of block 0x08xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DF09 | 32 | 5/5 | source | Bitmap of the readable DIDs of block 0x09xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| F182 | 9 | 5/5 | source | applicationDataIdentification |  |  | ISO 14229 standard DID |
| F187 | 10 | 5/5 | source | vehicleManufacturerSparePartNumber (part number) | 284Z10857R |  | ISO 14229 standard DID |
| F188 | 10 | 5/5 | source | vehicleManufacturerECUSoftwareNumber | 284Z10857R |  | ISO 14229 standard DID |
| F18A | 4 | 5/5 | source | systemSupplierIdentifier (supplier) | B408 |  | ISO 14229 standard DID |
| F18C | 20 | 5/5 | source | ECUSerialNumber |  |  | ISO 14229 standard DID ; truncated in the scan: start and end read, middle missing ; serial number: do not publish it |
| F18E | 10 | 5/5 | source | vehicleManufacturerKitAssemblyPartNumber |  |  | ISO 14229 standard DID |
| F190 | 17 | 5/5 | source | VIN |  |  | ISO 14229 standard DID ; identifies the car: never publish its content |
| F191 | 10 | 5/5 | source | vehicleManufacturerECUHardwareNumber | 285J94784R |  | ISO 14229 standard DID |
| F194 | 32 | 5/5 | source | systemSupplierECUSoftwareNumber |  |  | ISO 14229 standard DID ; truncated in the scan: start and end read, middle missing ; the part read holds spaces only |
| F195 | 32 | 5/5 | source | systemSupplierECUSoftwareVersionNumber |  |  | ISO 14229 standard DID ; truncated in the scan: start and end read, middle missing ; text padded with spaces |

## Probable (13)

| DID | Bytes | Confidence | Evidence | Meaning | Decoding | Example | Remarks |
|---|---|---|---|---|---|---|---|
| C001 | 3 | 4/5 | measured | Vehicle odometer (km) | raw [km] | 0x003039 -> 12345 km | equals the odometer of the supervisor (DADA 22F0D0) in the full scan and in a second survey several days and drives later ; two surveys only |
| F010 | 16 | 4/5 | source | Fingerprint (programming fingerprint) |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) ; may hold part of a serial number: do not publish its content |
| F011 | 10 | 4/5 | source | IndexSrvData (name of the ECU diagnostic database) | RBOSCSGW02 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F012 | 10 | 4/5 | source | Manufacturer software number (Ref C) | 284Z38733R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A0 | 1 | 4/5 | source | diagnosticVersion | 0C |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A1 | 10 | 4/5 | source | Part number (Nissan variant) | 284Z10857R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A2 | 10 | 4/5 | source | Configuration file reference |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| 0112 | 48 | 2/5 | hypothesis | Table of 16 odometer readings at the gateway resets? (km) | 16 x 3 bytes, raw [km]? |  | CanZE Zoe Ph2 (S-GW), same length ; the start of the response equals the odometer ; truncated in the scan: start and end read, middle missing ; mileages of the car: do not publish its content |
| DF02 | 32 | 2/5 | hypothesis | DID bitmap of block 0x02xx |  |  | same structure as the verified DFxx bitmaps ; announces one DID more than the scan found, 0x02FF |
| EE02 | 32 | 2/5 | hypothesis | DID bitmap of block 0x02xx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| DF03 | 32 | 1/5 | hypothesis | DID bitmap of block 0x03xx |  |  | same structure as the verified DFxx bitmaps ; but none of the DIDs it announces answers: not a list of readable DIDs |
| DF04 | 32 | 1/5 | hypothesis | DID bitmap of block 0x04xx |  |  | same structure as the verified DFxx bitmaps ; but all its bits are at 1 and nothing answers in the block: not a list of readable DIDs |
| DF05 | 32 | 1/5 | hypothesis | DID bitmap of block 0x05xx |  |  | same structure as the verified DFxx bitmaps ; but all its bits are at 1 and nothing answers in the block: not a list of readable DIDs |

## Unknown (90)

| DID | Bytes | Remarks |
|---|---|---|
| 0100 | 1 | all 0xFF ; never followed live |
| 0111 | 162 | truncated in the scan: start and end read, middle missing ; a header, then zeros: not decoded |
| 0200 | 1 | all zero in the standstill scan ; never followed live |
| 0210 | 1 | all zero in the standstill scan ; never followed live |
| 0211 | 1 | all zero in the standstill scan ; never followed live |
| 0220 | 2 | all zero in the standstill scan ; never followed live |
| 0221 | 300 | truncated in the scan: start and end read, middle missing ; fifty records of 6 bytes, all empty in the part read |
| 0222 | 300 | truncated in the scan: start and end read, middle missing ; fifty records of 6 bytes, all empty in the part read |
| 0223 | 300 | truncated in the scan: start and end read, middle missing ; fifty records of 6 bytes, all empty in the part read |
| 0224 | 300 | truncated in the scan: start and end read, middle missing ; fifty records of 6 bytes, all empty in the part read |
| 0225 | 300 | truncated in the scan: start and end read, middle missing ; fifty records of 6 bytes, all empty in the part read |
| 06FE | 4 | all zero in the standstill scan ; never followed live |
| 06FF | 1 | never followed live |
| 0701 | 2 | never followed live |
| 0706 | 40 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| 0801 | 2 | all zero in the standstill scan ; never followed live |
| 0802 | 200 | truncated in the scan: start and end read, middle missing ; fifty 4-byte words, all alike in the part read |
| 0803 | 200 | truncated in the scan: start and end read, middle missing ; fifty 4-byte words, all alike in the part read |
| 0804 | 200 | truncated in the scan: start and end read, middle missing ; fifty 4-byte words, all alike in the part read |
| 0805 | 450 | truncated in the scan: start and end read, middle missing ; fifty records of 9 bytes, nearly empty in the part read |
| 0901 | 280 | truncated in the scan: start and end read, middle missing ; a recorded network frame, then zeros: do not publish its content |
| 0902 | 280 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| 0903 | 52 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| 1111 | 199 | truncated in the scan: start and end read, middle missing ; a header, then zeros: not decoded |
| 1200 | 1020 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| 1210 | 765 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| 1215 | 256 | truncated in the scan: start and end read, middle missing ; opaque block (key, signature or certificate?): do not publish its content |
| 1220 | 256 | truncated in the scan: start and end read, middle missing ; opaque block (key, signature or certificate?): do not publish its content |
| 1230 | 256 | truncated in the scan: start and end read, middle missing ; opaque block (key, signature or certificate?): do not publish its content |
| 1235 | 256 | truncated in the scan: start and end read, middle missing ; opaque block (key, signature or certificate?): do not publish its content |
| 1240 | 256 | truncated in the scan: start and end read, middle missing ; opaque block (key, signature or certificate?): do not publish its content |
| 1300 | 11 | table or structure ; never followed live |
| 1310 | 32 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| DA00 | 315 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| DA10 | 68 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| DA11 | 68 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| DA12 | 68 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| DA13 | 68 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| DA14 | 68 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| DF11 | 32 | truncated in the scan: start and end read, middle missing ; the part read looks like a list of DIDs, one bit each |
| DF12 | 32 | truncated in the scan: start and end read, middle missing ; the part read looks like a list of DIDs, one bit each |
| DF13 | 32 | truncated in the scan: start and end read, middle missing ; the part read looks like a list of DIDs, one bit each |
| DFC0 | 32 | truncated in the scan: start and end read, middle missing ; the part read looks like a list of DIDs, one bit each |
| DFDA | 32 | truncated in the scan: start and end read, middle missing ; the part read looks like a list of DIDs, one bit each |
| DFDF | 32 | truncated in the scan: start and end read, middle missing ; the part read looks like a list of DIDs, one bit each |
| DFEC | 32 | truncated in the scan: start and end read, middle missing ; the part read looks like a list of DIDs, one bit each |
| DFEE | 32 | truncated in the scan: start and end read, middle missing ; the part read looks like a list of DIDs, one bit each |
| DFF0 | 32 | truncated in the scan: start and end read, middle missing ; the part read looks like a list of DIDs, one bit each |
| DFF1 | 32 | truncated in the scan: start and end read, middle missing ; the part read looks like a list of DIDs, one bit each |
| DFFD | 32 | truncated in the scan: start and end read, middle missing ; the part read looks like a list of DIDs, one bit each |
| EC01 | 32 | truncated in the scan: start and end read, middle missing ; the part read looks like a list of DIDs, one bit each |
| EC02 | 32 | truncated in the scan: start and end read, middle missing ; the part read looks like a list of DIDs, one bit each |
| EC07 | 32 | truncated in the scan: start and end read, middle missing ; the part read looks like a list of DIDs, one bit each |
| ECDF | 32 | truncated in the scan: start and end read, middle missing ; the part read looks like a list of DIDs, one bit each |
| ECF0 | 32 | truncated in the scan: start and end read, middle missing ; the part read looks like a list of DIDs, one bit each |
| ECF1 | 32 | truncated in the scan: start and end read, middle missing ; the part read looks like a list of DIDs, one bit each |
| EEDF | 32 | truncated in the scan: start and end read, middle missing ; the part read looks like a list of DIDs, one bit each |
| F055 | 24 | table or structure ; never followed live |
| F056 | 31 | table or structure ; never followed live |
| F057 | 7 | never followed live |
| F058 | 8 | never followed live |
| F05A | 1 | all zero in the standstill scan ; never followed live |
| F05B | 19 | table or structure ; never followed live |
| F05C | 354 | truncated in the scan: start and end read, middle missing ; a table that looks like traffic counters per network port |
| F05D | 2 | all zero in the standstill scan ; never followed live |
| F05E | 57 | truncated in the scan: start and end read, middle missing ; internal network addresses of the gateway |
| F05F | 10 | table or structure ; never followed live |
| F060 | 331 | truncated in the scan: start and end read, middle missing ; a table of internal network addresses |
| F0A2 | 1 | never followed live |
| F0A6 | 1 | all zero in the standstill scan ; never followed live |
| F0D2 | 1 | reads 0xFF ; the name 'BaterryVoltage', taken from another ECU, is withdrawn ; never followed live |
| F1F0 | 70 | truncated in the scan: start and end read, middle missing ; holds the same mileages as 220112: do not publish its content |
| F1F1 | 2 | never followed live |
| F1F3 | 32 | truncated in the scan: start and end read, middle missing ; a number in digits, of unknown nature: do not publish it |
| F1F4 | 1 | never followed live |
| F1F5 | 1 | all zero in the standstill scan ; never followed live |
| F1F6 | 1 | all zero in the standstill scan ; never followed live |
| F1F7 | 1 | never followed live |
| F1F9 | 1 | all zero in the standstill scan ; never followed live |
| F1FB | 1 | all zero in the standstill scan ; never followed live |
| FD01 | 256 | truncated in the scan: start and end read, middle missing ; opaque block (key, signature or certificate?): do not publish its content |
| FD02 | 256 | truncated in the scan: start and end read, middle missing ; opaque block (key, signature or certificate?): do not publish its content |
| FD10 | 256 | truncated in the scan: start and end read, middle missing ; opaque block (key, signature or certificate?): do not publish its content |
| FD11 | 256 | truncated in the scan: start and end read, middle missing ; opaque block (key, signature or certificate?): do not publish its content |
| FD12 | 256 | truncated in the scan: start and end read, middle missing ; opaque block (key, signature or certificate?): do not publish its content |
| FD13 | 256 | truncated in the scan: start and end read, middle missing ; opaque block (key, signature or certificate?): do not publish its content |
| FD14 | 256 | truncated in the scan: start and end read, middle missing ; opaque block (key, signature or certificate?): do not publish its content |
| FD15 | 256 | truncated in the scan: start and end read, middle missing ; opaque block (key, signature or certificate?): do not publish its content |
| FD16 | 256 | truncated in the scan: start and end read, middle missing ; opaque block (key, signature or certificate?): do not publish its content |
| FD20 | 256 | truncated in the scan: start and end read, middle missing ; opaque block (key, signature or certificate?): do not publish its content |
