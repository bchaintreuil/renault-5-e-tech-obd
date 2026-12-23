# ECU 0xDA: EV supervisor (HEVC, Bosch)

Request `18DADAF1`, response `18DAF1DA`, UDS service `22`. Network name (`F011`): `RBOSCHEVC3`.

1040 DIDs answer: 97 identified, 139 probable, 804 unknown.

Generated from [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) by `tools/build_sheets.py`. Do not edit by hand. No value read on the car is published: the *Example* column holds made-up raw values that only illustrate the formula.

French version: [ecu-da-supervisor.md](../../fr/pids/ecu-da-supervisor.md)

## Identified (97)

| DID | Bytes | Confidence | Meaning | Decoding | Example | Evidence and remarks |
|---|---|---|---|---|---|---|
| 015A | 4 | 5/5 | Absolute time since first power-up (min) | raw-0xFF800000 [min] |  | same DID on the inverter, offset by the time elapsed between the two scans ; consistent with DADB 229261 ; +1 per minute in live logging |
| 015B | 4 | 5/5 | Absolute time since first power-up (s) | raw-0x80000000 [s] |  | +1 per second between two reads ; same DID on the inverter with the expected time offset ; changes between two reads ; +1 per second over a 30 min log |
| 01B9 | 1 | 5/5 | User state of charge (whole %) | raw |  | equals the dashboard state of charge during a DC fast charge and on a trip; the earlier 'temperature' guess is dropped ; not a temperature ; it is the BMS user state of charge (DADB 229002) rounded to the unit ; over eight dashboard readings the displayed value differs from it by up to one point, below at low charge and above at high charge: the name "displayed state of charge" is withdrawn |
| 01F0 | 2 | 5/5 | Vehicle speed (km/h) | raw/100 |  | matches the brake ECU speed (slope within 1 % of unity) ; equal to the brake ECU speed (DA2D 224B04) within its resolution on steady stretches of a road log, with no measurable lag |
| 01F3 | 1 | 5/5 | Brake pedal pressed | 0 released, 1 pressed |  | every announced press found in four logs ; reads 1 with no press while the supervisor is asleep (wake state 22012C at 0), seen during an AC charge |
| 020D | 1 | 5/5 | Selector position | 2 = R, 3 = N, 4 = D |  | every announced selector change found in four logs |
| 020F | 1 | 5/5 | Selector position | 1 = R, 2 = N, 3 = D |  | same instants as 22020D |
| 0215 | 1 | 5/5 | Reverse selected | 1 in R, 3 otherwise |  | in R only, in two logs |
| 026A | 1 | 5/5 | Brake pedal pressed | 1 released, 4 pressed |  | same instants as 2201F3 (agreement above 96 %) |
| 026B | 1 | 5/5 | Brake pedal pressed | 0 released, 1 pressed |  | every announced press found in four logs |
| 0296 | 1 | 5/5 | Parking brake applied | 1 applied, 0 released |  | every announced apply and release found in four logs |
| 02BE | 2 | 5/5 | Minimum cell voltage (V) | raw/100 [V] | 0x0186 -> 3.9 V | changes between two reads ; equal to the pack voltage divided by 92, within a few mV |
| 02BF | 2 | 5/5 | Maximum cell voltage (V) | raw/100 [V] | 0x0186 -> 3.9 V | equal to the pack voltage divided by 92, within a few mV |
| 02C1 | 2 | 5/5 | HV battery voltage (V) | raw/10 [V] | 0x0E10 -> 360 V | within the range of the BMS pack voltage during the scan ; matches the Mode 01 pack voltage within a fraction of a volt, driving and charging ; equal to the BMS pack voltage (DADB 229005) within 0.1 V on steady stretches of a road log, with no measurable lag |
| 0390 | 2 | 5/5 | Brake pedal pressed | 0 released, 36864 pressed (32768 and 45056 transient) |  | same instants as 2201F3 ; another value while charging with ignition off |
| 03F5 | 1 | 5/5 | Brake pedal pressed | 1 released, 4 pressed |  | same instants as 2201F3 (agreement above 96 %) |
| 03F7 | 1 | 5/5 | Brake pedal pressed | 1 released, 2 pressed |  | same instants as 2201F3 |
| 11C8 | 2 | 5/5 | Vehicle speed (km/h) | raw/10 |  | matches the brake ECU speed (slope within 1 % of unity) |
| 309B | 1 | 5/5 | Gear engaged (R or D) | 1 engaged, 0 in N |  | switches at every selector change |
| 309C | 1 | 5/5 | Gear engaged (R or D), inverted | 0 engaged, 1 in N |  | switches at every selector change |
| 30CE | 2 | 5/5 | Vehicle speed (km/h) | raw/100 |  | matches the brake ECU speed (slope within 1 % of unity) |
| 5001 | 2 | 5/5 | Gear engaged (R or D) | 1000 engaged, 0 in N |  | switches at every selector change |
| E10B | 1 | 5/5 | Brake pedal pressed | 0 released, 1 pressed |  | every announced press found in four logs |
| E175 | 2 | 5/5 | Reverse selected | 8192 in R, 0 otherwise |  | in R only, in two logs |
| F0D0 | 3 | 5/5 | Vehicle odometer (whole km) | raw |  | follows the odometer 22F4A6 on three trips |
| F182 | 10 | 5/5 | applicationDataIdentification |  |  | ISO 14229 standard DID |
| F187 | 10 | 5/5 | vehicleManufacturerSparePartNumber (part number) | 237D40976R |  | ISO 14229 standard DID |
| F188 | 10 | 5/5 | vehicleManufacturerECUSoftwareNumber | 237D52288R |  | ISO 14229 standard DID |
| F18A | 10 | 5/5 | systemSupplierIdentifier (supplier) | BOSCH |  | ISO 14229 standard DID |
| F18C | 20 | 5/5 | ECUSerialNumber |  |  | ISO 14229 standard DID |
| F18E | 10 | 5/5 | vehicleManufacturerKitAssemblyPartNumber |  |  | ISO 14229 standard DID |
| F190 | 17 | 5/5 | VIN |  |  | ISO 14229 standard DID |
| F191 | 10 | 5/5 | vehicleManufacturerECUHardwareNumber | 237D40975R |  | ISO 14229 standard DID |
| F194 | 10 | 5/5 | systemSupplierECUSoftwareNumber | A211 |  | ISO 14229 standard DID |
| F195 | 32 | 5/5 | systemSupplierECUSoftwareVersionNumber | 9811 |  | ISO 14229 standard DID |
| F196 | 10 | 5/5 | exhaustRegulationOrTypeApprovalNumber | HMLGT7028R |  | ISO 14229 standard DID |
| F197 | 32 | 5/5 | systemNameOrEngineType | HPCM-HybridPtCtrl |  | ISO 14229 standard DID |
| F40D | 1 | 5/5 | OBD PID $0D: vehicle speed (km/h) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; value consistent with the other ECUs ; confirmed while driving against the brake ECU speed (slope within 1 % of unity) |
| F442 | 2 | 5/5 | OBD PID $42: control module voltage (V, raw/1000) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; value consistent with the other ECUs ; follows the voltage measured by the adapter at rest, in DC fast charge and in AC charge |
| F446 | 1 | 5/5 | OBD PID $46: ambient air temperature (°C, raw-40) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; value consistent with the other ECUs ; plausible while driving, not yet compared with the dashboard |
| F449 | 1 | 5/5 | OBD PID $49: accelerator pedal position D (%, raw/2.55) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; follows the standard pedal position PID while driving |
| F44A | 1 | 5/5 | OBD PID $4A: accelerator pedal position E (%, raw/2.55) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; follows the standard pedal position PID while driving |
| F45B | 1 | 5/5 | OBD PID $5B: hybrid/EV battery pack remaining charge (%, raw/2.55) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; value consistent with the other ECUs ; matches the Mode 01 state of charge within one point while driving |
| F49A | 6 | 5/5 | OBD PID $9A: hybrid/EV system data (HV voltage = bytes 3-4 / 64) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; value consistent with the other ECUs ; bytes 5-6, signed, / 10 give the pack current in A, positive out of the battery: agrees with the BMS current (DADB 229284) on steady stretches of a road log ; voltage and current both lag the BMS readings by about half a second |
| F4A6 | 4 | 5/5 | OBD PID $A6: odometer (km, raw/10) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; value consistent with the other ECUs ; confirmed on three trips |
| 0106 | 1 | 4/5 | Ignition off | 7 off, 0 on |  | inverse of 22E16A, same instants |
| 0129 | 2 | 4/5 | 12 V network voltage (V) | raw/100 [V] | 0x0546 -> 13.5 V | identical to the OBD PID mirror F442 ; same DID on the inverter ; follows 22F442 and the voltage measured by the adapter at rest, in DC fast charge and in AC charge |
| 012C | 1 | 4/5 | Vehicle wake state | 0 asleep (also while charging with ignition off), 1 awake, 3 ready to drive |  | the change to 3 does not depend on selecting D |
| 0159 | 2 | 4/5 | 12 V network voltage, measurement no. 2 (V) | raw/100 [V] | 0x0546 -> 13.5 V | same value as 0129 ; same DID on the inverter ; follows 22F442 and the voltage measured by the adapter at rest, in DC fast charge and in AC charge |
| 017D | 4 | 4/5 | Distance counter in 10 m steps | raw, large offset |  | step count matches the distance driven on two trips (10 m per step) |
| 0193 | 1 | 4/5 | Ready to drive | 4 ready, 0 otherwise |  | switches together with 22012C in three logs |
| 019D | 2 | 4/5 | Motor speed (rpm) | raw-32768 |  | proportional to speed (about 84 rpm per km/h, r > 0.999), negative in reverse |
| 01BA | 1 | 4/5 | Ready to drive | 1 ready, 0 otherwise |  | switches together with 22012C ; 220319 is also 1 while charging |
| 01C2 | 1 | 4/5 | Power state | 1 ready to drive, 2 off, 0 ignition on without ready |  | follows 22E16A and 220193 through repeated off, ignition and ready cycles in two logs ; agrees with the wake state (22012C) and the ignition state (22E16A) on every read of a road log, a DC fast charge log and an AC charge log, including one phase with ignition on without ready |
| 01E8 | 1 | 4/5 | Ignition on | 1 on, 0 off |  | ignition on and off found in two logs |
| 01EB | 2 | 4/5 | Accelerator pedal, track 1 (raw, mV?) | raw |  | follows 22F449 ; non-zero at rest, about three times higher at the largest pedal travel logged |
| 01EC | 2 | 4/5 | Accelerator pedal, track 2 (raw, mV?) | raw |  | half of track 1 (r > 0.999) |
| 0219 | 1 | 4/5 | Ready to drive | 1 ready, 0 otherwise |  | switches together with 22012C ; 220319 is also 1 while charging |
| 0256 | 1 | 4/5 | Combined state: ready to drive or charging | 170 ready to drive, 85 AC charge, 43 DC fast charge, 0 otherwise |  | switches together with 22012C and in both charge types |
| 026F | 2 | 4/5 | State of charge (%) | raw x 100 / 65535 |  | matches the Mode 01 state of charge within one point, like 22F45B ; equal to the BMS user state of charge (DADB 229002) within a hundredth of a point over a road log |
| 02C5 | 1 | 4/5 | Ignition on | 1 on, 0 off |  | ignition on and off found in two logs |
| 02D3 | 1 | 4/5 | Power state, other coding | 6 ready to drive, 3 ignition on without ready, 2 off and awake, 0 supervisor asleep, 5 seen around falling asleep and waking while charging |  | follows 22E16A and 220193 through repeated off, ignition and ready cycles in two logs ; agrees with the wake state (22012C) and the ignition state (22E16A) in a road log and two charge logs ; the values 0 and 5 appear only while charging |
| 0319 | 1 | 4/5 | Ready to drive | 1 ready, 0 otherwise |  | switches together with 22012C ; 220319 is also 1 while charging |
| 033E | 1 | 4/5 | Ignition off | 1 off, 0 on; 3 while charging with ignition off |  | inverse of 22E16A, same instants |
| 0349 | 1 | 4/5 | Ready to drive | 2 ready, 0 otherwise |  | switches together with 22012C |
| 0430 | 4 | 4/5 | Time counter (s) | raw, large offset |  | +1 per second in live logging |
| 3048 | 2 | 4/5 | Charge power (whole kW) | raw |  | matches the charge power in DC fast charge and in AC charge (whole kW), zero when not charging ; equals BMS voltage times current to the kW throughout a second DC fast charge ; the charging station displays a few kW more ; truncated, not rounded, to the whole kW in an AC charge |
| 30C7 | 2 | 4/5 | Wheel speed (rpm) | raw |  | proportional to speed, with a ratio that matches the tyre circumference |
| 30C8 | 2 | 4/5 | Wheel speed (rpm) | raw |  | proportional to speed, with a ratio that matches the tyre circumference |
| 30DC | 2 | 4/5 | Motor speed (rpm), signed | signed 16-bit |  | overlays 22019D |
| 30DF | 4 | 4/5 | Time counter (s) | raw, large offset |  | +1 per second in live logging |
| 30E2 | 4 | 4/5 | Time counter (s) | raw, large offset |  | +1 per second in live logging |
| 318A | 4 | 4/5 | Time counter (s) | raw, large offset |  | +1 per second in live logging |
| 318B | 4 | 4/5 | Time counter (s) | raw, large offset |  | +1 per second in live logging |
| 31A7 | 1 | 4/5 | Ignition on | 1 on, 0 off |  | ignition on and off found in two logs |
| E16A | 1 | 4/5 | Ignition on | 1 on, 0 off |  | ignition on and off found in two logs |
| F0D3 | 3 | 4/5 | Time counter (min) | raw |  | +1 per minute in live logging ; the name 'Display_Temperature' found in another database does not apply |
| F400 | 4 | 4/5 | OBD PID $00: supported PIDs 01-20 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F403 | 2 | 4/5 | OBD PID $03: fuel system status |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F41F | 2 | 4/5 | OBD PID $1F: run time since start (s) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F420 | 4 | 4/5 | OBD PID $20: supported PIDs 21-40 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F440 | 4 | 4/5 | OBD PID $40: supported PIDs 41-60 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F451 | 1 | 4/5 | OBD PID $51: fuel type (8 = electric) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F460 | 4 | 4/5 | OBD PID $60: supported PIDs 61-80 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F461 | 1 | 4/5 | OBD PID $61: driver demanded torque (%, raw-125) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; constant while driving and in every selector position: present but not populated |
| F465 | 2 | 4/5 | OBD PID $65: auxiliary inputs/outputs |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F480 | 4 | 4/5 | OBD PID $80: supported PIDs 81-A0 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F4A0 | 4 | 4/5 | OBD PID $A0: supported PIDs A1-C0 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F4A4 | 4 | 4/5 | OBD PID $A4: transmission actual gear |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; constant while driving and in every selector position: present but not populated |
| F4C0 | 4 | 4/5 | OBD PID $C0: supported PIDs C1-E0 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F4E0 | 4 | 4/5 | OBD PID $E0: supported PIDs E1-FF |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F802 | 17 | 4/5 | OBD InfoType $02: VIN |  |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) |
| F804 | 144 | 4/5 | OBD InfoType $04: calibration identifiers (CALID) | 237D32290R |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) |
| F806 | 36 | 4/5 | OBD InfoType $06: calibration verification numbers (CVN) |  |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) |
| F80A | 20 | 4/5 | OBD InfoType $0A: ECU name | PCM.-PowertrainCtrl |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) |
| F80F | 17 | 4/5 | OBD InfoType $0F: type approval number |  |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) |
| F810 | 1 | 4/5 | OBD InfoType $10: protocol identification |  |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) |

