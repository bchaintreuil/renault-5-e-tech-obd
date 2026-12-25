# ECU 0xDD: On-board charger and DC/DC

Request `18DADDF1`, response `18DAF1DD`, UDS service `22`. Network name (`F011`): `RZJEVDCDC2`.

133 DIDs answer: 39 identified, 52 probable, 42 unknown. Evidence for the first two: 36 measured, 32 from a source or a standard alone, 23 hypotheses.

Generated from [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) by `tools/build_sheets.py`. Do not edit by hand. No value read on the car is published: the *Example* column holds made-up raw values that only illustrate the formula.

French version: [ecu-dd-charger-dcdc.md](../../fr/pids/ecu-dd-charger-dcdc.md)

## Identified (39)

| DID | Bytes | Confidence | Evidence | Meaning | Decoding | Example | Remarks |
|---|---|---|---|---|---|---|---|
| 3002 | 2 | 5/5 | measured | HV network voltage, downstream of the contactors (V) | raw/10 [V] | 0x0E10 -> 360 V | within 2 V of the pack voltage of the BMS (DADB 229005) in three logs, contactors closed ; falls close to zero when they open, unlike 223032 and 225036: not a pack voltage at that moment |
| 3004 | 2 | 5/5 | measured | Output voltage of the 14 V converter (V) | raw/1000 [V] | 0x34BC -> 13.5 V | within 0.4 V of the 12 V voltage of the supervisor (DADA 22F442) in four logs: same network, another measuring point ; regulated, higher while charging |
| 3005 | 2 | 5/5 | measured | Output current of the 14 V converter (A) | raw/20 [A] | 0x00C8 -> 10 A | times 223004, gives the power 223013 ; equal to the 14 V current of the supervisor (DADA 22013C) in three logs ; the earlier scale raw/10 is withdrawn |
| 3010 | 2 | 5/5 | measured | 12 V network voltage, second measurement (V) | raw/1000 [V] | 0x34BC -> 13.5 V | follows 223004 about 0.1 V below, almost whatever the current ; another point of the network or another measuring channel |
| 3013 | 2 | 5/5 | measured | Power through the 14 V converter (W) | raw [W] |  | equals its output voltage times its output current (223004, 223005) in three logs and, at standstill without a charge and with the climate compressor off, what the battery delivers according to the BMS |
| 3022 | 2 | 5/5 | measured | Temperature of a power electronics stage (°C) | raw/10-52 [°C] |  | followed by the supervisor (DADA 220259) within about 1 °C ; the offset of that byte was checked against the battery and the inlet probes, everything cold ; offset known within 1 °C ; which stage it belongs to is not established ; the earlier offset of 40 read 12 °C too high |
| 3023 | 2 | 5/5 | measured | 12 V network voltage, third measurement (V) | raw/1000 [V] | 0x34BC -> 13.5 V | follows 223004 about 0.3 V below, almost whatever the current ; another point of the network, or a channel with a slightly lower gain |
| 3032 | 2 | 5/5 | measured | HV voltage, battery side of the contactors (V) | raw/10 [V] | 0x0E10 -> 360 V | within 2 V of the pack voltage of the BMS (DADB 229005) in two logs ; keeps it when the contactors open, unlike 223002 and 225008 |
| 3036 | 2 | 5/5 | measured | Temperature of a power electronics stage, second measurement (°C) | raw/10-52 [°C] |  | about 1 °C above 223022, same offset: the same stage or its neighbour ; followed by the supervisor (DADA 220259) within about 1 °C: which of the two it copies is not established |
| 5000 | 2 | 5/5 | measured | AC mains voltage (V) | raw/10 [V] | 0x0E10 -> 360 V | zero without the mains ; equal to the mains voltage of the supervisor (DADA 22304E) in two logs |
| 5002 | 2 | 5/5 | measured | AC mains voltage, measurement no. 2 (V) | raw/10 [V] | 0x0E10 -> 360 V | zero without the mains, plugged in or not ; within 1.5 V of 225000 in two logs |
| 5005 | 2 | 5/5 | measured | Current drawn from the mains, first measurement (A) | (raw-32768)/50 [A] |  | times the mains voltage 225000, gives the power 225011, in two logs ; its whole part is the mains current of the supervisor (DADA 223052) ; zero outside an AC charge |
| 5008 | 2 | 5/5 | measured | HV network voltage, downstream of the contactors, second reading (V) | raw/10 [V] | 0x0E10 -> 360 V | within 2 V of the pack voltage of the BMS (DADB 229005) in three logs, contactors closed ; falls close to zero when they open, like 223002 |
| 5009 | 2 | 5/5 | measured | High-voltage output current of the charger (A) | raw/100 [A] |  | in AC charge, equals the current entering the battery plus what the 14 V converter takes ; outside an AC charge it is not zero when the climate compressor runs, reads too high at low power and saturates near 2 A: do not use it to measure the compressor |
| 5011 | 2 | 5/5 | measured | Power drawn from the mains by the on-board charger (W) | raw-30000 [W] |  | equals the mains voltage times the mains current (225000, 225005) in two logs, and the power of the supervisor (DADA 22502C) ; more than what enters the battery: the difference is the losses of the charger and what the 14 V network takes ; zero outside an AC charge, DC fast charge included |
| 5036 | 2 | 5/5 | measured | HV voltage, battery side of the contactors, second reading (V) | raw/10 [V] | 0x0E10 -> 360 V | within 2 V of the pack voltage of the BMS (DADB 229005) in two logs ; keeps it when the contactors open, unlike 223002 and 225008 |
| DF01 | 32 | 5/5 | source | Bitmap of the readable DIDs of block 0x01xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DF03 | 32 | 5/5 | source | Bitmap of the readable DIDs of block 0x03xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DF30 | 32 | 5/5 | source | Bitmap of the readable DIDs of block 0x30xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DF50 | 32 | 5/5 | source | Bitmap of the readable DIDs of block 0x50xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DFDF | 32 | 5/5 | source | Bitmap of the readable DIDs of block 0xDFxx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DFEC | 32 | 5/5 | source | Bitmap of the readable DIDs of block 0xECxx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DFEE | 32 | 5/5 | source | Bitmap of the readable DIDs of block 0xEExx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DFF0 | 32 | 5/5 | source | Bitmap of the readable DIDs of block 0xF0xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DFF1 | 32 | 5/5 | source | Bitmap of the readable DIDs of block 0xF1xx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| DFFD | 32 | 5/5 | source | Bitmap of the readable DIDs of block 0xFDxx |  |  | verified: the bitmap announces exactly the DIDs that answered the scan |
| F182 | 10 | 5/5 | source | applicationDataIdentification |  |  | ISO 14229 standard DID |
| F187 | 10 | 5/5 | source | vehicleManufacturerSparePartNumber (part number) | 296054290R |  | ISO 14229 standard DID |
| F188 | 10 | 5/5 | source | vehicleManufacturerECUSoftwareNumber | 296E27502R |  | ISO 14229 standard DID |
| F18A | 10 | 5/5 | source | systemSupplierIdentifier (supplier) | EVTECH |  | ISO 14229 standard DID |
| F18C | 20 | 5/5 | source | ECUSerialNumber |  |  | ISO 14229 standard DID ; serial number: do not publish it |
| F18E | 10 | 5/5 | source | vehicleManufacturerKitAssemblyPartNumber |  |  | ISO 14229 standard DID |
| F190 | 17 | 5/5 | source | VIN |  |  | ISO 14229 standard DID ; identifies the car: never publish its content |
| F191 | 10 | 5/5 | source | vehicleManufacturerECUHardwareNumber | 296052212R |  | ISO 14229 standard DID |
| F194 | 10 | 5/5 | source | systemSupplierECUSoftwareNumber | D200 |  | ISO 14229 standard DID |
| F195 | 32 | 5/5 | source | systemSupplierECUSoftwareVersionNumber | 3077 |  | ISO 14229 standard DID |
| F196 | 10 | 5/5 | source | exhaustRegulationOrTypeApprovalNumber | HMLGTXXXXX |  | ISO 14229 standard DID |
| F197 | 32 | 5/5 | source | systemNameOrEngineType | 296054290R |  | ISO 14229 standard DID |
| 5024 | 2 | 4/5 | measured | Mains frequency (Hz) | raw/10 [Hz] ; 0 without the mains | 0x01F4 -> 50 Hz | close to 50 Hz whenever the mains is present, in three logs ; no other reading of the frequency in the car |

