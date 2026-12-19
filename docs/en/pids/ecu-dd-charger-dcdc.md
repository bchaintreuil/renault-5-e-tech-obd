# ECU 0xDD: On-board charger and DC/DC

Request `18DADDF1`, response `18DAF1DD`, UDS service `22`. Network name (`F011`): `RZJEVDCDC2`.

133 DIDs answer: 30 identified, 53 probable, 50 unknown.

Generated from [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) by `tools/build_sheets.py`. Do not edit by hand. No value read on the car is published: the *Example* column holds made-up raw values that only illustrate the formula.

French version: [ecu-dd-charger-dcdc.md](../../fr/pids/ecu-dd-charger-dcdc.md)

## Identified (30)

| DID | Bytes | Confidence | Meaning | Decoding | Example | Evidence and remarks |
|---|---|---|---|---|---|---|
| 3002 | 2 | 5/5 | HV voltage (V) | raw/10 [V] | 0x0E10 -> 360 V | same as the BMS pack voltage ; changes between two reads ; equals the Mode 01 pack voltage in live logging |
| 3004 | 2 | 5/5 | DC/DC 12 V output voltage (V) | raw/1000 [V] | 0x34BC -> 13.5 V | changes between two reads ; higher while charging than otherwise, like the voltage measured by the adapter |
| 3032 | 2 | 5/5 | HV voltage, measurement no. 2 (V) | raw/10 [V] | 0x0E10 -> 360 V | same as the BMS pack voltage ; changes between two reads ; equals the Mode 01 pack voltage in live logging |
| 5000 | 2 | 5/5 | AC mains voltage (V) | raw/10 [V] | 0x0E10 -> 360 V | mains-level value that moves slightly between two reads ; car plugged in (AC) during the scan ; changes between two reads ; mains voltage while charging, near zero as soon as charging stops, even with the cable plugged |
| 5002 | 2 | 5/5 | AC mains voltage, measurement no. 2 (V) | raw/10 [V] | 0x0E10 -> 360 V | mains-level value with the car plugged in (AC) ; changes between two reads ; mains voltage while charging, near zero as soon as charging stops, even with the cable plugged |
| 5008 | 2 | 5/5 | HV voltage seen by the charger (V) | raw/10 [V] | 0x0E10 -> 360 V | same as the BMS pack voltage ; equals the Mode 01 pack voltage in live logging |
| 5024 | 2 | 5/5 | Mains frequency (Hz) | raw/10 [Hz] | 0x01F4 -> 50 Hz | mains frequency with the car plugged in (AC) ; mains frequency while charging, zero otherwise |
| 5036 | 2 | 5/5 | HV voltage seen by the charger, measurement no. 2 (V) | raw/10 [V] | 0x0E10 -> 360 V | same as the BMS pack voltage ; equals the Mode 01 pack voltage in live logging |
| DF01 | 32 | 5/5 | Bitmap of the readable DIDs of block 0x01xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DF03 | 32 | 5/5 | Bitmap of the readable DIDs of block 0x03xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DF30 | 32 | 5/5 | Bitmap of the readable DIDs of block 0x30xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DF50 | 32 | 5/5 | Bitmap of the readable DIDs of block 0x50xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DFDF | 32 | 5/5 | Bitmap of the readable DIDs of block 0xDFxx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DFEC | 32 | 5/5 | Bitmap of the readable DIDs of block 0xECxx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DFEE | 32 | 5/5 | Bitmap of the readable DIDs of block 0xEExx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DFF0 | 32 | 5/5 | Bitmap of the readable DIDs of block 0xF0xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DFF1 | 32 | 5/5 | Bitmap of the readable DIDs of block 0xF1xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DFFD | 32 | 5/5 | Bitmap of the readable DIDs of block 0xFDxx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| F182 | 10 | 5/5 | applicationDataIdentification |  |  | ISO 14229 standard DID |
| F187 | 10 | 5/5 | vehicleManufacturerSparePartNumber (part number) | 296054290R |  | ISO 14229 standard DID |
| F188 | 10 | 5/5 | vehicleManufacturerECUSoftwareNumber | 296E27502R |  | ISO 14229 standard DID |
| F18A | 10 | 5/5 | systemSupplierIdentifier (supplier) | EVTECH |  | ISO 14229 standard DID |
| F18C | 20 | 5/5 | ECUSerialNumber |  |  | ISO 14229 standard DID |
| F18E | 10 | 5/5 | vehicleManufacturerKitAssemblyPartNumber |  |  | ISO 14229 standard DID |
| F190 | 17 | 5/5 | VIN |  |  | ISO 14229 standard DID |
| F191 | 10 | 5/5 | vehicleManufacturerECUHardwareNumber | 296052212R |  | ISO 14229 standard DID |
| F194 | 10 | 5/5 | systemSupplierECUSoftwareNumber | D200 |  | ISO 14229 standard DID |
| F195 | 32 | 5/5 | systemSupplierECUSoftwareVersionNumber | 3077 |  | ISO 14229 standard DID |
| F196 | 10 | 5/5 | exhaustRegulationOrTypeApprovalNumber | HMLGTXXXXX |  | ISO 14229 standard DID |
| F197 | 32 | 5/5 | systemNameOrEngineType | 296054290R |  | ISO 14229 standard DID |