## Probable (139)

| DID | Bytes | Confidence | Meaning | Decoding | Example | Evidence and remarks |
|---|---|---|---|---|---|---|
| 01EF | 1 | 4/5 | Ignition on without ready | 3 in that state, 0 otherwise |  | follows 22E16A and 220193 in two logs ; takes its value again during a phase with ignition on without ready after a DC fast charge, as 22E16A and 22012C show |
| 0295 | 1 | 4/5 | Accelerator pedal released | 1 foot off the pedal, 0 otherwise |  | opposite of the pedal read on 22F449 in three logs |
| 029F | 1 | 4/5 | Driver demand from the accelerator (%) | raw, 0 at rest to 100 at full travel |  | rises faster than pedal travel at mid-stroke, so probably taken after the pedal map ; follows the announced actions in two logs ; on three road logs it rises with the standard pedal position (22F449) faster than proportionally and returns to zero with it |
| 02A8 | 1 | 4/5 | Accelerator pedal travel | raw, 0 at rest to about 250 at full travel |  | proportional to pedal travel ; follows the announced actions in two logs ; on a road log, correlation of 0.9 with the standard pedal position (22F449), zero whenever the pedal is at rest |
| 02A9 | 1 | 4/5 | Accelerator pedal travel, second track | raw, 0 at rest to 255 at full travel |  | proportional to pedal travel ; follows the announced actions in two logs ; on a road log, correlation of 0.95 with the standard pedal position (22F449), zero whenever the pedal is at rest |
| 02D2 | 1 | 4/5 | Hazard lights on | 1 on, 0 off |  | follows the announced hazard lights in three logs |
| 032F | 1 | 4/5 | Bit field: neutral, brake pedal, cruise control or limiter | bit 4 = selector in N, bit 2 = brake pedal pressed, bit 0 = cruise control or speed limiter armed |  | replaces the earlier reading "brake and selector" ; follows the announced actions in two logs ; bit 4 agrees with the selector (22020D) on every read of three later logs ; bit 2 agrees with the brake pedal (2201F3) on a road log, within the polling period ; bit 0 is set whenever the cruise control state (220338) is not off, car switched on |
| 0330 | 1 | 4/5 | Bit field: parking brake and reverse | value 16 = parking brake applied, value 2 = R |  | follows 220296 and 220215 |
| 0338 | 1 | 4/5 | Cruise control state | 0 off, 3 armed, 6 regulating, 4 suspended with a stored speed |  | another value appears briefly when the car becomes ready ; armed and off follow the announced actions in two logs at standstill ; 6 during the whole announced regulation phase and 4 after it in two road logs |
| 3049 | 2 | 4/5 | DC fast charge current (A) | raw |  | close to the battery current during a DC fast charge ; zero during AC charging ; equal to the magnitude of the BMS current (DADB 229284) throughout a second DC fast charge |
| 3050 | 1 | 4/5 | Charging in progress | 1 while the charge current flows, 0 otherwise |  | 1 during a DC fast charge and an AC charge, 0 in every other log ; in a second DC fast charge, 1 from the start to the end of the current, within the polling period of 20 s ; in a second AC charge, 0 while plugged in and waiting for the scheduled start, 1 from the start of the current until it stops: follows the BMS current in AC and in DC |
| 3061 | 4 | 4/5 | Cumulative energy charged (kWh)? | raw-0x80000000 |  | within a few kWh of the BMS counter (DADB 229243) ; increases by whole kWh during a DC fast charge and during an AC charge ; cross-checks DADB 229243 |
| 3063 | 40 | 4/5 | History of the last 10 charges: start time (min, absolute time) | 10 x 4 bytes |  | sequence of decreasing absolute times ; end minus start equals the duration read in 3064 |
| 3064 | 20 | 4/5 | History of the last 10 charges: duration (min) | 10 x 2 bytes |  | equals 3070 minus 3063 for every entry checked |
| 306E | 40 | 4/5 | History of the last 10 charges: odometer (km) | 10 x 4 bytes, raw-0x80000000 |  | first entry equals the current odometer |
| 3070 | 40 | 4/5 | History of the last 10 charges: end time (min, absolute time) | 10 x 4 bytes |  | end minus start equals the duration read in 3064 |
| 5023 | 2 | 4/5 | DC fast charge current (A) | (raw-20000)/10 |  | follows 223049 during a DC fast charge ; zero during AC charging ; equal to the magnitude of the BMS current (DADB 229284) throughout a second DC fast charge |
| 502E | 1 | 4/5 | Target SOC for end of charge (%) | raw [%] | 0x32 -> 50 % | equals the charge limit set by the owner and the end SOC of the latest charges ; unchanged in every live log, the dashboard showing the same limit |
| F010 | 16 | 4/5 | Fingerprint (programming fingerprint) |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F011 | 10 | 4/5 | IndexSrvData (name of the ECU diagnostic database) | RBOSCHEVC3 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F012 | 10 | 4/5 | Manufacturer software number (Ref C) | 237D32290R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F0D1 | 1 | 4/5 | Cycle count (fault-related counter) |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A0 | 1 | 4/5 | diagnosticVersion | 21 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A1 | 10 | 4/5 | Part number (Nissan variant) | 237D40976R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A2 | 10 | 4/5 | Configuration file reference | 237D32101R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F817 | 16 | 4/5 | InfoType $17: recent and cumulative distances (0.1 km) | two 16-bit words, 0.1 km each: recent distance, cumulative distance |  | cumulative word within about 1 km of the odometer ; the first word (0.1 km) advances like the odometer on two trips |
| 0116 | 2 | 3/5 | Powertrain state | 0 to 28 depending on the start-up and driving phase, 256 or 257 while charging |  | sequence 1, 0, 4, 8, 12, 26 at start-up ; 257 in both charge types ; bit 2 follows the brake pedal and bit 3 an engaged gear in one log, so this is a bit field |
| 012B | 2 | 3/5 | Voltage or setpoint of the 14 V converter (V) | raw/100 |  | round values, higher while charging, identical to the output read on DADD 223004 |
| 012D | 2 | 3/5 | Voltage or setpoint of the 14 V converter (V) | raw/100 |  | round values, higher while charging, identical to the output read on DADD 223004 |
| 012E | 2 | 3/5 | Voltage or setpoint of the 14 V converter (V) | raw/100 |  | round values, higher while charging, identical to the output read on DADD 223004 ; drops slightly as soon as the car is no longer ready, in one log |
| 0138 | 2 | 3/5 | Voltage or setpoint of the 14 V converter (V) | raw/100 |  | round values, higher while charging, identical to the output read on DADD 223004 |
| 01FA | 1 | 3/5 | Accelerator pedal at end of travel | 1 at full travel, 0 otherwise |  | follows the announced actions in two logs ; not exercised in the later road and charge logs: unchanged |
| 0272 | 1 | 3/5 | Not ready to drive | 1 ready, 3 otherwise |  | follows 220193 in two logs ; a third value appears for about two minutes at the start of an AC charge |
| 0299 | 1 | 3/5 | Powertrain response setting | 0 normal, 1 eco, 2 sport |  | follows the powertrain response chosen in the custom drive mode, not the drive mode itself ; follows the announced actions in two logs ; stays at its normal value in comfort mode on three later logs ; eco and sport not read again |
| 02C6 | 1 | 3/5 | Speed limiter armed | 1 armed, 0 off |  | changes together with 22032C ; follows the announced actions in two logs ; not exercised in the later road and charge logs: unchanged |
| 031E | 1 | 3/5 | Driver seat belt unfastened | 1 unfastened, 0 fastened |  | does not react to the door alone ; another value seen once with the door open, belt state not recorded ; follows the announced actions in two logs |
| 032C | 1 | 3/5 | Speed limiter armed, other coding | 2 armed, 0 off |  | changes together with 2202C6 ; follows the announced actions in two logs ; not exercised in the later road and charge logs: unchanged |
| 034C | 1 | 3/5 | Driver door open | 1 open, 0 closed |  | follows the announced actions in two logs ; changes several times during an AC charge at moments compatible with the driver getting in and out, not announced |
| 0393 | 2 | 3/5 | Bit field: accelerator end of travel, speed limiter | bit 10 = pedal at end of travel, bit 11 = speed limiter armed |  | the other bits did not change ; follows the announced actions in two logs ; not exercised in the later road and charge logs: unchanged |
| 0442 | 1 | 3/5 | Powertrain response setting, other coding | 1 normal, 3 eco, 2 sport |  | changes together with 220299 ; follows the announced actions in two logs ; stays at its normal value in comfort mode on three later logs ; eco and sport not read again |
| 1086 | 1 | 3/5 | Not ready to drive, other coding | 1 ready, 2 otherwise, 0 briefly during a transition |  | follows 220193 in two logs |
| 3011 | 1 | 3/5 | Real state of charge (%) | raw/2 |  | equals the BMS real SOC (DADB 229001), a few points above the displayed SOC ; follows the BMS real SOC within half a point over a road log |
| 304B | 1 | 3/5 | Charge requested or in progress | 1 from plugging in (also while waiting for a scheduled start) until the charge ends, 0 otherwise |  | 1 during a DC fast charge and an AC charge, 0 in every other log ; in a second DC fast charge, 1 from the start to the end of the current, within the polling period of 20 s ; in a second AC charge, already 1 while plugged in and waiting for the scheduled start, with no current, and 1 again when plugged back in waiting: the reading "1 while the current flows" is withdrawn |
| 304E | 2 | 3/5 | Mains voltage (V) | raw |  | mains-level value during AC charging, zero in DC fast charge and when not charging ; the charger reads the same mains voltage (DADD 225000) |
| 3058 | 1 | 3/5 | Charge flap open or charging system awake | 1 from the opening of the charge flap until shortly after unplugging, 0 otherwise |  | 1 during a DC fast charge and an AC charge, 0 in every other log ; in a second DC fast charge, goes to 1 before the other charge states and returns to 0 last, after unplugging ; in a second AC charge, rises after the announced opening of the charge flap and before the cable is plugged in ; stays at 1 between an unplugging and a replugging |
| 305A | 1 | 3/5 | Charge type | 0 not plugged, 1 AC, 2 DC |  | one charge of each type observed ; second DC fast charge: 2 from the start of the charge until unplugging ; second AC charge: 1 as soon as the cable is plugged in, while waiting for the scheduled start and before any current |
| 3065 | 10 | 3/5 | History of the last 10 charges: SOC at start (%) | 10 x 1 byte |  | values below those of 306D for the same charge |
| 306B | 20 | 3/5 | History of the last 10 charges: maximum power (kW) | 10 x 2 bytes |  | AC charges show low values, DC fast charges reach about the advertised DC maximum of the car (100 kW) |
| 306C | 20 | 3/5 | History of the last 10 charges: average power (kW) | 10 x 2 bytes |  | equals 306B for AC charges, lower for DC fast charges |
| 306D | 10 | 3/5 | History of the last 10 charges: SOC at end (%) | 10 x 1 byte |  | values plausible for an end-of-charge SOC ; the latest charges stop at the charge limit |
| 3076 | 1 | 3/5 | Charge requested or in progress | 1 from plugging in (also while waiting for a scheduled start) until the charge ends, 0 otherwise |  | 1 during a DC fast charge and an AC charge, 0 in every other log ; in a second DC fast charge, 1 from the start to the end of the current, within the polling period of 20 s ; in a second AC charge, already 1 while plugged in and waiting for the scheduled start, with no current, and 1 again when plugged back in waiting: the reading "1 while the current flows" is withdrawn |
| 3083 | 1 | 3/5 | Charge session open | 1 from plugging in until unplugging, also while waiting for a scheduled start, 0 otherwise |  | 1 during a DC fast charge and an AC charge, 0 in every other log ; in a second DC fast charge, stays at 1 after the current stops, until the connector is removed ; second AC charge: 1 while plugged in and waiting, with no current |
| 3089 | 1 | 3/5 | Charge session open | 1 from plugging in until unplugging, also while waiting for a scheduled start, 0 otherwise |  | 1 during a DC fast charge and an AC charge, 0 in every other log ; in a second DC fast charge, stays at 1 after the current stops, until the connector is removed ; second AC charge: 1 while plugged in and waiting, with no current |
| 3093 | 1 | 3/5 | Battery temperature, mean (°C) | raw-40 |  | equals the mean battery temperature of the BMS (DADB 229012) to the whole degree over one road log |
| 30A4 | 1 | 3/5 | Central locking | 1 locked, 0 unlocked |  | follows announced locking in two logs ; also 1 for a moment when the driver door opens |
| 30B3 | 1 | 3/5 | Battery temperature, maximum (°C) | raw-40 [°C] | 0x3C -> 20 °C | equals the maximum battery temperature of the BMS (DADB 229014) to the whole degree over one road log |
| 30B4 | 1 | 3/5 | Battery temperature, minimum (°C) | raw-40 [°C] | 0x3C -> 20 °C | equals the minimum battery temperature of the BMS (DADB 229013) to the whole degree over one road log |
| 30B6 | 1 | 3/5 | Battery coolant temperature (°C) | raw-40 [°C] | 0x3C -> 20 °C | equals the battery inlet coolant temperature of the BMS (DADB 2291CD) to the whole degree over one road log |
| 3145 | 1 | 3/5 | Battery coolant temperature (°C) | raw-40 |  | equals the battery inlet coolant temperature of the BMS (DADB 2291CD) to the whole degree over one road log |
| 3185 | 1 | 3/5 | Charging in progress, with charge type | 2 AC charging, 1 DC charging, 0 or 4 otherwise |  | one charge of each type observed ; second DC fast charge: 1 only while the current flows ; second AC charge: 0 while waiting for the scheduled start, 2 only while the current flows |
| 5003 | 40 | 3/5 | History (10 entries): absolute time (min), charge or preconditioning event | 10 x 4 bytes |  | values close to the current absolute time |
| 5004 | 40 | 3/5 | History (10 entries): absolute time (min) | 10 x 4 bytes |  | first entry identical to 5003 |
| E10F | 2 | 3/5 | Ignition-related state | one value at rest, another with ignition on |  | changes about 30 s after ignition off and returns when ignition comes back, in three logs |
| E138 | 1 | 3/5 | Ignition-related state | one value at rest, another with ignition on |  | changes about 30 s after ignition off and returns when ignition comes back, in three logs |
| E177 | 1 | 3/5 | Charge flap open or charging system awake | 1 from the opening of the charge flap until shortly after unplugging, 0 otherwise |  | 1 during a DC fast charge and an AC charge, 0 in every other log ; in a second DC fast charge, goes to 1 before the other charge states and returns to 0 last, after unplugging ; in a second AC charge, rises after the announced opening of the charge flap and before the cable is plugged in ; stays at 1 between an unplugging and a replugging |
| F013 | 10 | 3/5 | Secondary Operational Reference |  |  | same DID named in CanZE (ABS-VDC) |
| F0A5 | 1 | 3/5 | FOTA cancel counter |  |  | same DID named in CanZE (LBC2) |
| F4B2 | 1 | 3/5 | OBD PID $B2 (SAE J1979DA, content not decoded) |  |  | F4xx range mirrors the OBD PIDs ; PID missing from the reference table used |
| F4B3 | 19 | 3/5 | OBD PID $B3 (SAE J1979DA, content not decoded) |  |  | F4xx range mirrors the OBD PIDs ; PID missing from the reference table used |
| F4BE | 10 | 3/5 | OBD PID $BE (SAE J1979DA, content not decoded) |  |  | F4xx range mirrors the OBD PIDs ; PID missing from the reference table used |
| F816 | 32 | 3/5 | OBD InfoType $16 (SAE J1979-2 usage counters, not decoded) |  |  | F8xx range mirrors the OBD InfoTypes |
| F819 | 24 | 3/5 | OBD InfoType $19 (SAE J1979-2 usage counters, not decoded) |  |  | F8xx range mirrors the OBD InfoTypes |
| F81C | 24 | 3/5 | OBD InfoType $1C (SAE J1979-2 usage counters, not decoded) |  |  | F8xx range mirrors the OBD InfoTypes |
| F81D | 32 | 3/5 | OBD InfoType $1D (SAE J1979-2 usage counters, not decoded) |  |  | F8xx range mirrors the OBD InfoTypes |
| F88B | 8 | 3/5 | OBD InfoType $8B (SAE J1979-2 usage counters, not decoded) |  |  | F8xx range mirrors the OBD InfoTypes |
| F896 | 8 | 3/5 | OBD InfoType $96 (SAE J1979-2 usage counters, not decoded) |  |  | F8xx range mirrors the OBD InfoTypes |
| F8A2 | 8 | 3/5 | OBD InfoType $A2 (SAE J1979-2 usage counters, not decoded) |  |  | F8xx range mirrors the OBD InfoTypes |
| F8A5 | 1 | 3/5 | OBD InfoType $A5 (SAE J1979-2 usage counters, not decoded) |  |  | F8xx range mirrors the OBD InfoTypes |
| F8A6 | 2 | 3/5 | OBD InfoType $A6 (SAE J1979-2 usage counters, not decoded) |  |  | F8xx range mirrors the OBD InfoTypes |
| F8A7 | 2 | 3/5 | OBD InfoType $A7 (SAE J1979-2 usage counters, not decoded) |  |  | F8xx range mirrors the OBD InfoTypes |
| 012F | 1 | 2/5 | State specific to AC charging | raw |  | changes only during AC charging ; constant through repeated off, ignition and ready cycles in two logs, which rules out the ignition-off reading ; did not change during a DC fast charge with the supervisor asleep ; in a second AC charge, changes during two of the supervisor sleep periods and returns afterwards |
| 013C | 1 | 2/5 | 12 V network load | raw |  | rises with the brake pedal, steering, blower and rear defrost, falls with the car off, in one log ; unit unknown |
| 0186 | 1 | 2/5 | Air conditioning system running (cooling or heating)? | 6 on, 1 off |  | same values for cold air and hot air ; changes together with 220186, 22018F, 220401, 223072 and 22E157 in three logs ; which component it reflects is not established ; also takes the running value with the car off in one log, unexplained |
| 018F | 1 | 2/5 | Air conditioning system running (cooling or heating)? | 6 on, 1 off |  | same values for cold air and hot air ; changes together with 220186, 22018F, 220401, 223072 and 22E157 in three logs ; which component it reflects is not established ; also takes the running value with the car off in one log, unexplained |
| 019F | 2 | 2/5 | Longitudinal acceleration? | raw, centred near 10240 |  | correlation of 0.86 with the brake ECU acceleration |
| 01D3 | 40 | 2/5 | Table of odometer values (km) | 10 x 4 bytes, raw-0xFF800000 |  | equals the odometer within 1 km |
| 0265 | 1 | 2/5 | State that follows the supervisor sleep state | raw |  | changes when the wake state (22012C) goes to 0 and returns when it leaves 0, during a DC fast charge with the car switched off ; first seen during AC charging, hence the earlier reading "specific to AC charging", withdrawn ; constant through repeated off, ignition and ready cycles, in which the supervisor does not go to sleep ; in an AC charge during which the supervisor fell asleep and woke several times, active only inside the sleep periods, within the polling period |
| 02AA | 1 | 2/5 | Accelerator pedal, other scale | raw, 0 at rest to 255 at full travel |  | follows the pedal but not proportionally to 2202A8 ; follows the announced actions in two logs |
| 032D | 1 | 2/5 | State that follows the supervisor sleep state | raw |  | changes when the wake state (22012C) goes to 0 and returns when it leaves 0, during a DC fast charge with the car switched off ; first seen during AC charging, hence the earlier reading "specific to AC charging", withdrawn ; constant through repeated off, ignition and ready cycles, in which the supervisor does not go to sleep ; in an AC charge during which the supervisor fell asleep and woke several times, active only inside the sleep periods, within the polling period |
| 032E | 1 | 2/5 | State that follows the supervisor sleep state | raw |  | changes when the wake state (22012C) goes to 0 and returns when it leaves 0, during a DC fast charge with the car switched off ; first seen during AC charging, hence the earlier reading "specific to AC charging", withdrawn ; constant through repeated off, ignition and ready cycles, in which the supervisor does not go to sleep ; in an AC charge during which the supervisor fell asleep and woke several times, active only inside the sleep periods, within the polling period |
| 03E2 | 1 | 2/5 | State that follows the supervisor sleep state | raw |  | changes when the wake state (22012C) goes to 0 and returns when it leaves 0, during a DC fast charge with the car switched off ; first seen during AC charging, hence the earlier reading "specific to AC charging", withdrawn ; constant through repeated off, ignition and ready cycles, in which the supervisor does not go to sleep ; in an AC charge during which the supervisor fell asleep and woke several times, active only inside the sleep periods, within the polling period |
| 03E3 | 1 | 2/5 | State that follows the supervisor sleep state | raw |  | changes when the wake state (22012C) goes to 0 and returns when it leaves 0, during a DC fast charge with the car switched off ; first seen during AC charging, hence the earlier reading "specific to AC charging", withdrawn ; constant through repeated off, ignition and ready cycles, in which the supervisor does not go to sleep ; in an AC charge during which the supervisor fell asleep and woke several times, active only inside the sleep periods, within the polling period |
| 03E4 | 1 | 2/5 | State that follows the supervisor sleep state | raw |  | changes when the wake state (22012C) goes to 0 and returns when it leaves 0, during a DC fast charge with the car switched off ; first seen during AC charging, hence the earlier reading "specific to AC charging", withdrawn ; constant through repeated off, ignition and ready cycles, in which the supervisor does not go to sleep ; in an AC charge during which the supervisor fell asleep and woke several times, active only inside the sleep periods, within the polling period |
| 03E7 | 1 | 2/5 | State that follows the supervisor sleep state | raw |  | changes when the wake state (22012C) goes to 0 and returns when it leaves 0, during a DC fast charge with the car switched off ; first seen during AC charging, hence the earlier reading "specific to AC charging", withdrawn ; constant through repeated off, ignition and ready cycles, in which the supervisor does not go to sleep ; in an AC charge during which the supervisor fell asleep and woke several times, active only inside the sleep periods, within the polling period |
| 03FA | 1 | 2/5 | State that follows the supervisor sleep state | raw |  | changes when the wake state (22012C) goes to 0 and returns when it leaves 0, during a DC fast charge with the car switched off ; first seen during AC charging, hence the earlier reading "specific to AC charging", withdrawn ; constant through repeated off, ignition and ready cycles, in which the supervisor does not go to sleep ; in an AC charge during which the supervisor fell asleep and woke several times, active only inside the sleep periods, within the polling period |
| 0401 | 1 | 2/5 | Air conditioning system running (cooling or heating)? | 40 on, 10 off |  | same values for cold air and hot air ; changes together with 220186, 22018F, 220401, 223072 and 22E157 in three logs ; which component it reflects is not established |
| 0408 | 1 | 2/5 | State that follows the supervisor sleep state | raw |  | changes when the wake state (22012C) goes to 0 and returns when it leaves 0, during a DC fast charge with the car switched off ; first seen during AC charging, hence the earlier reading "specific to AC charging", withdrawn ; constant through repeated off, ignition and ready cycles, in which the supervisor does not go to sleep ; in an AC charge during which the supervisor fell asleep and woke several times, active only inside the sleep periods, within the polling period |
| 3068 | 10 | 2/5 | History of the last 10 charges: temperature (°C), start or battery | 10 x 1 byte, raw-40 |  | plausible temperature range once 40 is subtracted |
| 3069 | 10 | 2/5 | History of the last 10 charges: temperature (°C), end or inlet | 10 x 1 byte, raw-40 |  | plausible temperature range ; 0x28 (0 °C) in empty entries |
| 3072 | 1 | 2/5 | Air conditioning system running (cooling or heating)? | 245 on, 25 off |  | same values for cold air and hot air ; changes together with 220186, 22018F, 220401, 223072 and 22E157 in three logs ; which component it reflects is not established ; takes a value close to the running one for a few minutes at the start of a DC fast charge, car switched off, while the battery coolant temperature rises and 220401 stays off: may reflect a thermal request for the battery as well as cabin air conditioning |
| 3087 | 1 | 2/5 | State specific to AC charging | raw |  | changes only during AC charging ; constant through repeated off, ignition and ready cycles in two logs, which rules out the ignition-off reading ; did not change during a DC fast charge with the supervisor asleep ; in a second AC charge, 1 from shortly after the start of the current until shortly after unplugging, 0 while waiting for the scheduled start |
| 3088 | 1 | 2/5 | Charging in progress (DC fast charge)? | 1 while charging, 0 otherwise |  | 1 from the start to the end of the current in one DC fast charge ; zero in every other log read so far ; zero throughout an AC charge |
| 31D2 | 1 | 2/5 | State related to the driver seat belt | 2 at rest, 1 around belt actions |  | changed once without 22031E changing |
| 5029 | 2 | 2/5 | DC fast charge current setpoint or limit (A) | raw/10 |  | starts high then steps down during a DC fast charge ; zero during AC charging ; in a second DC fast charge the actual current stays above it for most of the charge: not the setpoint being followed |
| 502D | 2 | 2/5 | Charge current quantity | raw/10 ? |  | follows the charge current level in both charge types, scale not understood |
| E157 | 2 | 2/5 | Air conditioning system running (cooling or heating)? | 9599 on, 999 off |  | same values for cold air and hot air ; changes together with 220186, 22018F, 220401, 223072 and 22E157 in three logs ; which component it reflects is not established ; takes a value close to the running one for a few minutes at the start of a DC fast charge, car switched off, while the battery coolant temperature rises and 220401 stays off: may reflect a thermal request for the battery as well as cabin air conditioning |
| F4B7 | 7 | 2/5 | OBD PID $B7: temperatures (°C)? | raw-40 per byte |  | bytes in a plausible temperature range once 40 is subtracted |
| 01A1 | 2 | 1/5 | Follows the pack voltage | raw |  | correlation of 0.975 with 2202C1, scale not understood |
| 0259 | 1 | 1/5 | 12 V network voltage? | raw / 4 ? |  | falls by one step under a heavy 12 V load, in one log |
| 0324 | 1 | 1/5 | Temperature (°C) | raw-40 |  | value within the plausible range for this quantity during the scan, no other evidence |
| 0386 | 1 | 1/5 | Transient event of the driver-assistance control | 0, non-zero during one read cycle |  | non-zero for one cycle when cruise control or the limiter is switched, in two logs |
| 03F2 | 1 | 1/5 | Transient event of the driver-assistance control | 0, non-zero during one read cycle |  | non-zero for one cycle when cruise control or the limiter is switched, in two logs |
| 10D4 | 2 | 1/5 | Driving-related threshold or setpoint | raw |  | one level at standstill, a higher one while driving, an intermediate one while charging |
| 1153 | 2 | 1/5 | Follows the pack voltage | raw |  | correlation of 0.975 with 2202C1, scale not understood |
| 123F | 1 | 1/5 | Heating request? | raw |  | non-zero with heating at maximum in one log, and once without an announced action |
| 304C | 1 | 1/5 | Temperature (°C) | raw-40 |  | value within the plausible range for this quantity during the scan, no other evidence |
| 3052 | 1 | 1/5 | AC-side charge quantity | raw |  | non-zero during AC charging only ; 223052 does not equal the AC current limit read on the charger |
| 3053 | 1 | 1/5 | AC-side charge quantity | raw |  | non-zero during AC charging only ; 223052 does not equal the AC current limit read on the charger |
| 3055 | 1 | 1/5 | AC-side charge quantity | raw |  | non-zero during AC charging only ; 223052 does not equal the AC current limit read on the charger |
| 3056 | 1 | 1/5 | Charge-related quantity | raw |  | non-zero during both charges, not interpreted |
| 306A | 10 | 1/5 | History of the last 10 charges: temperature (°C), other sensor | 10 x 1 byte, raw-40 |  | all 0x28, the rest value of the neighbouring tables |
| 3075 | 2 | 1/5 | Charge-related quantity | raw |  | non-zero during both charges, not interpreted |
| 308C | 1 | 1/5 | Driving-related threshold or setpoint | raw |  | one level at standstill, a higher one while driving, an intermediate one while charging |
| 30A2 | 1 | 1/5 | Charge-related quantity | raw |  | non-zero during both charges, not interpreted |
| 30A3 | 1 | 1/5 | AC-side charge quantity | raw |  | non-zero during AC charging only ; 223052 does not equal the AC current limit read on the charger |
| 30BA | 1 | 1/5 | 12 V network voltage? | raw / 4 ? |  | same behaviour as 220259 |
| 30BC | 1 | 1/5 | Driving-related threshold or setpoint | raw |  | one level at standstill, a higher one while driving, an intermediate one while charging |
| 31D6 | 4 | 1/5 | Charge-related counter? | raw |  | increases during a DC fast charge only |
| 501E | 1 | 1/5 | Temperature (°C) | raw-40 |  | value within the plausible range for this quantity during the scan, no other evidence |
| 501F | 1 | 1/5 | Temperature (°C) | raw-40 |  | value within the plausible range for this quantity during the scan, no other evidence |
| 5025 | 1 | 1/5 | Temperature (°C) | raw-40 |  | value within the plausible range for this quantity during the scan, no other evidence |
| 5026 | 1 | 1/5 | Temperature (°C) | raw-40 |  | value within the plausible range for this quantity during the scan, no other evidence |
| 5027 | 1 | 1/5 | Temperature (°C) | raw-40 |  | value within the plausible range for this quantity during the scan, no other evidence |
| 5028 | 2 | 1/5 | Charge-related quantity | raw |  | non-zero while charging only, not interpreted |
| 502C | 2 | 1/5 | Charge-related quantity | raw |  | non-zero while charging only, not interpreted |
| E10D | 2 | 1/5 | Driving-related threshold or setpoint | raw |  | one level at standstill, a higher one while driving, an intermediate one while charging |
| E141 | 4 | 1/5 | Charge-related quantity | raw |  | non-zero during both charges, not interpreted |
| E149 | 2 | 1/5 | Charge-related quantity | raw |  | non-zero during both charges, not interpreted |
| E187 | 2 | 1/5 | Charge-related quantity | raw |  | non-zero during both charges, not interpreted |

