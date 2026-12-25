# ECU 0x98: HVAC2, second thermal ECU

Request `18DA98F1`, response `18DAF198`, UDS service `22`. Network name (`F011`): `RDENSHVAC2`.

82 DIDs answer: 15 identified, 23 probable, 44 unknown. Evidence for the first two: 1 measured, 24 from a source or a standard alone, 13 hypotheses.

Generated from [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) by `tools/build_sheets.py`. Do not edit by hand. No value read on the car is published: the *Example* column holds made-up raw values that only illustrate the formula.

French version: [ecu-98-hvac2.md](../../fr/pids/ecu-98-hvac2.md)

## Identified (15)

| DID | Bytes | Confidence | Evidence | Meaning | Decoding | Example | Remarks |
|---|---|---|---|---|---|---|---|
| DF06 | 32 | 5/5 | source | Bitmap of the readable DIDs of block 0x06xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DF30 | 32 | 5/5 | source | Bitmap of the readable DIDs of block 0x30xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DFDF | 32 | 5/5 | source | Bitmap of the readable DIDs of block 0xDFxx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DFEE | 32 | 5/5 | source | Bitmap of the readable DIDs of block 0xEExx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DFF0 | 32 | 5/5 | source | Bitmap of the readable DIDs of block 0xF0xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DFF1 | 32 | 5/5 | source | Bitmap of the readable DIDs of block 0xF1xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DFFD | 32 | 5/5 | source | Bitmap of the readable DIDs of block 0xFDxx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| F187 | 10 | 5/5 | source | vehicleManufacturerSparePartNumber (part number) | 285259091R |  | ISO 14229 standard DID |
| F188 | 10 | 5/5 | source | vehicleManufacturerECUSoftwareNumber |  |  | ISO 14229 standard DID |
| F18A | 10 | 5/5 | source | systemSupplierIdentifier (supplier) | A427 |  | ISO 14229 standard DID |
| F18C | 20 | 5/5 | source | ECUSerialNumber |  |  | ISO 14229 standard DID ; serial number: do not publish it |
| F190 | 17 | 5/5 | source | VIN |  |  | ISO 14229 standard DID ; identifies the car: never publish its content |
| F191 | 10 | 5/5 | source | vehicleManufacturerECUHardwareNumber | 285J94992R |  | ISO 14229 standard DID |
| F194 | 32 | 5/5 | source | systemSupplierECUSoftwareNumber | 275315893R |  | ISO 14229 standard DID |
| F195 | 32 | 5/5 | source | systemSupplierECUSoftwareVersionNumber | 81 |  | ISO 14229 standard DID |

## Probable (23)

| DID | Bytes | Confidence | Evidence | Meaning | Decoding | Example | Remarks |
|---|---|---|---|---|---|---|---|
| F011 | 10 | 4/5 | source | IndexSrvData (name of the ECU diagnostic database) | RDENSHVAC2 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F012 | 10 | 4/5 | source | Manufacturer software number (Ref C) | 285259091R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F0D1 | 1 | 4/5 | source | Cycle count (fault-related counter) |  |  | DID common to Renault ECUs (CanZE Zoe Ph2 name) ; a counter, not identification data ; source only, not measured |
| F1A0 | 1 | 4/5 | source | diagnosticVersion | 04 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A1 | 10 | 4/5 | source | Part number (Nissan variant) |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A2 | 10 | 4/5 | source | Configuration file reference |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| FE08 | 129 | 4/5 | source | 129-byte record containing the VIN |  |  | VIN readable in the response: never publish its content |
| FE09 | 129 | 4/5 | source | 129-byte record containing the odometer (bytes 7 to 10, /100) |  |  | same value as the BMS (DADB 22925F) and the brake ECU (DA2D 224B06) in the full scan ; also holds three temperatures twice: bytes 65 to 67 = T + 40, then words 68 to 73 = T x 100, which supports the raw-40 coding of the 30xx block ; never followed live |
| 301B | 1 | 3/5 | measured | Battery coolant temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C | equals the coolant temperature of the BMS (DADB 2291CD) within one degree in one log, and fits it in the full scan ; other temperatures of the battery were close at those moments ; narrow range of temperatures |
| 3006 | 1 | 2/5 | hypothesis | Temperature (°C) | raw-40 [°C] |  | falls while DADA 22E176 rises, seen once: perhaps the same hot circuit ; offset of 40 not checked |
| DFEC | 32 | 2/5 | hypothesis | DID bitmap of block 0xECxx |  |  | same structure as the verified DFxx bitmaps ; announces fewer DIDs than the scan found |
| DFED | 32 | 2/5 | hypothesis | DID bitmap of block 0xEDxx |  |  | same structure as the verified DFxx bitmaps ; announces fewer DIDs than the scan found |
| ECDF | 32 | 2/5 | hypothesis | DID bitmap of block 0xDFxx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| ECF0 | 32 | 2/5 | hypothesis | DID bitmap of block 0xF0xx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| ECF1 | 32 | 2/5 | hypothesis | DID bitmap of block 0xF1xx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| ED06 | 32 | 2/5 | source | DID bitmap of block 0x06xx, other attribute (write, I/O control?) |  |  | same structure as DFxx ; announces exactly the DIDs of block 06xx that answered ; the attribute is not established |
| ED30 | 32 | 2/5 | hypothesis | DID bitmap of block 0x30xx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| EDDF | 32 | 2/5 | hypothesis | DID bitmap of block 0xDFxx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| EEDF | 32 | 2/5 | hypothesis | DID bitmap of block 0xDFxx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| 3008 | 1 | 1/5 | hypothesis | Temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C | 3008, 3009, 300A and 301B sit together in the range of the temperatures read elsewhere |
| 3009 | 1 | 1/5 | hypothesis | Temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C | 3008, 3009, 300A and 301B sit together in the range of the temperatures read elsewhere |
| 300A | 1 | 1/5 | hypothesis | Temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C | 3008, 3009, 300A and 301B sit together in the range of the temperatures read elsewhere |
| 3026 | 1 | 1/5 | hypothesis | Temperature (°C) | raw-40 [°C] |  | value within the plausible range for this quantity during the scan, no other evidence ; same value at two dates while its neighbours vary: perhaps a setpoint (hypothesis) |

