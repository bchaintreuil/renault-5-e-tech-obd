# ECU 0xD4: Secure gateway (Bosch S-GW)

Request `18DAD4F1`, response `18DAF1D4`, UDS service `22`. Network name (`F011`): `RBOSCSGW02`.

118 DIDs answer: 15 identified, 14 probable, 89 unknown.

Generated from [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) by `tools/build_sheets.py`. Do not edit by hand. No value read on the car is published: the *Example* column holds made-up raw values that only illustrate the formula.

French version: [ecu-d4-gateway.md](../../fr/pids/ecu-d4-gateway.md)

## Identified (15)

| DID | Bytes | Confidence | Meaning | Decoding | Example | Evidence and remarks |
|---|---|---|---|---|---|---|
| DF01 | 32 | 5/5 | Bitmap of the readable DIDs of block 0x01xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DF06 | 32 | 5/5 | Bitmap of the readable DIDs of block 0x06xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DF07 | 32 | 5/5 | Bitmap of the readable DIDs of block 0x07xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DF08 | 32 | 5/5 | Bitmap of the readable DIDs of block 0x08xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DF09 | 32 | 5/5 | Bitmap of the readable DIDs of block 0x09xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| F182 | 9 | 5/5 | applicationDataIdentification |  |  | ISO 14229 standard DID |
| F187 | 10 | 5/5 | vehicleManufacturerSparePartNumber (part number) | 284Z10857R |  | ISO 14229 standard DID |
| F188 | 10 | 5/5 | vehicleManufacturerECUSoftwareNumber | 284Z10857R |  | ISO 14229 standard DID |
| F18A | 4 | 5/5 | systemSupplierIdentifier (supplier) | B408 |  | ISO 14229 standard DID |
| F18C | 3 | 5/5 | ECUSerialNumber |  |  | ISO 14229 standard DID ; truncated response, to be read again |
| F18E | 10 | 5/5 | vehicleManufacturerKitAssemblyPartNumber |  |  | ISO 14229 standard DID |
| F190 | 17 | 5/5 | VIN |  |  | ISO 14229 standard DID |
| F191 | 10 | 5/5 | vehicleManufacturerECUHardwareNumber | 285J94784R |  | ISO 14229 standard DID |
| F194 | 3 | 5/5 | systemSupplierECUSoftwareNumber |  |  | ISO 14229 standard DID ; truncated response, to be read again |
| F195 | 3 | 5/5 | systemSupplierECUSoftwareVersionNumber |  |  | ISO 14229 standard DID ; truncated response, to be read again |

## Probable (14)

| DID | Bytes | Confidence | Meaning | Decoding | Example | Evidence and remarks |
|---|---|---|---|---|---|---|
| DF02 | 32 | 4/5 | DID bitmap of block 0x02xx |  |  | same structure as the verified DFxx bitmaps ; does not match the scan exactly |
| DF03 | 32 | 4/5 | DID bitmap of block 0x03xx |  |  | same structure as the verified DFxx bitmaps ; does not match the scan exactly |
| DF04 | 32 | 4/5 | DID bitmap of block 0x04xx |  |  | same structure as the verified DFxx bitmaps ; does not match the scan exactly |
| DF05 | 32 | 4/5 | DID bitmap of block 0x05xx |  |  | same structure as the verified DFxx bitmaps ; does not match the scan exactly |
| F010 | 16 | 4/5 | Fingerprint (programming fingerprint) |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F011 | 10 | 4/5 | IndexSrvData (name of the ECU diagnostic database) | RBOSCSGW02 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F012 | 10 | 4/5 | Manufacturer software number (Ref C) | 284Z38733R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A0 | 1 | 4/5 | diagnosticVersion | 0C |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A1 | 10 | 4/5 | Part number (Nissan variant) | 284Z10857R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A2 | 10 | 4/5 | Configuration file reference |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| C001 | 3 | 3/5 | Vehicle odometer (km) | raw [km] | 0x003039 -> 12345 km | equals the odometer |
| F0D2 | 1 | 3/5 | BaterryVoltage |  |  | same DID named in CanZE (MIU) |
| 0112 | 3 | 2/5 | Vehicle odometer (km) at the start of the response | first 3 bytes = odometer (km); truncated response |  | start of the response equals the odometer ; truncated response, to be read again |
| EE02 | 32 | 2/5 | DID bitmap of block 0x02xx, other attribute (write, I/O control?) |  |  | same structure as DFxx |

## Unknown (89)

