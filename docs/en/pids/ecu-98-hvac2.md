# ECU 0x98: HVAC2, second thermal ECU

Request `18DA98F1`, response `18DAF198`, UDS service `22`. Network name (`F011`): `RDENSHVAC2`.

82 DIDs answer: 15 identified, 24 probable, 43 unknown.

Generated from [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) by `tools/build_sheets.py`. Do not edit by hand. No value read on the car is published: the *Example* column holds made-up raw values that only illustrate the formula.

French version: [ecu-98-hvac2.md](../../fr/pids/ecu-98-hvac2.md)

## Identified (15)

| DID | Bytes | Confidence | Meaning | Decoding | Example | Evidence and remarks |
|---|---|---|---|---|---|---|
| DF06 | 32 | 5/5 | Bitmap of the readable DIDs of block 0x06xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DF30 | 32 | 5/5 | Bitmap of the readable DIDs of block 0x30xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DFDF | 32 | 5/5 | Bitmap of the readable DIDs of block 0xDFxx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DFEE | 32 | 5/5 | Bitmap of the readable DIDs of block 0xEExx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DFF0 | 32 | 5/5 | Bitmap of the readable DIDs of block 0xF0xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DFF1 | 32 | 5/5 | Bitmap of the readable DIDs of block 0xF1xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DFFD | 32 | 5/5 | Bitmap of the readable DIDs of block 0xFDxx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| F187 | 10 | 5/5 | vehicleManufacturerSparePartNumber (part number) | 285259091R |  | ISO 14229 standard DID |
| F188 | 10 | 5/5 | vehicleManufacturerECUSoftwareNumber |  |  | ISO 14229 standard DID |
| F18A | 10 | 5/5 | systemSupplierIdentifier (supplier) | A427 |  | ISO 14229 standard DID |
| F18C | 20 | 5/5 | ECUSerialNumber |  |  | ISO 14229 standard DID |
| F190 | 17 | 5/5 | VIN |  |  | ISO 14229 standard DID |
| F191 | 10 | 5/5 | vehicleManufacturerECUHardwareNumber | 285J94992R |  | ISO 14229 standard DID |
| F194 | 32 | 5/5 | systemSupplierECUSoftwareNumber | 275315893R |  | ISO 14229 standard DID |
| F195 | 32 | 5/5 | systemSupplierECUSoftwareVersionNumber | 81 |  | ISO 14229 standard DID |

## Probable (24)

| DID | Bytes | Confidence | Meaning | Decoding | Example | Evidence and remarks |
|---|---|---|---|---|---|---|
| DFEC | 32 | 4/5 | DID bitmap of block 0xECxx |  |  | same structure as the verified DFxx bitmaps ; does not match the scan exactly |
| DFED | 32 | 4/5 | DID bitmap of block 0xEDxx |  |  | same structure as the verified DFxx bitmaps ; does not match the scan exactly |
| F011 | 10 | 4/5 | IndexSrvData (name of the ECU diagnostic database) | RDENSHVAC2 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F012 | 10 | 4/5 | Manufacturer software number (Ref C) | 285259091R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F0D1 | 1 | 4/5 | Cycle count (fault-related counter) |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A0 | 1 | 4/5 | diagnosticVersion | 04 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A1 | 10 | 4/5 | Part number (Nissan variant) |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A2 | 10 | 4/5 | Configuration file reference |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F0D0 | 3 | 3/5 | Mileage |  |  | same DID named in CanZE (AAU) |
| ECDF | 32 | 2/5 | DID bitmap of block 0xDFxx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| ECF0 | 32 | 2/5 | DID bitmap of block 0xF0xx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| ECF1 | 32 | 2/5 | DID bitmap of block 0xF1xx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| ED06 | 32 | 2/5 | DID bitmap of block 0x06xx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| ED30 | 32 | 2/5 | DID bitmap of block 0x30xx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| EDDF | 32 | 2/5 | DID bitmap of block 0xDFxx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| EEDF | 32 | 2/5 | DID bitmap of block 0xDFxx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| FE08 | 129 | 2/5 | 129-byte record containing the VIN |  |  | VIN readable in the response |
| FE09 | 129 | 2/5 | 129-byte record containing the odometer (bytes 8 to 11, /100) |  |  | same value as the BMS (DADB 22925F) |
| 3006 | 1 | 1/5 | Temperature (°C) | raw-40 |  | value within the plausible range for this quantity during the scan, no other evidence |
| 3008 | 1 | 1/5 | Temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C | 3008, 3009, 300A and 301B sit together in the range of the temperatures read elsewhere |
| 3009 | 1 | 1/5 | Temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C | 3008, 3009, 300A and 301B sit together in the range of the temperatures read elsewhere |
| 300A | 1 | 1/5 | Temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C | 3008, 3009, 300A and 301B sit together in the range of the temperatures read elsewhere |
| 301B | 1 | 1/5 | Temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C | 3008, 3009, 300A and 301B sit together in the range of the temperatures read elsewhere |
| 3026 | 1 | 1/5 | Temperature (°C) | raw-40 |  | value within the plausible range for this quantity during the scan, no other evidence |

## Unknown (43)

| DID | Bytes | Remarks |
|---|---|---|
| 0604 | 1 | all zero in the standstill scan |
| 3000 | 1 |  |
| 3001 | 1 | all zero in the standstill scan |
| 3002 | 1 | all zero in the standstill scan |
| 3003 | 1 | all zero in the standstill scan |
| 3004 | 1 | all zero in the standstill scan |
| 3005 | 1 |  |
| 3007 | 1 |  |
| 300B | 1 | all zero in the standstill scan |
| 300C | 1 | all zero in the standstill scan |
| 300D | 1 |  |
| 300E | 1 |  |
| 300F | 1 |  |
| 3010 | 1 |  |
| 3011 | 1 | all zero in the standstill scan |
| 3012 | 1 |  |
| 3013 | 1 | all zero in the standstill scan |
| 3014 | 1 |  |
| 3015 | 1 | all zero in the standstill scan |
| 3016 | 1 |  |
| 3017 | 1 | all zero in the standstill scan |
| 3018 | 1 |  |
| 301D | 1 | all zero in the standstill scan |
| 301E | 1 | all 0xFF |
| 301F | 1 |  |
| 3020 | 1 |  |
| 3021 | 1 | all zero in the standstill scan |
| 3022 | 1 | all zero in the standstill scan |
| 3023 | 1 |  |
| 3024 | 1 |  |
| 3025 | 1 | all zero in the standstill scan |
| 3027 | 2 | all zero in the standstill scan |
| F062 | 1 | all 0xFF |
| FD00 | 3 | truncated response, to be read again |
| FE00 | 129 | table or structure |
| FE01 | 129 | table or structure |
| FE02 | 129 | table or structure |
| FE03 | 129 | table or structure |
| FE04 | 129 | table or structure |
| FE05 | 129 | table or structure |
| FE06 | 3 | truncated response, to be read again |
| FE07 | 129 | table or structure |
| FE0A | 129 | table or structure |