## Probable (52)

| DID | Bytes | Confidence | Evidence | Meaning | Decoding | Example | Remarks |
|---|---|---|---|---|---|---|---|
| 3020 | 1 | 4/5 | measured | Charge active, internal state | 132 during an active charge, AC or DC ; 52 otherwise ; 0, 92 or 100 in the transitions |  | agrees with the charge state of the supervisor (DADA 223050) in two logs ; not a temperature |
| 3021 | 1 | 4/5 | measured | Charge active, second internal state | 133 during an active charge, AC or DC ; 116 otherwise ; 100 in the transitions |  | agrees with the charge state of the supervisor (DADA 223050) in two logs ; follows 223020 |
| 5001 | 2 | 4/5 | measured | Mains present, state of the charger | 130 or 131 with the mains present (AC charge) ; 133 or 134 without the mains ; 132 read once at the stop of a charge, and in the full scan with the mains present but almost no current |  | agrees with 225015 in five logs, the announced stop, unplug, replug and restart included ; what separates 130 from 131 and 133 from 134 is not established ; to know whether the mains is present, read 225015 |
| 5006 | 2 | 4/5 | measured | Current drawn from the mains, second measurement (A) | (raw-32768)/50 [A] |  | within 0.35 A of the current deduced from the power and the voltage, in two logs ; the supervisor copies the first measurement (225005), not this one ; zero outside an AC charge |
| 500A | 2 | 4/5 | measured | Voltage of the intermediate DC bus of the charger? (V) | raw/20 [V] |  | about 30 V above the battery voltage during an AC charge, in two logs ; falls over several minutes once the mains is cut, close to zero at rest ; the role is an assumption |
| 500B | 1 | 4/5 | measured | Mains present, other coding | 5 with the mains present (AC charge), 3 otherwise |  | agrees with the mains voltage 225000 in three logs, DC fast charge included ; not a charge in progress |
| 5010 | 2 | 4/5 | measured | Power drawn from the mains, second reading (W) | raw/2 [W] |  | equal to 225011 in two logs ; zero outside an AC charge |
| 5015 | 1 | 4/5 | measured | Mains present | 1 with the mains present (AC charge), 0 otherwise, DC fast charge included |  | agrees with the mains voltage 225000 in five logs ; for a charge in progress, see 223020 |
| 5020 | 1 | 4/5 | measured | Mains present, second reading | 1 with the mains present (AC charge), 0 otherwise, DC fast charge included |  | agrees with the mains voltage 225000 in five logs ; for a charge in progress, see 223020 |
| 5030 | 1 | 4/5 | measured | Mains present, other coding | 1 with the mains present (AC charge), 4 otherwise |  | agrees with the mains voltage 225000 in three logs, DC fast charge included ; not a charge in progress |
| 5032 | 2 | 4/5 | measured | Maximum current announced by the pilot signal (A) | raw/10 [A] ; 0 without an AC plug | 0x0064 -> 10 A | given back by the pilot duty cycle of the supervisor (DADA 22E187 x 0.6 A) ; equal to the rating of the wallbox during the charge, slightly above it when plugged in and waiting, for a reason not established ; one wallbox rating seen only |
| F010 | 16 | 4/5 | source | Fingerprint (programming fingerprint) |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) ; may hold part of a serial number: do not publish its content |
| F011 | 10 | 4/5 | source | IndexSrvData (name of the ECU diagnostic database) | RZJEVDCDC2 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F012 | 10 | 4/5 | source | Manufacturer software number (Ref C) | 296E27502R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A0 | 1 | 4/5 | source | diagnosticVersion | 11 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A1 | 10 | 4/5 | source | Part number (Nissan variant) | 296054290R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A2 | 10 | 4/5 | source | Configuration file reference | 296054290R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| 3000 | 2 | 3/5 | measured | Vehicle speed (km/h) | raw/100 [km/h] |  | equal to the speed of the supervisor (DADA 2230CE) in the only road log that reads it ; zero at standstill |
| 3003 | 2 | 3/5 | measured | HV current used to compute 223012 (role not established) | raw/100 [A]? |  | 223012 is this value times the battery voltage, in three logs ; larger than what the 14 V converter draws at standstill: not its input current |
| 3006 | 2 | 3/5 | measured | Voltage of an internal stage? (V) | raw/10 [V] |  | about 1 V below the battery voltage while that voltage is above about 366 V, fixed at 365 V below it, in three logs ; falls close to zero within about ten seconds when the contactors open and comes back when they close, seen once ; the role is an assumption ; neither a power nor a nominal value |
| 3012 | 2 | 3/5 | measured | Power, limit or reserve? (W) | raw [W] |  | equals 223003 times the battery voltage in three logs ; most often a few hundred watts above the converter power 223013, sometimes less ; at standstill, above what the battery delivers when the climate compressor is off, below it when the compressor runs: not a consumption |
| 3015 | 2 | 3/5 | measured | Two-level quantity that follows an active charge (nature not established) | 249 or 250 during an active charge, AC or DC ; 270 otherwise |  | agrees with the charge state of the supervisor (DADA 223050) in two logs |
| 3035 | 2 | 3/5 | measured | Raw signal of the current sensor of the 14 V converter? (mV) | raw = 2500 + 9.5 x current [A] |  | follows the output current 223005 in three logs ; the nature of the signal is an assumption |
| 501F | 1 | 3/5 | measured | Slow thermal quantity of the charger (unit not established) | raw |  | rises by a few units during a charge, AC or DC ; republished by the supervisor (DADA 2230B2) ; neither raw nor raw-40 gives a possible temperature in °C |
| 5029 | 2 | 3/5 | measured | Mains current limit or setpoint? (A) | (raw-2046)/10 [A] |  | steady at the rating of the wallbox during two AC charges, zero without the mains, without the noise of the measurements 225005 and 225006 ; one wallbox rating seen only ; a quantity, not a state as first published ; in the full scan, plugged in with the charger hardly loaded, it held the small current really drawn while the pilot (225032) still announced the rating: a setpoint rather than the limit of the wallbox (hypothesis) ; the logs do not show whether it rises before the current |
| F013 | 10 | 3/5 | source | Secondary Operational Reference |  |  | same DID named in CanZE (ABS-VDC) |
| F111 | 10 | 3/5 | source | VehicleManufacturerECUHardwareNumber_DAI |  |  | same DID named in CanZE (ABS-VDC) |
| F121 | 20 | 3/5 | source | VehicleManufacturerECUSoftwareNumber_DAI |  |  | same DID named in CanZE (ABS-VDC) |
| 3001 | 2 | 2/5 | hypothesis | Temperature of a part of the charger? (°C) | raw/10-52 [°C]? |  | rises slowly during an AC charge ; scale and offset borrowed from 223022, nothing to compare with |
| 5017 | 2 | 2/5 | hypothesis | Nominal mains frequency (Hz) | raw/10 [Hz] | 0x01F4 -> 50 Hz | constant in the live logs, even when unplugged: a nominal value or a setting, not a measurement ; for the measured frequency, see 225024 |
| 5021 | 2 | 2/5 | hypothesis | Temperature of a part of the charger? (°C) | raw/10-52 [°C]? |  | rises slowly during an AC charge ; scale and offset borrowed from 223022, plausible with the car cold ; the earlier offset of 40 read 12 °C too high |
| 5022 | 2 | 2/5 | hypothesis | Temperature of a part of the charger? (°C) | raw/10-52 [°C]? |  | rises slowly during an AC charge ; scale and offset borrowed from 223022, plausible with the car cold ; the earlier offset of 40 read 12 °C too high |
| 5025 | 1 | 2/5 | hypothesis | Nominal mains voltage (V)? | raw [V] |  | constant in live logging, even when unplugged: nominal value, not a measurement |
| EC01 | 32 | 2/5 | hypothesis | DID bitmap of block 0x01xx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| EC03 | 32 | 2/5 | source | DID bitmap of block 0x03xx, other attribute (write, I/O control?) |  |  | same structure as DFxx ; announces exactly the DIDs of block 03xx that answered ; the attribute is not established |
| ECDF | 32 | 2/5 | hypothesis | DID bitmap of block 0xDFxx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| ECF0 | 32 | 2/5 | hypothesis | DID bitmap of block 0xF0xx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| ECF1 | 32 | 2/5 | hypothesis | DID bitmap of block 0xF1xx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| ECFD | 32 | 2/5 | hypothesis | DID bitmap of block 0xFDxx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| EE02 | 32 | 2/5 | hypothesis | DID bitmap of block 0x02xx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| EEDF | 32 | 2/5 | hypothesis | DID bitmap of block 0xDFxx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| EEFF | 32 | 2/5 | hypothesis | DID bitmap of block 0xFFxx, other attribute (write, I/O control?) |  |  | same structure as DFxx |
| F0A0 | 1 | 2/5 | hypothesis | FOTA Status |  |  | same DID named in CanZE (LBC2), with another length ; constant in every log: not testable |
| F0A1 | 10 | 2/5 | hypothesis | FOTA_Resume flag and Address |  |  | same DID named in CanZE (S-GW3), with another length ; constant in every log: not testable |
| F0A5 | 1 | 2/5 | hypothesis | FOTA cancel counter |  |  | same DID named in CanZE (LBC2) ; constant in every log: not testable |
| 3007 | 1 | 1/5 | hypothesis | State reset on plug-in | a steady value in normal operation |  | goes through other values for a few seconds when the cable is plugged back in ; same behaviour on 223030, 223033 and 223034 |
| 3030 | 1 | 1/5 | hypothesis | State reset on plug-in | a steady value in normal operation |  | goes through other values for a few seconds when the cable is plugged back in ; same behaviour on 223007, 223033 and 223034 |
| 3033 | 1 | 1/5 | hypothesis | State reset on plug-in | a steady value in normal operation |  | goes through other values for a few seconds when the cable is plugged back in ; same behaviour on 223007, 223030 and 223034 |
| 3034 | 1 | 1/5 | hypothesis | State reset on plug-in | a steady value in normal operation |  | goes through other values for a few seconds when the cable is plugged back in ; same behaviour on 223007, 223030 and 223033 |
| 5003 | 2 | 1/5 | hypothesis | Charger quantity active in AC charge only (nature not established) | raw |  | a few tens during an AC charge, proportional to the battery voltage ; a few units otherwise ; seen in two charges |
| 5004 | 2 | 1/5 | hypothesis | Charger quantity active in AC charge only (nature not established) | raw |  | a few tens during an AC charge, noisy ; a few units otherwise ; no relation found with the other readings |
| 5023 | 2 | 1/5 | hypothesis | Temperature of a part of the charger? (°C) | raw/10-52 [°C]? |  | rises slowly during an AC charge ; scale and offset borrowed from 223022, but it reads several degrees above the other probes with the car cold |