| DID | Bytes | Remarks |
|---|---|---|
| 0100 | 1 | all 0xFF |
| 0111 | 3 | truncated response, to be read again |
| 0200 | 1 | all zero in the standstill scan |
| 0210 | 1 | all zero in the standstill scan |
| 0211 | 1 | all zero in the standstill scan |
| 0220 | 2 | all zero in the standstill scan |
| 0221 | 3 | truncated response, to be read again |
| 0222 | 3 | truncated response, to be read again |
| 0223 | 3 | truncated response, to be read again |
| 0224 | 3 | truncated response, to be read again |
| 0225 | 3 | truncated response, to be read again |
| 06FE | 4 | all zero in the standstill scan |
| 06FF | 1 |  |
| 0701 | 2 |  |
| 0706 | 3 | truncated response, to be read again |
| 0801 | 2 | all zero in the standstill scan |
| 0802 | 3 | truncated response, to be read again |
| 0803 | 3 | truncated response, to be read again |
| 0804 | 3 | truncated response, to be read again |
| 0805 | 3 | truncated response, to be read again |
| 0901 | 3 | truncated response, to be read again |
| 0902 | 3 | truncated response, to be read again |
| 0903 | 3 | truncated response, to be read again |
| 1111 | 3 | truncated response, to be read again |
| 1200 | 3 | truncated response, to be read again |
| 1210 | 3 | truncated response, to be read again |
| 1215 | 3 | truncated response, to be read again |
| 1220 | 3 | truncated response, to be read again |
| 1230 | 3 | truncated response, to be read again |
| 1235 | 3 | truncated response, to be read again |
| 1240 | 3 | truncated response, to be read again |
| 1300 | 11 | table or structure |
| 1310 | 3 | truncated response, to be read again |
| DA00 | 3 | truncated response, to be read again |
| DA10 | 3 | truncated response, to be read again |
| DA11 | 3 | truncated response, to be read again |
| DA12 | 3 | truncated response, to be read again |
| DA13 | 3 | truncated response, to be read again |
| DA14 | 3 | truncated response, to be read again |
| DF11 | 3 | truncated response, to be read again |
| DF12 | 3 | truncated response, to be read again |
| DF13 | 3 | truncated response, to be read again |
| DFC0 | 3 | truncated response, to be read again |
| DFDA | 3 | truncated response, to be read again |
| DFDF | 3 | truncated response, to be read again |
| DFEC | 3 | truncated response, to be read again |
| DFEE | 3 | truncated response, to be read again |
| DFF0 | 3 | truncated response, to be read again |
| DFF1 | 3 | truncated response, to be read again |
| DFFD | 3 | truncated response, to be read again |
| EC01 | 3 | truncated response, to be read again |
| EC02 | 3 | truncated response, to be read again |
| EC07 | 3 | truncated response, to be read again |
| ECDF | 3 | truncated response, to be read again |
| ECF0 | 3 | truncated response, to be read again |
| ECF1 | 3 | truncated response, to be read again |
| EEDF | 3 | truncated response, to be read again |
| F055 | 24 | table or structure |
| F056 | 31 | table or structure |
| F057 | 7 |  |
| F058 | 8 |  |
| F05A | 1 | all zero in the standstill scan |
| F05B | 19 | table or structure |
| F05C | 3 | truncated response, to be read again |
| F05D | 2 | all zero in the standstill scan |
| F05E | 3 | truncated response, to be read again |
| F05F | 10 | table or structure |
| F060 | 3 | truncated response, to be read again |
| F0A2 | 1 |  |
| F0A6 | 1 | all zero in the standstill scan |
| F1F0 | 3 | truncated response, to be read again |
| F1F1 | 2 |  |
| F1F3 | 3 | truncated response, to be read again |
| F1F4 | 1 |  |
| F1F5 | 1 | all zero in the standstill scan |
| F1F6 | 1 | all zero in the standstill scan |
| F1F7 | 1 |  |
| F1F9 | 1 | all zero in the standstill scan |
| F1FB | 1 | all zero in the standstill scan |
| FD01 | 3 | truncated response, to be read again |
| FD02 | 3 | truncated response, to be read again |
| FD10 | 3 | truncated response, to be read again |
| FD11 | 3 | truncated response, to be read again |
| FD12 | 3 | truncated response, to be read again |
| FD13 | 3 | truncated response, to be read again |
| FD14 | 3 | truncated response, to be read again |
| FD15 | 3 | truncated response, to be read again |
| FD16 | 3 | truncated response, to be read again |
| FD20 | 3 | truncated response, to be read again |
