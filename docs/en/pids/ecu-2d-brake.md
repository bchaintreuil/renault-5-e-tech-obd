# ECU 0x2D: Integrated brake system, ABS/ESC (Continental MK C2)

Request `18DA2DF1`, response `18DAF12D`, UDS service `22`. Network name (`F011`): `RCONTIEBA2`.

204 DIDs answer: 20 identified, 144 probable, 40 unknown. Evidence for the first two: 28 measured, 121 from a source or a standard alone, 15 hypotheses.

Generated from [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) by `tools/build_sheets.py`. Do not edit by hand. No value read on the car is published: the *Example* column holds made-up raw values that only illustrate the formula.

French version: [ecu-2d-brake.md](../../fr/pids/ecu-2d-brake.md)

## Identified (20)

| DID | Bytes | Confidence | Evidence | Meaning | Decoding | Example | Remarks |
|---|---|---|---|---|---|---|---|
| 4B00 | 2 | 5/5 | measured | Speed of the front left wheel (km/h) | raw x 0.01 [km/h] | 0x1388 -> 50 km/h | OBDb Nissan-Ariya, CanZE Zoe Ph2 (ABS-VDC), same length ; same speed as 224B04 ; side confirmed by the direction of the bends on one road log, axle by the gap between axles in bends and by the slip under traction |
| 4B01 | 2 | 5/5 | measured | Speed of the front right wheel (km/h) | raw x 0.01 [km/h] | 0x1388 -> 50 km/h | OBDb Nissan-Ariya, CanZE Zoe Ph2 (ABS-VDC), same length ; same speed as 224B04 ; side confirmed by the direction of the bends on one road log, axle by the gap between axles in bends and by the slip under traction |
| 4B02 | 2 | 5/5 | measured | Speed of the rear left wheel (km/h) | raw x 0.01 [km/h] | 0x1388 -> 50 km/h | OBDb Nissan-Ariya, CanZE Zoe Ph2 (ABS-VDC), same length ; same speed as 224B04 ; side confirmed by the direction of the bends on one road log, axle by the gap between axles in bends and by the slip under traction |
| 4B03 | 2 | 5/5 | measured | Speed of the rear right wheel (km/h) | raw x 0.01 [km/h] | 0x1388 -> 50 km/h | OBDb Nissan-Ariya, CanZE Zoe Ph2 (ABS-VDC), same length ; same speed as 224B04 ; side confirmed by the direction of the bends on one road log, axle by the gap between axles in bends and by the slip under traction |
| 4B04 | 2 | 5/5 | measured | Vehicle speed seen by the brake ECU (km/h) | raw x 0.01 [km/h] | 0x1388 -> 50 km/h | CanZE Zoe Ph2 (ABS-VDC), same length ; the Mode 01 PID $0D and its mirror on the supervisor (DADA 22F40D) are its whole part, in four logs ; equal to the front left wheel at steady speed |
| 4D11 | 1 | 5/5 | measured | Parking brake state, left side according to the source | 2 applied, 3 released |  | CanZE Zoe Ph2 (ABS-VDC), same length, whose list says the same ; agrees with the parking brake of the supervisor (DADA 220296) on two road logs ; the other values of the list were not seen |
| 4D12 | 1 | 5/5 | measured | Parking brake state, right side according to the source | 2 applied, 3 released |  | CanZE Zoe Ph2 (ABS-VDC), same length, whose list says the same ; agrees with the parking brake of the supervisor (DADA 220296) on two road logs ; the other values of the list were not seen |
| 4D1E | 2 | 5/5 | measured | Reference speed of the parking brake (km/h) | raw x 0.01 [km/h] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; same scale as the wheel speed 224B00 on two road logs: the whole km/h of the source are withdrawn ; the role comes from the source |
| 4D1F | 1 | 5/5 | measured | Parking brake lamp | 1 applied, 0 released ; 3 seen in passing ('Re-emission Request' in the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; agrees with the parking brake of the supervisor (DADA 220296) on two road logs |
| F182 | 10 | 5/5 | source | applicationDataIdentification |  |  | ISO 14229 standard DID |
| F186 | 1 | 5/5 | source | activeDiagnosticSession |  |  | ISO 14229 standard DID |
| F187 | 10 | 5/5 | source | vehicleManufacturerSparePartNumber (part number) | 476609701R |  | ISO 14229 standard DID |
| F188 | 10 | 5/5 | source | vehicleManufacturerECUSoftwareNumber | 476609701R |  | ISO 14229 standard DID |
| F18A | 10 | 5/5 | source | systemSupplierIdentifier (supplier) | CAS |  | ISO 14229 standard DID |
| F18C | 20 | 5/5 | source | ECUSerialNumber |  |  | ISO 14229 standard DID ; serial number: do not publish it |
| F190 | 17 | 5/5 | source | VIN |  |  | ISO 14229 standard DID ; identifies the car: never publish its content |
| F191 | 10 | 5/5 | source | vehicleManufacturerECUHardwareNumber | 285J95274R |  | ISO 14229 standard DID |
| F194 | 10 | 5/5 | source | systemSupplierECUSoftwareNumber | MKC2E |  | ISO 14229 standard DID |
| F195 | 32 | 5/5 | source | systemSupplierECUSoftwareVersionNumber | NC2CG002261  -  MLC7015 |  | ISO 14229 standard DID |
| 4C21 | 2 | 4/5 | measured | Distance since the last calibration of the tyre pressure monitoring (km) (CanZE: TPMS KmFromLastCalibration) | raw [km] | 0x3039 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), same length ; plus 224C08, gives the odometer 224B06 within 3 km in two surveys, less than the 5 km step of 224C08 ; restarts from zero when the calibration is reset from the screen of the car: action confirmed, and its distance fits the odometer |