## Unknown (44)

| DID | Bytes | Remarks |
|---|---|---|
| 0604 | 1 | all zero in the standstill scan ; never followed live |
| 3000 | 1 | never followed live |
| 3001 | 1 | all zero in the standstill scan ; never followed live |
| 3002 | 1 | all zero in the standstill scan ; never followed live |
| 3003 | 1 | all zero in the standstill scan ; never followed live |
| 3004 | 1 | all zero in the standstill scan ; never followed live |
| 3005 | 1 | never followed live |
| 3007 | 1 | never followed live |
| 300B | 1 | all zero in the standstill scan ; never followed live |
| 300C | 1 | all zero in the standstill scan ; never followed live |
| 300D | 1 | never followed live |
| 300E | 1 | never followed live |
| 300F | 1 | never followed live |
| 3010 | 1 | never followed live |
| 3011 | 1 | all zero in the standstill scan ; never followed live |
| 3012 | 1 | never followed live |
| 3013 | 1 | all zero in the standstill scan ; never followed live |
| 3014 | 1 | never followed live |
| 3015 | 1 | all zero in the standstill scan ; never followed live |
| 3016 | 1 | never followed live |
| 3017 | 1 | all zero in the standstill scan ; never followed live |
| 3018 | 1 | never followed live |
| 301D | 1 | all zero in the standstill scan ; never followed live |
| 301E | 1 | all 0xFF ; never followed live |
| 301F | 1 | never followed live |
| 3020 | 1 | never followed live |
| 3021 | 1 | all zero in the standstill scan ; never followed live |
| 3022 | 1 | all zero in the standstill scan ; never followed live |
| 3023 | 1 | never followed live |
| 3024 | 1 | never followed live |
| 3025 | 1 | all zero in the standstill scan ; never followed live |
| 3027 | 2 | all zero in the standstill scan ; never followed live |
| F062 | 1 | all 0xFF ; never followed live |
| F0D0 | 3 | not the odometer, unlike the same number on other ECUs: the value is far out of range ; never followed live |
| FD00 | 256 | truncated in the scan: start and end read, middle missing ; opaque block (key, signature or certificate?): do not publish its content |
| FE00 | 129 | table or structure ; never followed live |
| FE01 | 129 | table or structure ; never followed live |
| FE02 | 129 | table or structure ; never followed live |
| FE03 | 129 | table or structure ; never followed live |
| FE04 | 129 | table or structure ; never followed live |
| FE05 | 129 | table or structure ; never followed live |
| FE06 | 129 | truncated in the scan: start and end read, middle missing ; the part read is nearly all zero |
| FE07 | 129 | table or structure ; never followed live |
| FE0A | 129 | table or structure ; treated as private, like 22FE08 next to it: do not publish its content ; never followed live |