## Unknown (42)

| DID | Bytes | Remarks |
|---|---|---|
| 0147 | 68 | table or structure ; changes in live logs, for a reason not found |
| 0148 | 1 | all zero in the standstill scan ; constant in the 3 live logs that read it |
| 0300 | 1 | all 0xFF ; constant in the 3 live logs that read it |
| 0301 | 1 | all zero in the standstill scan ; constant in the 3 live logs that read it |
| 3011 | 2 | constant while the 12 V network voltage changes: not the 12 V network voltage ; a fixed reference or setpoint? |
| 3016 | 1 | constant in the 3 live logs that read it |
| 3017 | 1 | all zero in the standstill scan ; constant in the 3 live logs that read it |
| 3024 | 1 | earlier reading as a converter temperature withdrawn: it barely moves while 223022 and 223036 change by more than 10 °C |
| 3031 | 1 | changed only once, around an AC charge ; no explanation found |
| 5007 | 2 | steady at 32768 outside an AC charge, a few units above it during one: a small signed quantity of the mains side? |
| 5012 | 2 | same coding as 225011 (zero at 30000), always at zero within 1 W |
| 5013 | 1 | constant at 1 in three logs, DC fast charge included |
| 5014 | 1 | all zero in the standstill scan ; constant in the 3 live logs that read it |
| 5016 | 1 | all zero in the standstill scan ; constant in the 3 live logs that read it |
| 5018 | 2 | all zero in the standstill scan ; constant in the 3 live logs that read it |
| 5019 | 1 | constant in the 3 live logs that read it |
| 501A | 1 | constant in the 3 live logs that read it |
| 501B | 1 | constant in the 3 live logs that read it |
| 501C | 1 | constant in the 3 live logs that read it |
| 501D | 1 | constant in the 3 live logs that read it |
| 501E | 1 | all zero in the standstill scan ; constant in the 3 live logs that read it |
| 5026 | 2 | changes from one read to the next, charging or not |
| 5027 | 2 | all zero in the standstill scan ; constant in the 3 live logs that read it |
| 5028 | 2 | all zero in the standstill scan ; constant in the 3 live logs that read it |
| 5031 | 2 | all zero in the standstill scan ; constant in the 3 live logs that read it |
| 5033 | 1 | all zero in the standstill scan ; constant in the 3 live logs that read it |
| 5034 | 1 | all zero in the standstill scan ; constant in the 3 live logs that read it |
| 5035 | 1 | constant in the 3 live logs that read it |
| 5037 | 2 | changes in live logs, for a reason not found |
| 5070 | 5 | text of 5 characters, constant ; may be specific to the car: do not publish its content |
| 5071 | 5 | text of 5 characters, constant ; may be specific to the car: do not publish its content |
| 5072 | 5 | text of 5 characters, constant ; may be specific to the car: do not publish its content |
| 5073 | 5 | text of 5 characters, constant ; may be specific to the car: do not publish its content |
| 5074 | 5 | text of 5 characters, constant ; may be specific to the car: do not publish its content |
| 5075 | 5 | text of 5 characters, constant ; may be specific to the car: do not publish its content |
| F062 | 1 | all 0xFF ; constant in the 3 live logs that read it |
| F0A2 | 1 | constant in the 3 live logs that read it |
| F0AA | 6 | first 4 bytes constant in the 3 live logs that read it |
| F0AB | 6 | first 4 bytes constant in the 3 live logs that read it |
| FD01 | 256 | opaque block (key, signature or certificate?): do not publish its content ; first 4 bytes constant in the 3 live logs that read it |
| FD02 | 256 | opaque block (key, signature or certificate?): do not publish its content ; first 4 bytes constant in the 3 live logs that read it |
| FD03 | 256 | opaque block (key, signature or certificate?): do not publish its content ; first 4 bytes constant in the 3 live logs that read it |