## Unknown (804)

| DID | Bytes | Remarks |
|---|---|---|
| 0107 | 1 |  |
| 0108 | 1 |  |
| 0117 | 1 | all zero in the standstill scan |
| 0118 | 4 |  |
| 0119 | 4 |  |
| 011A | 4 |  |
| 011B | 4 |  |
| 011C | 4 |  |
| 011D | 4 |  |
| 012A | 1 | all zero in the standstill scan |
| 0130 | 2 |  |
| 0131 | 1 | all zero in the standstill scan |
| 0132 | 1 | all zero in the standstill scan |
| 0133 | 1 |  |
| 0134 | 1 |  |
| 0137 | 1 |  |
| 013E | 2 |  |
| 013F | 1 |  |
| 0153 | 1 | all zero in the standstill scan |
| 0154 | 1 | all zero in the standstill scan |
| 0155 | 2 | all zero in the standstill scan |
| 0158 | 1 |  |
| 015C | 2 |  |
| 015D | 2 | constant in every situation: not a 12 V network measurement |
| 015E | 2 |  |
| 015F | 2 |  |
| 016F | 4 |  |
| 0170 | 1 | all zero in the standstill scan |
| 0174 | 2 |  |
| 0178 | 1 | all zero in the standstill scan |
| 0179 | 1 | all zero in the standstill scan |
| 017A | 1 | all zero in the standstill scan |
| 017B | 1 | all zero in the standstill scan |
| 017C | 1 | all zero in the standstill scan |
| 017E | 1 |  |
| 0181 | 1 |  |
| 0182 | 1 | all zero in the standstill scan |
| 0183 | 1 | all zero in the standstill scan |
| 0184 | 1 | all zero in the standstill scan |
| 0185 | 1 | all zero in the standstill scan |
| 0187 | 1 | all zero in the standstill scan |
| 0189 | 2 |  |
| 018A | 4 |  |
| 018B | 1 | all zero in the standstill scan |
| 018C | 2 | all zero in the standstill scan |
| 018D | 2 |  |
| 018E | 2 | all 0xFF |
| 0190 | 1 | all zero in the standstill scan |
| 0191 | 1 |  |
| 0192 | 1 |  |
| 0194 | 1 | all zero in the standstill scan |
| 0195 | 1 |  |
| 0196 | 2 | rises well above any 12 V level while driving: not the 12 V network voltage |
| 0197 | 2 |  |
| 0198 | 2 |  |
| 0199 | 2 |  |
| 019A | 2 |  |
| 019B | 2 | all zero in the standstill scan |
| 019C | 2 |  |
| 019E | 2 | all zero in the standstill scan |
| 01A2 | 4 |  |
| 01A3 | 1 | slow, narrow range ; not a temperature with an offset of 40 |
| 01A4 | 1 |  |
| 01A5 | 1 |  |
| 01A6 | 1 | all zero in the standstill scan |
| 01A7 | 1 | all zero in the standstill scan |
| 01A8 | 1 | all zero in the standstill scan |
| 01A9 | 1 | all zero in the standstill scan |
| 01AA | 1 | all zero in the standstill scan |
| 01AB | 1 | all zero in the standstill scan |
| 01AC | 1 | all zero in the standstill scan |
| 01AD | 1 | all zero in the standstill scan |
| 01AE | 1 | all zero in the standstill scan |
| 01AF | 1 | all zero in the standstill scan |
| 01B0 | 1 | all zero in the standstill scan |
| 01B1 | 1 | all zero in the standstill scan |
| 01B2 | 1 | all zero in the standstill scan |
| 01B3 | 1 | all zero in the standstill scan |
| 01B4 | 1 | all zero in the standstill scan |
| 01B5 | 1 | all zero in the standstill scan |
| 01B6 | 1 | all zero in the standstill scan |
| 01B7 | 2 | all zero in the standstill scan |
| 01B8 | 2 | all zero in the standstill scan |
| 01BE | 2 |  |
| 01BF | 2 |  |
| 01C3 | 1 |  |
| 01C4 | 4 |  |
| 01C5 | 20 | table or structure |
| 01C6 | 120 | table or structure |
| 01C7 | 40 | table or structure |
| 01C8 | 2 |  |
| 01C9 | 120 | all zero in the standstill scan |
| 01CA | 20 | table or structure |
| 01CB | 60 | table or structure |
| 01CC | 20 | table or structure |
| 01CD | 60 | table or structure |
| 01CE | 20 | table or structure |
| 01CF | 60 | table or structure |
| 01D0 | 20 | table or structure |
| 01D1 | 60 | table or structure |
| 01D2 | 120 | table or structure |
| 01D4 | 120 | table or structure |
| 01D5 | 10 | table or structure |
| 01D6 | 30 | all zero in the standstill scan |
| 01D7 | 10 | table or structure |
| 01D8 | 30 | all zero in the standstill scan |
| 01D9 | 40 | table or structure |
| 01DA | 120 | table or structure |
| 01DB | 40 | table or structure |
| 01DC | 120 | table or structure |
| 01DD | 2 |  |
| 01DE | 2 |  |
| 01E3 | 10 | all zero in the standstill scan |
| 01E4 | 40 | table or structure |
| 01E5 | 4 |  |
| 01E6 | 4 |  |
| 01E7 | 10 | all zero in the standstill scan |
| 01E9 | 1 | all zero in the standstill scan |
| 01EA | 2 |  |
| 01ED | 2 |  |
| 01EE | 1 | all zero in the standstill scan |
| 01F5 | 2 | all zero in the standstill scan |
| 01FB | 1 | all zero in the standstill scan |
| 0204 | 1 |  |
| 0205 | 1 | all zero in the standstill scan |
| 020C | 1 | all zero in the standstill scan |
| 0210 | 1 | all zero in the standstill scan |
| 0217 | 1 | all zero in the standstill scan |
| 021B | 1 | all zero in the standstill scan |
| 021C | 2 | all zero in the standstill scan |
| 021D | 2 | all zero in the standstill scan |
| 0223 | 1 | all zero in the standstill scan |
| 0239 | 1 | all zero in the standstill scan |
| 023B | 1 |  |
| 023E | 2 | all zero in the standstill scan |
| 023F | 2 | all zero in the standstill scan |
| 0241 | 2 | all zero in the standstill scan |
| 0242 | 2 | all zero in the standstill scan |
| 0243 | 2 | all zero in the standstill scan |
| 0244 | 2 | all zero in the standstill scan |
| 0245 | 2 | all zero in the standstill scan |
| 0246 | 2 | all zero in the standstill scan |
| 0247 | 2 | all zero in the standstill scan |
| 0249 | 2 | all zero in the standstill scan |
| 024A | 2 | all zero in the standstill scan |
| 0257 | 4 | all zero in the standstill scan |
| 0258 | 2 |  |
| 025D | 4 |  |
| 025E | 2 | all zero in the standstill scan |
| 025F | 1 |  |
| 0261 | 1 |  |
| 0262 | 4 | all 0xFF |
| 0264 | 1 |  |
| 0266 | 1 | all zero in the standstill scan |
| 0267 | 2 | all zero in the standstill scan |
| 0269 | 4 |  |
| 026C | 2 |  |
| 026D | 1 | toggles during climate actions without a clear link, in three logs |
| 026E | 2 | all zero in the standstill scan |
| 0270 | 2 | all zero in the standstill scan |
| 0271 | 1 |  |
| 0273 | 1 | all zero in the standstill scan |
| 0274 | 1 | all zero in the standstill scan |
| 0275 | 1 | all zero in the standstill scan |
| 0276 | 1 | all zero in the standstill scan |
| 0277 | 1 | all zero in the standstill scan |
| 0278 | 1 | all zero in the standstill scan |
| 0279 | 1 | all zero in the standstill scan |
| 027A | 2 | all zero in the standstill scan |
| 0283 | 2 | all zero in the standstill scan |
| 0284 | 1 | all zero in the standstill scan |
| 0285 | 2 | all zero in the standstill scan |
| 0286 | 2 | all zero in the standstill scan |
| 0287 | 2 | all zero in the standstill scan |
| 0288 | 2 | all zero in the standstill scan |
| 0289 | 2 | all zero in the standstill scan |
| 028A | 2 | all zero in the standstill scan |
| 028B | 2 | all zero in the standstill scan |
| 028C | 2 | all zero in the standstill scan |
| 028D | 2 | all zero in the standstill scan |
| 0291 | 1 | all zero in the standstill scan |
| 0292 | 1 |  |
| 0293 | 1 |  |
| 029D | 2 |  |
| 029E | 2 |  |
| 02A1 | 2 |  |
| 02A2 | 2 | all zero in the standstill scan |
| 02A3 | 2 | all zero in the standstill scan |
| 02A6 | 1 |  |
| 02A7 | 1 | all zero in the standstill scan |
| 02B8 | 2 | all zero in the standstill scan |
| 02BD | 2 |  |
| 02C2 | 1 | all zero in the standstill scan |
| 02C3 | 1 |  |
| 02C4 | 1 |  |
| 02C7 | 1 |  |
| 02C8 | 1 |  |
| 02CA | 1 | all zero in the standstill scan |
| 02CC | 1 |  |
| 02CD | 1 | all zero in the standstill scan |
| 02CE | 1 |  |
| 02CF | 1 | all zero in the standstill scan |
| 02D4 | 1 |  |
| 02D5 | 1 | all zero in the standstill scan |
| 0317 | 1 |  |
| 0318 | 1 |  |
| 031A | 1 |  |
| 0323 | 2 |  |
| 0325 | 1 | all zero in the standstill scan |
| 0326 | 2 |  |
| 0327 | 2 | all zero in the standstill scan |
| 0328 | 1 |  |
| 0329 | 1 |  |
| 032A | 2 | all zero in the standstill scan |
| 032B | 2 | all zero in the standstill scan |
| 0331 | 2 | all zero in the standstill scan |
| 0332 | 1 | all zero in the standstill scan |
| 0333 | 2 | all zero in the standstill scan |
| 0334 | 2 | all zero in the standstill scan |
| 0335 | 2 | all zero in the standstill scan |
| 0336 | 1 | all zero in the standstill scan |
| 0337 | 1 | all zero in the standstill scan |
| 0339 | 2 |  |
| 033A | 2 | all zero in the standstill scan |
| 033B | 1 | all zero in the standstill scan |
| 033C | 1 | all zero in the standstill scan |
| 033D | 2 | all zero in the standstill scan |
| 033F | 1 | all zero in the standstill scan |
| 0341 | 1 | all zero in the standstill scan |
| 0342 | 1 | all zero in the standstill scan |
| 0343 | 1 |  |
| 0344 | 1 | all zero in the standstill scan |
| 0345 | 1 |  |
| 0346 | 1 | all zero in the standstill scan |
| 0347 | 1 | all zero in the standstill scan |
| 0348 | 2 | all zero in the standstill scan |
| 034D | 1 | all zero in the standstill scan |
| 034F | 1 | all zero in the standstill scan |
| 0355 | 1 | all zero in the standstill scan |
| 0356 | 1 | all zero in the standstill scan |
| 0357 | 1 | all zero in the standstill scan |
| 0358 | 2 | all zero in the standstill scan |
| 0359 | 4 |  |
| 035A | 20 | table or structure |
| 035B | 4 |  |
| 035C | 6 |  |
| 035F | 1 | all zero in the standstill scan |
| 0361 | 1 | all zero in the standstill scan |
| 0362 | 2 | all zero in the standstill scan |
| 0363 | 2 | all zero in the standstill scan |
| 0364 | 2 | all zero in the standstill scan |
| 0365 | 2 | all zero in the standstill scan |
| 0366 | 2 | all zero in the standstill scan |
| 0367 | 2 | all zero in the standstill scan |
| 0368 | 2 | all zero in the standstill scan |
| 0369 | 2 | all zero in the standstill scan |
| 036A | 2 | all zero in the standstill scan |
| 036B | 2 | all zero in the standstill scan |
| 036C | 2 | all zero in the standstill scan |
| 036D | 2 | all zero in the standstill scan |
| 036E | 2 | all zero in the standstill scan |
| 036F | 2 | all zero in the standstill scan |
| 0370 | 2 | all zero in the standstill scan |
| 0371 | 2 | all zero in the standstill scan |
| 0372 | 2 | all zero in the standstill scan |
| 0373 | 2 | all zero in the standstill scan |
| 0374 | 2 | all zero in the standstill scan |
| 0375 | 2 | all zero in the standstill scan |
| 0376 | 2 | all zero in the standstill scan |
| 0377 | 2 | all zero in the standstill scan |
| 0378 | 2 | all zero in the standstill scan |
| 0379 | 2 | all zero in the standstill scan |
| 037A | 2 | all zero in the standstill scan |
| 0381 | 1 | all zero in the standstill scan |
| 0382 | 2 | all zero in the standstill scan |
| 0383 | 2 | all zero in the standstill scan |
| 0384 | 1 |  |
| 0385 | 2 | all zero in the standstill scan |
| 0387 | 1 |  |
| 0388 | 1 | all zero in the standstill scan |
| 0389 | 1 | all zero in the standstill scan |
| 038B | 4 | all zero in the standstill scan |
| 038C | 4 | all zero in the standstill scan |
| 038D | 4 | all zero in the standstill scan |
| 038E | 2 |  |
| 038F | 2 |  |
| 0391 | 2 |  |
| 0392 | 1 | all zero in the standstill scan |
| 0394 | 2 |  |
| 0395 | 2 | all zero in the standstill scan |
| 0396 | 2 | all 0xFF |
| 0397 | 4 | all zero in the standstill scan |
| 039C | 1 | all zero in the standstill scan |
| 039E | 1 |  |
| 039F | 2 |  |
| 03A1 | 2 | all zero in the standstill scan |
| 03A2 | 2 | all zero in the standstill scan |
| 03A3 | 2 | all zero in the standstill scan |
| 03A5 | 2 | all zero in the standstill scan |
| 03D3 | 1 |  |
| 03D5 | 1 | all zero in the standstill scan |
| 03DB | 2 |  |
| 03DC | 42 | table or structure |
| 03DD | 42 | table or structure |
| 03DE | 84 | table or structure |
| 03DF | 84 | table or structure |
| 03E1 | 1 | all zero in the standstill scan |
| 03E5 | 1 | all zero in the standstill scan |
| 03E6 | 1 | all zero in the standstill scan |
| 03E8 | 1 | all zero in the standstill scan |
| 03E9 | 1 | all zero in the standstill scan |
| 03EA | 1 | all zero in the standstill scan |
| 03EB | 1 | all zero in the standstill scan |
| 03EC | 1 | all zero in the standstill scan |
| 03ED | 1 | all zero in the standstill scan |
| 03EE | 1 | all zero in the standstill scan |
| 03EF | 1 | all zero in the standstill scan |
| 03F0 | 1 | all zero in the standstill scan |
| 03F1 | 1 | all zero in the standstill scan |
| 03F3 | 1 | all zero in the standstill scan |
| 03F4 | 2 | all zero in the standstill scan |
| 03F6 | 1 | all zero in the standstill scan |
| 03F8 | 1 | all zero in the standstill scan |
| 03F9 | 1 | all zero in the standstill scan |
| 03FB | 1 | all zero in the standstill scan |
| 03FC | 1 | all zero in the standstill scan |
| 03FD | 1 | all zero in the standstill scan |
| 03FE | 1 | all zero in the standstill scan |
| 03FF | 1 | all zero in the standstill scan |
| 0402 | 1 | all zero in the standstill scan |
| 0403 | 1 | all zero in the standstill scan |
| 0404 | 1 | all zero in the standstill scan |
| 0405 | 1 | all zero in the standstill scan |
| 0406 | 1 | all zero in the standstill scan |
| 0407 | 1 | all zero in the standstill scan |
| 0409 | 46 | table or structure |
| 040A | 1 | all zero in the standstill scan |
| 040B | 1 |  |
| 040C | 24 | table or structure |
| 040D | 8 |  |
| 040E | 1 |  |
| 040F | 1 | all zero in the standstill scan |
| 0410 | 1 | all zero in the standstill scan |
| 0419 | 28 | table or structure |
| 041B | 8 |  |
| 041C | 2 | all zero in the standstill scan |
| 0431 | 2 | all zero in the standstill scan |
| 0432 | 4 |  |
| 0433 | 4 |  |
| 0434 | 4 |  |
| 0435 | 4 | all zero in the standstill scan |
| 0436 | 4 |  |
| 0437 | 4 | all zero in the standstill scan |
| 0438 | 4 |  |
| 0439 | 4 | all zero in the standstill scan |
| 043B | 4 |  |
| 043C | 4 | all zero in the standstill scan |
| 043D | 4 |  |
| 043E | 4 | all zero in the standstill scan |
| 043F | 4 |  |
| 0441 | 2 | all zero in the standstill scan |
| 0445 | 1 | all zero in the standstill scan |
| 0447 | 1 | all zero in the standstill scan |
| 045F | 2 |  |
| 1087 | 2 | all 0xFF |
| 11CD | 1 | all zero in the standstill scan |
| 11F4 | 1 | all zero in the standstill scan |
| 1243 | 4 |  |
| 1244 | 4 |  |
| 1245 | 4 |  |
| 1246 | 4 |  |
| 3006 | 1 | all zero in the standstill scan |
| 3007 | 1 | all zero in the standstill scan |
| 3031 | 1 | all zero in the standstill scan |
| 303B | 1 |  |
| 303C | 1 | all zero in the standstill scan |
| 3041 | 1 | all zero in the standstill scan |
| 3042 | 2 | constant over a road log |
| 3043 | 1 |  |
| 3044 | 1 | all zero in the standstill scan |
| 3045 | 1 | all zero in the standstill scan |
| 3046 | 1 |  |
| 3047 | 1 | all zero in the standstill scan |
| 304A | 1 | all zero in the standstill scan |
| 304D | 1 |  |
| 304F | 1 | all zero in the standstill scan |
| 3051 | 1 | all zero in the standstill scan |
| 3054 | 1 |  |
| 3057 | 1 |  |
| 3059 | 1 | all zero in the standstill scan |
| 305B | 1 | all zero in the standstill scan |
| 305C | 1 |  |
| 305D | 1 |  |
| 305E | 1 |  |
| 305F | 2 |  |
| 3066 | 2 | all zero in the standstill scan |
| 306F | 10 | all zero in the standstill scan |
| 3071 | 1 |  |
| 3073 | 1 | all zero in the standstill scan |
| 3074 | 1 |  |
| 3077 | 1 | all zero in the standstill scan |
| 3078 | 1 | all zero in the standstill scan |
| 3079 | 1 | all zero in the standstill scan |
| 307A | 1 | all zero in the standstill scan |
| 307B | 1 | all zero in the standstill scan |
| 307C | 1 | all zero in the standstill scan |
| 307D | 1 | all zero in the standstill scan |
| 307E | 1 | all zero in the standstill scan |
| 307F | 1 | all zero in the standstill scan |
| 3081 | 1 | all zero in the standstill scan |
| 3082 | 1 | all zero in the standstill scan |
| 3084 | 1 | all zero in the standstill scan |
| 3085 | 1 | all zero in the standstill scan |
| 3086 | 1 | all zero in the standstill scan |
| 308A | 1 | all zero in the standstill scan |
| 308B | 1 | was read as "specific to AC charging" ; withdrawn: it also changes around switching off and at the start of a DC fast charge |
| 308D | 10 | table or structure |
| 308E | 1 | all zero in the standstill scan |
| 308F | 2 | all zero in the standstill scan |
| 3091 | 1 |  |
| 3092 | 1 |  |
| 3094 | 1 | all zero in the standstill scan |
| 3095 | 1 | all zero in the standstill scan |
| 3096 | 1 | all zero in the standstill scan |
| 3097 | 1 |  |
| 3098 | 1 |  |
| 3099 | 1 | all zero in the standstill scan |
| 309A | 2 | all zero in the standstill scan |
| 309D | 1 |  |
| 309E | 1 | all zero in the standstill scan |
| 309F | 1 |  |
| 30A5 | 2 |  |
| 30AE | 1 | all zero in the standstill scan |
| 30AF | 4 |  |
| 30B0 | 4 |  |
| 30B1 | 4 |  |
| 30B2 | 1 | slow, narrow range ; not a temperature with an offset of 40 |
| 30B5 | 1 |  |
| 30B7 | 2 | all zero in the standstill scan |
| 30B8 | 1 |  |
| 30B9 | 1 |  |
| 30BB | 2 | all zero in the standstill scan |
| 30BD | 16 | table or structure |
| 30BE | 1 |  |
| 30C4 | 10 | table or structure |
| 30CB | 1 |  |
| 30CC | 1 |  |
| 30CF | 2 |  |
| 30D0 | 2 |  |
| 30D1 | 1 | all zero in the standstill scan |
| 30D3 | 2 | changes slowly from day to day: not a cell count |
| 30D4 | 2 | all zero in the standstill scan |
| 30D5 | 1 | all zero in the standstill scan |
| 30D6 | 1 | all zero in the standstill scan |
| 30DA | 2 | all zero in the standstill scan |
| 30E1 | 1 |  |
| 30E3 | 1 | all zero in the standstill scan |
| 30E4 | 1 | all zero in the standstill scan |
| 30E5 | 1 | all zero in the standstill scan |
| 30EE | 1 | was read as "not ready to drive" (one value ready, another otherwise) ; withdrawn: on two road logs it also takes the "not ready" value for minutes while driving |
| 30EF | 1 |  |
| 30F0 | 1 | all zero in the standstill scan |
| 30F1 | 1 |  |
| 30F2 | 20 | all zero in the standstill scan |
| 30F3 | 80 | all zero in the standstill scan |
| 30F4 | 20 | all zero in the standstill scan |
| 30F5 | 20 | all zero in the standstill scan |
| 30F6 | 20 | table or structure |
| 30F7 | 20 | all zero in the standstill scan |
| 30FB | 40 | all zero in the standstill scan |
| 30FC | 20 | all zero in the standstill scan |
| 30FD | 20 | all zero in the standstill scan |
| 30FE | 20 | all zero in the standstill scan |
| 30FF | 20 | table or structure |
| 3101 | 20 | table or structure |
| 3102 | 20 | all zero in the standstill scan |
| 3103 | 20 | table or structure |
| 3104 | 20 | table or structure |
| 3105 | 20 | all zero in the standstill scan |
| 3106 | 20 | table or structure |
| 3107 | 20 | table or structure |
| 3108 | 40 | table or structure |
| 3109 | 20 | table or structure |
| 310A | 40 | table or structure |
| 310B | 40 | all zero in the standstill scan |
| 310C | 40 | all zero in the standstill scan |
| 310D | 40 | all zero in the standstill scan |
| 310E | 40 | table or structure |
| 310F | 40 | table or structure |
| 3110 | 40 | all zero in the standstill scan |
| 3111 | 40 | table or structure |
| 3112 | 40 | table or structure |
| 3113 | 40 | table or structure |
| 3114 | 40 | table or structure |
| 3115 | 20 | table or structure |
| 3116 | 40 | table or structure |
| 3117 | 40 | table or structure |
| 3118 | 40 | table or structure |
| 3119 | 40 | table or structure |
| 311A | 40 | table or structure |
| 311B | 40 | table or structure |
| 311C | 40 | table or structure |
| 311D | 20 | table or structure |
| 311E | 40 | all zero in the standstill scan |
| 311F | 40 | all zero in the standstill scan |
| 3121 | 80 | table or structure |
| 3122 | 40 | all zero in the standstill scan |
| 3123 | 40 | all zero in the standstill scan |
| 3124 | 40 | all zero in the standstill scan |
| 3125 | 160 | table or structure |
| 3126 | 20 | table or structure |
| 3127 | 40 | all zero in the standstill scan |
| 3128 | 40 | all zero in the standstill scan |
| 3129 | 40 | all zero in the standstill scan |
| 312A | 80 | all zero in the standstill scan |
| 312B | 160 | table or structure |
| 312C | 160 | table or structure |
| 312D | 80 | table or structure |
| 312E | 80 | all zero in the standstill scan |
| 312F | 80 | table or structure |
| 3130 | 80 | all zero in the standstill scan |
| 3131 | 80 | all zero in the standstill scan |
| 3132 | 80 | table or structure |
| 3133 | 40 | all zero in the standstill scan |
| 3134 | 80 | all zero in the standstill scan |
| 3135 | 80 | all zero in the standstill scan |
| 3136 | 80 | all zero in the standstill scan |
| 3137 | 80 | all zero in the standstill scan |
| 3138 | 80 | all zero in the standstill scan |
| 3139 | 80 | all zero in the standstill scan |
| 313A | 80 | all zero in the standstill scan |
| 313B | 80 | all zero in the standstill scan |
| 313C | 40 | all zero in the standstill scan |
| 313D | 80 | all zero in the standstill scan |
| 313E | 80 | all zero in the standstill scan |
| 313F | 160 | table or structure |
| 3141 | 1 | all zero in the standstill scan |
| 3142 | 2 | all zero in the standstill scan |
| 3144 | 1 | all zero in the standstill scan |
| 3146 | 3 | truncated response, to be read again |
| 3147 | 80 | table or structure |
| 3148 | 80 | table or structure |
| 314A | 1 |  |
| 314B | 2 | all zero in the standstill scan |
| 314D | 80 | table or structure |
| 314E | 1 |  |
| 314F | 1 | all zero in the standstill scan |
| 3150 | 4 |  |
| 3151 | 2 |  |
| 3152 | 1 |  |
| 3153 | 1 |  |
| 3154 | 2 | all zero in the standstill scan |
| 3155 | 4 |  |
| 3156 | 2 |  |
| 3157 | 1 |  |
| 3158 | 1 |  |
| 3159 | 1 |  |
| 315A | 1 | all zero in the standstill scan |
| 315B | 1 | all zero in the standstill scan |
| 315C | 1 | all zero in the standstill scan |
| 315D | 1 |  |
| 315E | 1 | all zero in the standstill scan |
| 315F | 1 | all zero in the standstill scan |
| 3161 | 1 | all zero in the standstill scan |
| 3162 | 1 | all zero in the standstill scan |
| 3163 | 1 | all zero in the standstill scan |
| 3164 | 1 | all zero in the standstill scan |
| 3165 | 1 | all zero in the standstill scan |
| 3166 | 1 | all zero in the standstill scan |
| 3167 | 1 | all zero in the standstill scan |
| 3168 | 1 | all zero in the standstill scan |
| 3169 | 1 | all zero in the standstill scan |
| 316A | 1 | all zero in the standstill scan |
| 316B | 1 |  |
| 316C | 1 |  |
| 316D | 1 | all zero in the standstill scan |
| 316F | 1 |  |
| 3170 | 1 |  |
| 3171 | 4 | all zero in the standstill scan |
| 3172 | 4 | all zero in the standstill scan |
| 3173 | 4 |  |
| 3174 | 4 |  |
| 3177 | 1 | all zero in the standstill scan |
| 3178 | 1 | all zero in the standstill scan |
| 3179 | 80 | all zero in the standstill scan |
| 317A | 10 | all zero in the standstill scan |
| 317B | 10 | all zero in the standstill scan |
| 317C | 10 | all zero in the standstill scan |
| 317D | 10 | all zero in the standstill scan |
| 317E | 10 | table or structure |
| 317F | 10 | table or structure |
| 3181 | 10 | table or structure |
| 3182 | 20 | all zero in the standstill scan |
| 3183 | 5 | all zero in the standstill scan |
| 3184 | 5 | all zero in the standstill scan |
| 3186 | 1 |  |
| 3190 | 2 | all zero in the standstill scan |
| 3191 | 2 | all zero in the standstill scan |
| 3192 | 2 | all zero in the standstill scan |
| 3193 | 4 | all zero in the standstill scan |
| 3194 | 4 | all zero in the standstill scan |
| 3195 | 2 | all zero in the standstill scan |
| 3196 | 4 | all zero in the standstill scan |
| 3197 | 1 | all zero in the standstill scan |
| 3198 | 1 |  |
| 3199 | 1 | all zero in the standstill scan |
| 319A | 1 | all zero in the standstill scan |
| 319B | 1 | all zero in the standstill scan |
| 319C | 1 | all zero in the standstill scan |
| 319D | 1 | all zero in the standstill scan |
| 319E | 1 | all zero in the standstill scan |
| 319F | 1 | all zero in the standstill scan |
| 31A1 | 1 | all zero in the standstill scan |
| 31A2 | 4 |  |
| 31A3 | 4 |  |
| 31A4 | 4 |  |
| 31A5 | 4 | all zero in the standstill scan |
| 31A8 | 20 | table or structure |
| 31A9 | 20 | table or structure |
| 31AA | 5 | all zero in the standstill scan |
| 31AB | 10 | all zero in the standstill scan |
| 31B3 | 2 | all zero in the standstill scan |
| 31C2 | 1 | all zero in the standstill scan |
| 31C4 | 1 | all zero in the standstill scan |
| 31CB | 1 |  |
| 31CE | 2 |  |
| 31D0 | 1 | all zero in the standstill scan |
| 31D3 | 4 |  |
| 31D4 | 4 |  |
| 31D5 | 4 |  |
| 31D7 | 2 | all zero in the standstill scan |
| 31D8 | 2 |  |
| 31D9 | 4 |  |
| 31E9 | 4 |  |
| 31EA | 4 |  |
| 31EB | 4 | all zero in the standstill scan |
| 31EC | 1 | all zero in the standstill scan |
| 31ED | 2 | all zero in the standstill scan |
| 31F9 | 2 | all zero in the standstill scan |
| 3236 | 1 |  |
| 3481 | 2 |  |
| 5002 | 10 | table or structure |
| 5005 | 20 | table or structure |
| 5006 | 20 | table or structure |
| 5007 | 20 | table or structure |
| 5008 | 10 | table or structure |
| 5009 | 20 | table or structure |
| 500A | 20 | table or structure |
| 500B | 1 | all zero in the standstill scan |
| 500C | 1 | all zero in the standstill scan |
| 500D | 1 | all zero in the standstill scan |
| 500E | 1 | all zero in the standstill scan |
| 500F | 1 | all zero in the standstill scan |
| 5010 | 1 | all zero in the standstill scan |
| 5011 | 1 | all zero in the standstill scan |
| 5013 | 1 | all zero in the standstill scan |
| 5014 | 1 | all zero in the standstill scan |
| 5015 | 1 | all zero in the standstill scan |
| 5016 | 1 | all zero in the standstill scan |
| 5017 | 1 | all zero in the standstill scan |
| 5018 | 1 | all zero in the standstill scan |
| 5019 | 1 | all zero in the standstill scan |
| 501A | 1 | all zero in the standstill scan |
| 501B | 1 |  |
| 501D | 1 | all zero in the standstill scan |
| 5021 | 2 |  |
| 5022 | 2 |  |
| 5024 | 2 | all zero in the standstill scan |
| 502A | 2 | all zero in the standstill scan |
| 502B | 2 | all zero in the standstill scan |
| 5038 | 1 |  |
| 506F | 1 |  |
| 7028 | 1 |  |
| 7029 | 1 | all zero in the standstill scan |
| A147 | 3 | truncated response, to be read again |
| A148 | 3 | truncated response, to be read again |
| A149 | 3 | truncated response, to be read again |
| A14A | 3 | truncated response, to be read again |
| A152 | 3 | truncated response, to be read again |
| A159 | 3 | truncated response, to be read again |
| A163 | 3 | truncated response, to be read again |
| A165 | 3 | truncated response, to be read again |
| A167 | 3 | truncated response, to be read again |
| A168 | 3 | truncated response, to be read again |
| A16A | 3 | truncated response, to be read again |
| A16B | 3 | truncated response, to be read again |
| E107 | 4 |  |
| E108 | 2 |  |
| E109 | 2 |  |
| E10A | 2 |  |
| E10E | 2 | all zero in the standstill scan |
| E110 | 1 | all zero in the standstill scan |
| E111 | 2 |  |
| E112 | 1 |  |
| E113 | 1 |  |
| E114 | 1 |  |
| E115 | 1 |  |
| E116 | 1 |  |
| E117 | 1 |  |
| E118 | 1 |  |
| E119 | 1 |  |
| E11A | 1 |  |
| E11B | 2 | changes between two reads |
| E11D | 2 | all zero in the standstill scan |
| E11E | 2 |  |
| E11F | 2 |  |
| E125 | 2 |  |
| E126 | 2 |  |
| E127 | 2 |  |
| E12B | 2 |  |
| E12C | 2 |  |
| E12D | 2 |  |
| E131 | 2 |  |
| E132 | 2 |  |
| E133 | 2 |  |
| E137 | 3 | truncated response, to be read again |
| E139 | 2 | all zero in the standstill scan |
| E13A | 1 |  |
| E13B | 4 | changes between two reads |
| E13C | 4 |  |
| E13D | 2 |  |
| E13E | 2 |  |
| E13F | 2 | changes between two reads |
| E140 | 2 | changes between two reads |
| E142 | 2 | changes between two reads |
| E143 | 2 |  |
| E144 | 2 | changes between two reads |
| E145 | 2 | changes between two reads |
| E146 | 2 |  |
| E147 | 2 |  |
| E148 | 2 | all zero in the standstill scan |
| E14A | 1 | all zero in the standstill scan |
| E14B | 2 | all zero in the standstill scan |
| E14C | 2 | all zero in the standstill scan |
| E14D | 1 | 1 at standstill and 0 while driving in one log, but agrees with zero speed only 85 % of the time: 'vehicle stopped' reading rejected |
| E14E | 2 | all zero in the standstill scan |
| E14F | 2 | all zero in the standstill scan |
| E150 | 1 | 1 at standstill and 0 while driving in one log, but agrees with zero speed only 85 % of the time: 'vehicle stopped' reading rejected |
| E151 | 2 | all zero in the standstill scan |
| E152 | 2 | all zero in the standstill scan |
| E153 | 2 | all zero in the standstill scan |
| E154 | 2 | all zero in the standstill scan |
| E155 | 2 | all zero in the standstill scan |
| E156 | 2 | all zero in the standstill scan |
| E158 | 2 | all zero in the standstill scan |
| E159 | 2 | all zero in the standstill scan |
| E15A | 4 | all zero in the standstill scan |
| E15B | 2 | all zero in the standstill scan |
| E15C | 2 | all zero in the standstill scan |
| E15D | 2 | all zero in the standstill scan |
| E15E | 1 |  |
| E15F | 1 |  |
| E160 | 1 |  |
| E161 | 1 |  |
| E162 | 1 | all zero in the standstill scan |
| E163 | 1 | all zero in the standstill scan |
| E164 | 1 | all zero in the standstill scan |
| E166 | 1 | all zero in the standstill scan |
| E168 | 1 | all zero in the standstill scan |
| E169 | 1 | all zero in the standstill scan |
| E16B | 1 |  |
| E16C | 1 | all zero in the standstill scan |
| E16D | 2 | all zero in the standstill scan |
| E16E | 2 |  |
| E16F | 1 | all zero in the standstill scan |
| E170 | 1 | all zero in the standstill scan |
| E171 | 2 | all zero in the standstill scan |
| E172 | 2 | all zero in the standstill scan |
| E173 | 2 | all zero in the standstill scan |
| E174 | 2 | all zero in the standstill scan |
| E176 | 2 |  |
| E178 | 1 | all zero in the standstill scan |
| E179 | 2 | drops during AC charging while the 12 V network voltage rises: not that voltage |
| E17A | 2 | changes between two reads |
| E17B | 2 | changes between two reads |
| E17C | 2 | drops during AC charging while the 12 V network voltage rises: not that voltage |
| E17D | 2 | changes between two reads |
| E17E | 2 | drops during AC charging while the 12 V network voltage rises: not that voltage |
| E180 | 2 | all zero in the standstill scan |
| E181 | 1 |  |
| E182 | 1 | all zero in the standstill scan |
| E183 | 2 | all zero in the standstill scan |
| E184 | 1 | all zero in the standstill scan |
| E185 | 2 | changes between two reads |
| E186 | 2 | all zero in the standstill scan |
| E18C | 36 | all zero in the standstill scan |
| E18D | 3 | truncated response, to be read again |
| E18E | 192 | all zero in the standstill scan |
| E18F | 104 | all zero in the standstill scan |
| E190 | 36 | all zero in the standstill scan |
| E191 | 3 | truncated response, to be read again |
| E192 | 192 | all zero in the standstill scan |
| E193 | 104 | all zero in the standstill scan |
| F054 | 6 | all zero in the standstill scan |
| F062 | 1 | all 0xFF |
| F075 | 20 | ASCII string |
| F080 | 75 | table or structure |
| F0AA | 6 |  |
| F0AB | 6 |  |
| FD00 | 3 | truncated response, to be read again |
| FD01 | 256 | opaque block (signature or certificate?) |
| FD02 | 3 | truncated response, to be read again |
| FD03 | 3 | truncated response, to be read again |
| FD04 | 3 | truncated response, to be read again |