## Probable (144)

| DID | Bytes | Confidence | Evidence | Meaning | Decoding | Example | Remarks |
|---|---|---|---|---|---|---|---|
| 4B06 | 4 | 5/5 | measured | Internal odometer | raw [bits 4-31] x 0.01 [km] |  | CanZE Zoe Ph2 (ABS-VDC) ; same raw value as the odometer copied by the BMS (DADB 22925F) and as bytes 7 to 10 of DA98 22FE09 in the full scan ; still equal to DADB 22925F in a second survey several days and drives later ; two surveys only |
| 0100 | 2 | 4/5 | source | Steering Wheel Angle ; Steering angle | (raw - 32767) x 0.1 [°] |  | OBDb Nissan-Qashqai, CanZE Zoe Ph2 (ABS-VDC), same length ; plausible at standstill in the full scan ; source only, not measured |
| 4B07 | 1 | 4/5 | measured | Longitudinal acceleration (m/s²) | (raw - 127) x 0.1 [m/s²], zero to be checked |  | CanZE Zoe Ph2 (ABS-VDC), same length ; scale checked against the derivative of the speed 224B04 in seven logs ; the zero reads a few units below the 127 of the source, for a reason not established ; an accelerometer: it senses the slope of the ground at standstill |
| 4B0B | 1 | 4/5 | source | Lateral acceleration | (raw - 127) x 0.02 [g] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B0D | 1 | 4/5 | source | Activation switch state | 0 released, 1 pressed (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B0E | 1 | 4/5 | measured | Braking pressure, master cylinder according to the source (bar) | int8, signed ; 1 bar per unit according to the source |  | OBDb Nissan-Qashqai, CanZE Zoe Ph2 (ABS-VDC), same length ; rises with the brake pedal (DADA 2201F3) in nine logs ; reads -1 or 0 with the pedal released, hence a signed byte ; scale not checked against a pressure |
| 4B11 | 1 | 4/5 | measured | Brake pedal pressed | 0 released, 1 pressed |  | CanZE Zoe Ph2 (ABS-VDC), same length ; reads pressed during two slowdowns in one log, the supervisor (DADA 2201F3) confirming only the second ; reads released while the supervisor sleeps, where 2201F3 reads pressed ; few readings |
| 4B12 | 2 | 4/5 | source | Hydraulic valves and pump.outlet EV RR ; Hydraulic valves and pump.inlet EV RR ; Hydraulic valves and pump.outlet EV RL (+10 signals) |  |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B14 | 1 | 4/5 | source | Hazard lights activation state | 0 off, 1 on (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B15 | 1 | 4/5 | source | Brake lights activation state | 0 off, 1 on (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B1A | 1 | 4/5 | source | Vehicle Status | 0 asleep, 2 cut-off pending, 3 AutoACC, 5 ignition on, 6 starting, 7 powertrain running, 8 AutoStart, 9 engine stopped by the system, 1 and 4 not used, 255 unavailable (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; read 5 with the ignition on and 3 with the ignition off and the car awake: agrees with the source, two readings, too few to call it measured |
| 4B20 | 1 | 4/5 | source | AEB Ped function inhibtion state | 0 function active, 170 function deactivated, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B23 | 1 | 4/5 | source | Vehicule_Hybridation_level | 0 ICE, 17 and 34 micro hybrid, 51 full hybrid, 68 EV, 85, 102, 119, 136 and 153 configurations without a name, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B24 | 2 | 4/5 | source | Real Tires Circumference | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length ; the value read looks like the 'not available' code of a field shorter than 16 bits, but would also fit a rolling circumference in millimetres: not settled ; source only, not measured |
| 4B26 | 1 | 4/5 | source | GearBox Type.GearBoxType | 1 manual, 2 automatic, 3 CVT, 4 DCT, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B27 | 1 | 4/5 | source | Parking Brake Type | 1 manual, 2 assisted, 3 electric drum, 4 electric caliper, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B2A | 1 | 4/5 | source | MULTIEXP function inhibition state | 0 mode 1, 85 mode 2, 170 not activated, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B2B | 1 | 4/5 | source | HBA function inhibition state | 0 function active, 170 function deactivated, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B2C | 1 | 4/5 | source | EBP function inhibition state | 0 function active, 170 function deactivated, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B30 | 1 | 4/5 | source | AEBS function inhibition state | 0 function active, 170 function deactivated, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B31 | 1 | 4/5 | source | HSA function inhibition state | 0 function active, 170 function deactivated, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B33 | 1 | 4/5 | source | Calibration variant | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B34 | 1 | 4/5 | source | Filling status | 0 filled, 176 or 192 failure, 255 empty (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B35 | 8 | 4/5 | source | Function status.EBD function.failure status ; Function status.EBD function.activation status ; Function status.ABS function.failure status (+57 signals) |  |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B36 | 1 | 4/5 | source | Steering wheel angle offset | (raw - 127) x 0.2 [°] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B3C | 1 | 4/5 | source | ESC Orientation | 1 left-hand drive, 2 right-hand drive, 3 to 8 configurations without a name, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B3E | 1 | 4/5 | source | ASR function inhibition state | 0 function active, 170 function deactivated, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B3F | 1 | 4/5 | source | AEB Type | 1 ADAS, 2 radar, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B40 | 1 | 4/5 | source | AYC function inhibition state | 0 function active, 170 function deactivated, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B42 | 2 | 4/5 | source | Steering Wheel Speed | (raw - 32767) x 0.1 [°/s] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; changes between two reads ; noise around zero at standstill ; source only, not measured |
| 4B43 | 1 | 4/5 | source | BLA function inhibition state | 0 function active, 170 function deactivated, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B45 | 1 | 4/5 | source | Integrated sensors gateway activation deactivation | 0 off, 170 on, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B49 | 1 | 4/5 | source | HLA function inhibition state | 0 function active, 170 function deactivated, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B52 | 1 | 4/5 | source | GCC function inhibition state | 0 function active, 170 function deactivated, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B54 | 1 | 4/5 | source | SSF function inhibition state | 0 function active, 170 function deactivated, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B57 | 1 | 4/5 | source | Roller Bench Mode function inhibition state | 0 function active, 170 function deactivated, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B5C | 1 | 4/5 | source | OBD function inhibition state | 0 function active, 170 function deactivated, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B5E | 1 | 4/5 | source | BCR function inhibition state | 0 function active, 170 function deactivated, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4B61 | 1 | 4/5 | source | DTV Function | 0 on, 170 off, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4BA0 | 88 | 4/5 | source | ECU Activities.GeneralData.Calibration file reference ; ECU Activities.GeneralData.ECU ON time ; ECU Activities.GeneralData.IgnitionCyclesDuration.C1 (+32 signals) |  |  | CanZE Zoe Ph2 (ABS-VDC), same length ; usage history of the car: do not publish its content ; source only, not measured |
| 4BA1 | 28 | 4/5 | source | ECU Activities.ActivationCounters.EBD Activations ; ECU Activities.ActivationCounters.ABS ActivationsByDeceleration.C1 ; ECU Activities.ActivationCounters.ABS ActivationsByDeceleration.C2 (+11 signals) |  |  | CanZE Zoe Ph2 (ABS-VDC), same length ; usage history of the car: do not publish its content ; source only, not measured |
| 4BA3 | 233 | 4/5 | source | ECU Activities.PhysicalData.AxDurationbyLongitudinalAcceleraion.C1 ; ECU Activities.PhysicalData.AxDurationbyLongitudinalAcceleraion.C2 ; ECU Activities.PhysicalData.AxDurationbyLongitudinalAcceleraion.C3 (+91 signals) |  |  | CanZE Zoe Ph2 (ABS-VDC), same length ; usage history of the car: do not publish its content ; source only, not measured |
| 4BBA | 1 | 4/5 | source | Malfunction flags inhibition in development | 0 inhibited, 170 not inhibited (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4BBB | 1 | 4/5 | source | Signed Wheel Speed Sensors Configuration | 1 none, 2 front, 3 rear, 4 all, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4BBD | 1 | 4/5 | source | Ax monitoring inhibition state | 0 monitored, 170 inhibited (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4BD5 | 1 | 4/5 | source | AEBS evolved diagnostic activation deactivation | 0 on, 170 off, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4BD6 | 8 | 4/5 | source | AEBS Braking Levels: MaxPedThreshold.ADAS ; MaxCityThreshold.ADAS ; MaxStrongThreshold.ADAS ; MaxModerateThreshold.ADAS | 4 x 2 bytes, raw [N·m]: pedestrian, city, strong, moderate |  | CanZE Zoe Ph2 (ABS-VDC), same length ; the city and strong thresholds read a filler value in the full scan ; source only, not measured |
| 4BD9 | 1 | 4/5 | source | SWA parameter configuration | 1 EPS, 2 SWA, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4BDB | 1 | 4/5 | source | ConfigModeSSF2 | 0 Renault, 170 Nissan, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4BF0 | 1 | 4/5 | source | TPMS Indirect function inhibition state | 0 function active, 170 function deactivated, 255 not configured (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4BFE | 1 | 4/5 | source | TPMS KmForAutomaticCalibDemand | raw x 50 [km] | 0xF7 -> 12350 km | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4BFF | 1 | 4/5 | source | TPMS DaysForAutomaticCalibDemand | raw x 2 [d] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4C08 | 2 | 4/5 | measured | TPMS CalibrationKmHistory0 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), same length ; plus 224C21, gives the odometer 224B06 within 3 km in two surveys, less than its own step of 5 km ; after a calibration, takes a new entry, and the former one goes down by one DID ; two surveys only |
| 4C09 | 2 | 4/5 | measured | TPMS CalibrationKmHistory1 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), same length ; after a calibration, takes the former value of the DID before it ; two surveys only |
| 4C0A | 2 | 4/5 | measured | TPMS CalibrationKmHistory2 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), same length ; after a calibration, takes the former value of the DID before it ; two surveys only |
| 4C0B | 2 | 4/5 | measured | TPMS CalibrationKmHistory3 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), same length ; after a calibration, takes the former value of the DID before it ; two surveys only |
| 4C0C | 2 | 4/5 | source | TPMS WarningKmHistory0 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), same length ; reads a filler value in the full scan, not a distance ; source only, not measured |
| 4C0D | 2 | 4/5 | source | TPMS WarningKmHistory1 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), same length ; reads a filler value in the full scan, not a distance ; source only, not measured |
| 4C0E | 2 | 4/5 | source | TPMS WarningKmHistory2 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), same length ; reads a filler value in the full scan, not a distance ; source only, not measured |
| 4C0F | 2 | 4/5 | source | TPMS WarningKmHistory3 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), same length ; reads a filler value in the full scan, not a distance ; source only, not measured |
| 4C10 | 1 | 4/5 | measured | TPMS CalibrationTemperatureHistory0 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; after a calibration, takes a new entry, and the former one goes down by one DID ; two surveys only |
| 4C11 | 1 | 4/5 | measured | TPMS CalibrationTemperatureHistory1 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; after a calibration, takes the former value of the DID before it ; two surveys only |
| 4C12 | 1 | 4/5 | measured | TPMS CalibrationTemperatureHistory2 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; after a calibration, takes the former value of the DID before it ; two surveys only |
| 4C13 | 1 | 4/5 | measured | TPMS CalibrationTemperatureHistory3 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; after a calibration, takes the former value of the DID before it ; two surveys only |
| 4C14 | 1 | 4/5 | source | TPMS WarningTemperatureHistory0 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; the four bits are all ones in the full scan, like 224C0C and 224C1C: a filler value, not a temperature ; source only, not measured |
| 4C15 | 1 | 4/5 | source | TPMS WarningTemperatureHistory1 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; the four bits are all ones in the full scan, like 224C0C and 224C1C: a filler value, not a temperature ; source only, not measured |
| 4C16 | 1 | 4/5 | source | TPMS WarningTemperatureHistory2 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; the four bits are all ones in the full scan, like 224C0C and 224C1C: a filler value, not a temperature ; source only, not measured |
| 4C17 | 1 | 4/5 | source | TPMS WarningTemperatureHistory3 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; the four bits are all ones in the full scan, like 224C0C and 224C1C: a filler value, not a temperature ; source only, not measured |
| 4C18 | 2 | 4/5 | measured | TPMS DaysSince1stIgnitionAtCalibrationHistory0 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; plus 224C20, agrees with the absolute time of the inverter (DADF 22015A) within a few days in two surveys ; after a calibration, takes a new entry, and the former one goes down by one DID ; two surveys only |
| 4C19 | 2 | 4/5 | measured | TPMS DaysSince1stIgnitionAtCalibrationHistory1 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; after a calibration, takes the former value of the DID before it ; two surveys only |
| 4C1A | 2 | 4/5 | measured | TPMS DaysSince1stIgnitionAtCalibrationHistory2 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; after a calibration, takes the former value of the DID before it ; two surveys only |
| 4C1C | 2 | 4/5 | source | TPMS DaysSince1stIgnitionAtWarningHistory0 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; reads a filler value in the full scan, not a duration ; source only, not measured |
| 4C1D | 2 | 4/5 | source | TPMS DaysSince1stIgnitionAtWarningHistory1 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; reads a filler value in the full scan, not a duration ; source only, not measured |
| 4C1E | 2 | 4/5 | source | TPMS DaysSince1stIgnitionAtWarningHistory2 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; reads a filler value in the full scan, not a duration ; source only, not measured |
| 4C1F | 2 | 4/5 | source | TPMS DaysSince1stIgnitionAtWarningHistory3 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; reads a filler value in the full scan, not a duration ; source only, not measured |
| 4C20 | 1 | 4/5 | measured | TPMS TimeFromLastCalibration | raw x 2 [d] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; plus 224C18, agrees with the absolute time of the inverter (DADF 22015A) within a few days in two surveys ; restarts from zero after a calibration, as 224C21 does ; two surveys only |
| 4C22 | 2 | 4/5 | source | TPMS CalibStatusRollRadius.7 ; TPMS CalibStatusRollRadius.6 ; TPMS CalibStatusRollRadius.5 (+4 signals) | 7 fields of 2 bits, raw: .7 [bits 2-3], .6 [bits 4-5], and so on to .1 [bits 14-15] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4C23 | 2 | 4/5 | source | TPMS CalibStatusRollSpectrum_FL.8 ; TPMS CalibStatusRollSpectrum_FL.7 ; TPMS CalibStatusRollSpectrum_FL.6 (+5 signals) | 8 fields of 2 bits, raw: .8 [bits 0-1], .7 [bits 2-3], and so on to .1 [bits 14-15] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4C24 | 2 | 4/5 | source | TPMS CalibStatusRollSpectrum_FR.8 ; TPMS CalibStatusRollSpectrum_FR.7 ; TPMS CalibStatusRollSpectrum_FR.6 (+5 signals) | 8 fields of 2 bits, raw: .8 [bits 0-1], .7 [bits 2-3], and so on to .1 [bits 14-15] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4C25 | 2 | 4/5 | source | TPMS CalibStatusRollSpectrum_RL.8 ; TPMS CalibStatusRollSpectrum_RL.7 ; TPMS CalibStatusRollSpectrum_RL.6 (+5 signals) | 8 fields of 2 bits, raw: .8 [bits 0-1], .7 [bits 2-3], and so on to .1 [bits 14-15] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4C26 | 2 | 4/5 | source | TPMS CalibStatusRollSpectrum_RR.8 ; TPMS CalibStatusRollSpectrum_RR.7 ; TPMS CalibStatusRollSpectrum_RR.6 (+5 signals) | 8 fields of 2 bits, raw: .8 [bits 0-1], .7 [bits 2-3], and so on to .1 [bits 14-15] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4C2D | 1 | 4/5 | source | TPMS WRAModuleOntime | raw [%] | 0x32 -> 50 % | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4C2E | 1 | 4/5 | source | TPMS AutomaticAlertByKm | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4C2F | 1 | 4/5 | source | TPMS AutomaticAlertByDays | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D01 | 2 | 4/5 | source | EPB.VehicleConfiguration ; EPB.VehicleConfiguration.AutoApplyInhibitionMode ; EPB.VehicleConfiguration.StopAndStartMode (+4 signals) | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D02 | 1 | 4/5 | source | EPB.Studies_CAN_Frames | 0 to 3 logger on, 255 off (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D03 | 1 | 4/5 | source | EPB.FactoryMode | 0 customer, 255 factory (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D05 | 27 | 4/5 | source | EPB.Software_Name |  |  | CanZE Zoe Ph2 (ABS-VDC), same length ; the text is the part number of 22F187 ; source only, not measured |
| 4D06 | 1 | 4/5 | source | EPB.ActuatorBatteryVoltageRR | raw x 0.1 [V] | 0x78 -> 12 V | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D07 | 1 | 4/5 | source | EPB.ActuatorBatteryVoltageRL | raw x 0.1 [V] | 0x78 -> 12 V | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D08 | 1 | 4/5 | source | EPB.ActuatorCurrentnominalValueRR | raw x 0.2 [A] | 0x32 -> 10 A | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D09 | 1 | 4/5 | source | EPB.ActuatorCurrentnominalValueRL | raw x 0.2 [A] | 0x32 -> 10 A | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D0A | 1 | 4/5 | source | EPB.VehicleForwardSlope | int8, signed [%g] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D0E | 1 | 4/5 | source | EPB.SwitchState | 0 neutral, 1 apply, 2 release, 3 unavailable (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D0F | 1 | 4/5 | source | EPB.FailureLevel | 0 none, 1 orange lamp, 2 red STOP lamp (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D10 | 1 | 4/5 | source | EPB.DynamicBrakingCounter | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D14 | 2 | 4/5 | source | EPB.Highest BrakeDiscTemperature | raw [°C] | 0x0014 -> 20 °C | CanZE Zoe Ph2 (ABS-VDC), same length ; unchanged between two distant surveys: a stored maximum or a constant ; source only, not measured |
| 4D15 | 3 | 4/5 | source | EPB.MileageAtHighestBrakeDiscTemperature | raw [km] | 0x003039 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D16 | 3 | 4/5 | source | EPB.ManualApplyCounter | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D17 | 3 | 4/5 | source | EPB.ApplyCounterLess5 | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D18 | 3 | 4/5 | source | EPB.ApplyCounterLess10 | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D19 | 3 | 4/5 | source | EPB.ApplyCounterLess20 | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D1A | 3 | 4/5 | source | EPB.ApplyCounterLess25 | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D1B | 3 | 4/5 | source | EPB.ApplyCounterMore25 | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D1C | 3 | 4/5 | source | EPB.ReclampCounterOnWheelTop | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length ; reads the largest value of a 16-bit count in the full scan: a filler value, or a saturated count? ; source only, not measured |
| 4D1D | 3 | 4/5 | source | EPB.ReclampCounterHTR | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length ; reads the largest value of a 16-bit count in the full scan: a filler value, or a saturated count? ; source only, not measured |
| 4D20 | 1 | 4/5 | source | EPB.ParkingBrakeMalfunctionDisplay | 0 none, 1 minor, 2 major (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D21 | 1 | 4/5 | source | EPB.NotImmobilizedVehicleWarning | 0 no, 1 yes (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D22 | 1 | 4/5 | source | EPB.NotTightenedWarning | 0 no, 1 yes (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D23 | 1 | 4/5 | source | EPBTightenRequestUnavailable | 0 no, 1 yes, 3 re-emission (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D24 | 1 | 4/5 | source | EPB.BrakePedalRequestDisplay | 0 no, 1 yes, 3 re-emission (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D25 | 1 | 4/5 | source | EPB.DynamicBrakingDisplay | 0 no, 1 yes (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D26 | 1 | 4/5 | source | EPB.TakeOffInhibitionWarning | 0 no, 1 yes, 2 unavailable, 3 re-emission (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D27 | 1 | 4/5 | source | EPB.LED_State | 0 off, 1 on, 3 flashing (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| 4D28 | 1 | 4/5 | source | EPB.MalfunctionDisplay | 0 none, 1 minor, 2 major, 3 unavailable (states of the source) |  | CanZE Zoe Ph2 (ABS-VDC), same length ; source only, not measured |
| F011 | 10 | 4/5 | source | IndexSrvData (name of the ECU diagnostic database) | RCONTIEBA2 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F012 | 10 | 4/5 | source | Manufacturer software number (Ref C) | 478551391V |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A0 | 1 | 4/5 | source | diagnosticVersion | 07 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A1 | 10 | 4/5 | source | Part number (Nissan variant) | 476609701R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A2 | 10 | 4/5 | source | Configuration file reference | 478578180R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| 4D0B | 2 | 3/5 | measured | Clamping force of the parking brake, right side according to the source (N?) | raw [N]? |  | CanZE Zoe Ph2 ; different length (2 bytes instead of 1): the source formula, one byte x 0.1 kN, does not apply ; zero when released, a high value when applied, the same on both sides, in agreement with 224D11 ; the same value at each reading with the brake applied: perhaps a target rather than a measurement ; unit assumed |
| 4D0C | 2 | 3/5 | measured | Clamping force of the parking brake, left side according to the source (N?) | raw [N]? |  | CanZE Zoe Ph2 ; different length (2 bytes instead of 1): the source formula, one byte x 0.1 kN, does not apply ; zero when released, a high value when applied, the same on both sides, in agreement with 224D11 ; the same value at each reading with the brake applied: perhaps a target rather than a measurement ; unit assumed |
| 012F | 1 | 2/5 | source | Supply voltage | Zoe formula raw x 0.1 [V] |  | CanZE Zoe Ph2 (ABS-VDC), same length, but the Zoe scale gives more than the 12 V read elsewhere: scale doubtful ; source only, not measured |
| 4B0C | 2 | 2/5 | hypothesis | Yaw speed | raw, scale unknown |  | CanZE Zoe Ph2 (ABS-VDC), same length ; the Zoe formula, (raw - 32767) x 0.2 °/s, gives an impossible value at standstill: withdrawn ; name not checked |
| 4B37 | 1 | 2/5 | source | Lateral acceleration offset | (raw - 127) x 0.01 [g] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; the source formula gives an implausible offset: value not learned, or another formula ; source only, not measured |
| 4B38 | 1 | 2/5 | source | Longitudinal acceleration offset | (raw - 127) x 0.0981 [m/s²] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; the source formula gives an implausible offset: another formula? ; source only, not measured |
| 4B3A | 20 | 2/5 | hypothesis | Steering Wheel Angle Traceability.Serial Number ; Steering Wheel Angle Traceability.Year ; Steering Wheel Angle Traceability.Month (+3 signals) |  |  | CanZE Zoe Ph2 ; different length (20 bytes instead of 16): only the name carries over ; traceability of a sensor: never publish its content |
| 4BA2 | 78 | 2/5 | hypothesis | ECU Activities.ActivationTimers.EBD duration ; ECU Activities.ActivationTimers.ABSdurationbypressure level.C1.K1 ; ECU Activities.ActivationTimers.ABSdurationbypressure level.C1.K2 (+38 signals) |  |  | CanZE Zoe Ph2 ; different length (78 bytes instead of 77): only the name carries over ; usage history of the car: do not publish its content |
| 4C00 | 1 | 2/5 | source | Puncture warning, front left, according to the source, not decoded (CanZE: TPMS WarningIndicatorPunctureFrontLeft) | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length ; reads neither 0 nor 1 in two surveys: value not decoded ('not available'?), not to be taken for a warning ; source only, not measured |
| 4C01 | 1 | 2/5 | source | Puncture warning, front right, according to the source, not decoded (CanZE: TPMS WarningIndicatorPunctureFrontRight) | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length ; reads neither 0 nor 1 in two surveys: value not decoded ('not available'?), not to be taken for a warning ; source only, not measured |
| 4C02 | 1 | 2/5 | source | Puncture warning, rear left, according to the source, not decoded (CanZE: TPMS WarningIndicatorPunctureRearLeft) | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length ; reads neither 0 nor 1 in two surveys: value not decoded ('not available'?), not to be taken for a warning ; source only, not measured |
| 4C03 | 1 | 2/5 | source | Puncture warning, rear right, according to the source, not decoded (CanZE: TPMS WarningIndicatorPunctureRearRight) | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length ; reads neither 0 nor 1 in two surveys: value not decoded ('not available'?), not to be taken for a warning ; source only, not measured |
| 4C04 | 1 | 2/5 | hypothesis | Tyre monitoring value, front left according to the source, meaning not established (CanZE: TPMS WarningIndicatorDiffusionFrontLeft) | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length, names it a slow leak warning ; reads neither 0 nor 1 and changes between two surveys: not a warning flag |
| 4C05 | 1 | 2/5 | hypothesis | Tyre monitoring value, front right according to the source, meaning not established (CanZE: TPMS WarningIndicatorDiffusionFrontRight) | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length, names it a slow leak warning ; reads neither 0 nor 1 and changes between two surveys: not a warning flag |
| 4C06 | 1 | 2/5 | hypothesis | Tyre monitoring value, rear left according to the source, meaning not established (CanZE: TPMS WarningIndicatorDiffusionRearLeft) | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length, names it a slow leak warning ; reads neither 0 nor 1 and changes between two surveys: not a warning flag |
| 4C07 | 1 | 2/5 | hypothesis | Tyre monitoring value, rear right according to the source, meaning not established (CanZE: TPMS WarningIndicatorDiffusionRearRight) | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length, names it a slow leak warning ; reads neither 0 nor 1 and changes between two surveys: not a warning flag |
| 4C1B | 2 | 2/5 | hypothesis | TPMS-DaysSince1stIgn.AtCalib.History3 |  |  | CanZE Zoe Ph2, which gives it 1 byte ; 2 bytes here, like its neighbours 224C18 to 224C1A, so probably the same format (hypothesis) |
| 4C2C | 1 | 2/5 | hypothesis | TPMS WSAModuleOntime | raw, scale not established |  | CanZE Zoe Ph2 (ABS-VDC), same length ; the Zoe scale, raw x 2.55 %, gives more than 100 %: withdrawn ; whole percent, like 224C2D? ; name not checked |
| 4D04 | 6 | 2/5 | hypothesis | EPB.PBC_version |  |  | CanZE Zoe Ph2 ; different length (6 bytes instead of 27): only the name carries over |
| 4D13 | 4 | 2/5 | hypothesis | EPB_BrakeDiscTemperature | two 16-bit words, raw [°C]? |  | CanZE Zoe Ph2 ; different length (4 bytes instead of 2) ; perhaps one temperature per disc (hypothesis) ; the two words rise by a few units, not by the same amount, between a reading while driving and one once parked ; two readings only |
| 4D29 | 3 | 2/5 | hypothesis | EPB.RequestBrakeControl |  |  | CanZE Zoe Ph2 ; different length (3 bytes instead of 1): only the name carries over |
| F0A0 | 1 | 2/5 | hypothesis | FOTA Status |  |  | same DID named in CanZE (LBC2), with another length ; not testable |
| F0A1 | 10 | 2/5 | hypothesis | FOTA_Resume flag and Address |  |  | same DID named in CanZE (S-GW3), with another length ; not testable |
| F0A5 | 1 | 2/5 | hypothesis | FOTA cancel counter |  |  | same DID named in CanZE (LBC2) ; not testable |

## Unknown (40)

| DID | Bytes | Remarks |
|---|---|---|
| 4A05 | 1 | all zero in the standstill scan ; never followed live |
| 4A06 | 1 | never followed live |
| 4A07 | 1 | all zero in the standstill scan ; never followed live |
| 4A08 | 1 | never followed live |
| 4A09 | 2 | never followed live |
| 4A0A | 3 | all zero in the standstill scan ; never followed live |
| 4B1F | 1 | never followed live |
| 4B22 | 1 | all zero in the standstill scan ; never followed live |
| 4B44 | 1 | all zero in the standstill scan ; never followed live |
| 4B56 | 1 | all zero in the standstill scan ; never followed live |
| 4B58 | 1 | all zero in the standstill scan ; never followed live |
| 4B59 | 1 | all zero in the standstill scan ; never followed live |
| 4B62 | 1 | all zero in the standstill scan ; never followed live |
| 4B63 | 1 | never followed live |
| 4B66 | 1 | never followed live |
| 4B6B | 1 | all zero in the standstill scan ; never followed live |
| 4B6C | 1 | never followed live |
| 4B6E | 1 | all zero in the standstill scan ; never followed live |
| 4BA4 | 37 | table or structure ; never followed live |
| 4BA5 | 34 | all zero in the standstill scan ; never followed live |
| 4BA6 | 24 | table or structure ; never followed live |
| 4BA7 | 40 | table or structure ; never followed live |
| 4BAA | 18 | table or structure ; never followed live |
| 4BAC | 12 | all zero in the standstill scan ; never followed live |
| 4BB1 | 1 | never followed live |
| 4BB2 | 1 | never followed live |
| 4D36 | 1 | never followed live |
| 4D37 | 1 | never followed live |
| 4D38 | 1 | never followed live |
| 4D3F | 1 | all zero in the standstill scan ; never followed live |
| F062 | 1 | all 0xFF ; never followed live |
| F080 | 40 | table or structure ; never followed live |
| F0A8 | 28 | table or structure ; never followed live |
| F0A9 | 1 | never followed live |
| F0AA | 6 | never followed live |
| F0AB | 6 | never followed live |
| F0B0 | 40 | table or structure ; never followed live |
| FD01 | 256 | opaque block (key, signature or certificate?): do not publish its content ; never followed live |
| FD02 | 256 | opaque block (key, signature or certificate?): do not publish its content ; never followed live |
| FD04 | 256 | opaque block (key, signature or certificate?): do not publish its content ; never followed live |