## Probable (53)

| DID | Bytes | Confidence | Meaning | Decoding | Example | Evidence and remarks |
|---|---|---|---|---|---|---|
| 3010 | 2 | 4/5 | 12 V voltage (V) | raw/1000 [V] | 0x34BC -> 13.5 V | changes between two reads ; follows 223004, slightly lower |
| 3023 | 2 | 4/5 | 12 V voltage (V) | raw/1000 [V] | 0x34BC -> 13.5 V | follows 223004, slightly lower |
| 5032 | 2 | 4/5 | Maximum allowed AC current (A) | raw/10 [A] | 0x0064 -> 10 A | usual value for a single-phase socket or wallbox ; equals the socket rating while charging, zero when unplugged, slightly higher when plugged and waiting |
| F010 | 16 | 4/5 | Fingerprint (programming fingerprint) |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F011 | 10 | 4/5 | IndexSrvData (name of the ECU diagnostic database) | RZJEVDCDC2 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F012 | 10 | 4/5 | Manufacturer software number (Ref C) | 296E27502R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A0 | 1 | 4/5 | diagnosticVersion | 11 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A1 | 10 | 4/5 | Part number (Nissan variant) | 296054290R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A2 | 10 | 4/5 | Configuration file reference | 296054290R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| 3005 | 2 | 3/5 | DC/DC 12 V output current (A) | raw/10 [A] | 0x0064 -> 10 A | changes between two reads ; varies with the 12 V load in live logging, not cross-checked |
| 5001 | 2 | 3/5 | Charger state | 131 charging, 133 stopped or unplugged, 134 plugged and waiting, 132 transition |  | follows the announced stop, unplug, replug and restart |
| 5009 | 2 | 3/5 | Charger high-voltage output current (A) | raw/100 |  | slightly above the current received by the battery during an AC charge ; near zero when not charging |
| 5011 | 2 | 3/5 | Charge power (W) | raw-30000 |  | within a few percent of the charge power shown on the dashboard ; zero when not charging |
| 5015 | 1 | 3/5 | Charging in progress | 1 while charging, 0 otherwise |  | follows the announced stop and restart of the charge |
| 5020 | 1 | 3/5 | Charging in progress | 1 while charging, 0 otherwise |  | follows the announced stop and restart of the charge |
| F013 | 10 | 3/5 | Secondary Operational Reference |  |  | same DID named in CanZE (ABS-VDC) |
| F0A0 | 1 | 3/5 | FOTA Status |  |  | same DID named in CanZE (LBC2) |
| F0A1 | 10 | 3/5 | FOTA_Resume flag and Address |  |  | same DID named in CanZE (S-GW3) |
| F0A5 | 1 | 3/5 | FOTA cancel counter |  |  | same DID named in CanZE (LBC2) |
| F111 | 10 | 3/5 | VehicleManufacturerECUHardwareNumber_DAI |  |  | same DID named in CanZE (ABS-VDC) |
| F121 | 20 | 3/5 | VehicleManufacturerECUSoftwareNumber_DAI |  |  | same DID named in CanZE (ABS-VDC) |
| 3015 | 2 | 2/5 | Charge-related state | one value while charging, another otherwise |  | follows the announced stop and restart of the charge |
| 3020 | 1 | 2/5 | Charge-related state | 132 charging, 92 then 52 once stopped, 0 on replug |  | not a temperature |
| 3021 | 1 | 2/5 | Charge-related state | 133 charging, 116 once stopped, 100 on replug |  | follows 223020 |
| 5005 | 2 | 2/5 | Quantity that follows charging | raw-32768 |  | non-zero while charging, zero otherwise ; scale unknown |
| 5006 | 2 | 2/5 | Quantity that follows charging | raw-32768 |  | non-zero while charging, zero otherwise ; scale unknown |
| 500B | 1 | 2/5 | Charge-related state | 5 while charging, 3 otherwise |  | follows the announced stop and restart of the charge |
| 5017 | 2 | 2/5 | Nominal mains frequency (Hz) | raw/10 [Hz] | 0x01F4 -> 50 Hz | mains frequency with the car plugged in (AC) ; fixed value, may also be a setpoint ; constant even when unplugged: nominal value, not a measurement |
| 5025 | 1 | 2/5 | Nominal mains voltage (V)? | raw [V] |  | constant in live logging, even when unplugged: nominal value, not a measurement |
| 5029 | 2 | 2/5 | Charge-related state | one value while charging, another otherwise |  | follows the announced stop and restart of the charge |
| 5030 | 1 | 2/5 | Charge-related state | 1 while charging, 4 otherwise |  | follows the announced stop and restart of the charge |
| EC01 | 32 | 2/5 | DID bitmap of block 0x01xx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| EC03 | 32 | 2/5 | DID bitmap of block 0x03xx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| ECDF | 32 | 2/5 | DID bitmap of block 0xDFxx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| ECF0 | 32 | 2/5 | DID bitmap of block 0xF0xx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| ECF1 | 32 | 2/5 | DID bitmap of block 0xF1xx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| ECFD | 32 | 2/5 | DID bitmap of block 0xFDxx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| EE02 | 32 | 2/5 | DID bitmap of block 0x02xx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| EEDF | 32 | 2/5 | DID bitmap of block 0xDFxx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| EEFF | 32 | 2/5 | DID bitmap of block 0xFFxx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| 3007 | 1 | 1/5 | State reset on plug-in | steady values in normal operation |  | go through other values for a few seconds when the cable is plugged back |
| 3022 | 2 | 1/5 | DC/DC temperature (°C) | raw/10-40 [°C] |  | close to 3024 decoded as raw-40 ; changes between two reads |
| 3024 | 1 | 1/5 | DC/DC temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C |  |
| 3030 | 1 | 1/5 | State reset on plug-in | steady values in normal operation |  | go through other values for a few seconds when the cable is plugged back |
| 3033 | 1 | 1/5 | State reset on plug-in | steady values in normal operation |  | go through other values for a few seconds when the cable is plugged back |
| 3034 | 1 | 1/5 | State reset on plug-in | steady values in normal operation |  | go through other values for a few seconds when the cable is plugged back |
| 5003 | 2 | 1/5 | Quantity that follows charging | raw |  | non-zero while charging, near zero otherwise (22500A floats) ; scale unknown |
| 5004 | 2 | 1/5 | Quantity that follows charging | raw |  | non-zero while charging, near zero otherwise (22500A floats) ; scale unknown |
| 500A | 2 | 1/5 | Quantity that follows charging | raw |  | non-zero while charging, near zero otherwise (22500A floats) ; scale unknown |
| 5010 | 2 | 1/5 | Quantity that follows charging | raw |  | non-zero while charging, near zero otherwise (22500A floats) ; scale unknown |
| 5021 | 2 | 1/5 | Charger temperature (°C) | raw/10-40 [°C] |  | 5021 to 5023 sit together in a plausible temperature range ; changes between two reads |
| 5022 | 2 | 1/5 | Charger temperature (°C) | raw/10-40 [°C] |  | 5021 to 5023 sit together in a plausible temperature range |
| 5023 | 2 | 1/5 | Charger temperature (°C) | raw/10-40 [°C] |  | 5021 to 5023 sit together in a plausible temperature range ; changes between two reads |

## Unknown (50)

| DID | Bytes | Remarks |
|---|---|---|
| 0147 | 68 | table or structure |
| 0148 | 1 | all zero in the standstill scan |
| 0300 | 1 | all 0xFF |
| 0301 | 1 | all zero in the standstill scan |
| 3000 | 2 | all zero in the standstill scan |
| 3001 | 2 |  |
| 3003 | 2 |  |
| 3006 | 2 | constant while the converter current doubles: not its output power |
| 3011 | 2 | constant while the 12 V network voltage changes: not the 12 V network voltage |
| 3012 | 2 | changes between two reads |
| 3013 | 2 | changes between two reads |
| 3016 | 1 |  |
| 3017 | 1 | all zero in the standstill scan |
| 3031 | 1 |  |
| 3035 | 2 | changes between two reads |
| 3036 | 2 | changes between two reads |
| 5007 | 2 |  |
| 5012 | 2 |  |
| 5013 | 1 |  |
| 5014 | 1 | all zero in the standstill scan |
| 5016 | 1 | all zero in the standstill scan |
| 5018 | 2 | all zero in the standstill scan |
| 5019 | 1 |  |
| 501A | 1 |  |
| 501B | 1 |  |
| 501C | 1 |  |
| 501D | 1 |  |
| 501E | 1 | all zero in the standstill scan |
| 501F | 1 |  |
| 5026 | 2 | changes between two reads |
| 5027 | 2 | all zero in the standstill scan |
| 5028 | 2 | all zero in the standstill scan |
| 5031 | 2 | all zero in the standstill scan |
| 5033 | 1 | all zero in the standstill scan |
| 5034 | 1 | all zero in the standstill scan |
| 5035 | 1 |  |
| 5037 | 2 |  |
| 5070 | 5 | ASCII string |
| 5071 | 5 | ASCII string |
| 5072 | 5 | ASCII string |
| 5073 | 5 | ASCII string |
| 5074 | 5 | ASCII string |
| 5075 | 5 | ASCII string |
| F062 | 1 | all 0xFF |
| F0A2 | 1 |  |
| F0AA | 6 |  |
| F0AB | 6 |  |
| FD01 | 256 | opaque block (signature or certificate?) |
| FD02 | 256 | opaque block (signature or certificate?) |
| FD03 | 256 | opaque block (signature or certificate?) |
