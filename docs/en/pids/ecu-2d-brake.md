# ECU 0x2D: Integrated brake system, ABS/ESC (Continental MK C2)

Request `18DA2DF1`, response `18DAF12D`, UDS service `22`. Network name (`F011`): `RCONTIEBA2`.

204 DIDs answer: 10 identified, 154 probable, 40 unknown.

Generated from [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) by `tools/build_sheets.py`. Do not edit by hand. No value read on the car is published: the *Example* column holds made-up raw values that only illustrate the formula.

French version: [ecu-2d-brake.md](../../fr/pids/ecu-2d-brake.md)

## Identified (10)

| DID | Bytes | Confidence | Meaning | Decoding | Example | Evidence and remarks |
|---|---|---|---|---|---|---|
| F182 | 10 | 5/5 | applicationDataIdentification |  |  | ISO 14229 standard DID |
| F186 | 1 | 5/5 | activeDiagnosticSession |  |  | ISO 14229 standard DID |
| F187 | 10 | 5/5 | vehicleManufacturerSparePartNumber (part number) | 476609701R |  | ISO 14229 standard DID |
| F188 | 10 | 5/5 | vehicleManufacturerECUSoftwareNumber | 476609701R |  | ISO 14229 standard DID |
| F18A | 10 | 5/5 | systemSupplierIdentifier (supplier) | CAS |  | ISO 14229 standard DID |
| F18C | 20 | 5/5 | ECUSerialNumber |  |  | ISO 14229 standard DID |
| F190 | 17 | 5/5 | VIN |  |  | ISO 14229 standard DID |
| F191 | 10 | 5/5 | vehicleManufacturerECUHardwareNumber | 285J95274R |  | ISO 14229 standard DID |
| F194 | 10 | 5/5 | systemSupplierECUSoftwareNumber | MKC2E |  | ISO 14229 standard DID |
| F195 | 32 | 5/5 | systemSupplierECUSoftwareVersionNumber | NC2CG002261  -  MLC7015 |  | ISO 14229 standard DID |

## Probable (154)

| DID | Bytes | Confidence | Meaning | Decoding | Example | Evidence and remarks |
|---|---|---|---|---|---|---|
| 4B06 | 4 | 5/5 | Internal odometer | raw [bits 4-31] x 10 m [km] |  | CanZE Zoe Ph2 (ABS-VDC) ; identical to the BMS odometer (DADB 22925F) |
| 0100 | 2 | 4/5 | Steering Wheel Angle ; Steering angle | (raw - 32767) x 0.1 [°] |  | OBDb Nissan-Qashqai, CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B00 | 2 | 4/5 | WheelSpeed FL ; Front left wheel speed | raw x 0.01 [km/h] | 0x1388 -> 50 km/h | OBDb Nissan-Ariya, CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B01 | 2 | 4/5 | WheelSpeed FR ; Front right wheel speed | raw x 0.01 [km/h] | 0x1388 -> 50 km/h | OBDb Nissan-Ariya, CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B02 | 2 | 4/5 | WheelSpeed RL ; Rear left wheel speed | raw x 0.01 [km/h] | 0x1388 -> 50 km/h | OBDb Nissan-Ariya, CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B03 | 2 | 4/5 | WheelSpeed RR ; Rear right wheel speed | raw x 0.01 [km/h] | 0x1388 -> 50 km/h | OBDb Nissan-Ariya, CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B04 | 2 | 4/5 | Vehicle speed | raw x 0.01 [km/h] | 0x1388 -> 50 km/h | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B07 | 1 | 4/5 | Longitudinal acceleration | (raw - 127) x 0.1 [m/s²] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B0B | 1 | 4/5 | Lateral acceleration | (raw - 127) x 0.02 [g] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B0D | 1 | 4/5 | Activation switch state | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B0E | 1 | 4/5 | Braking pressure ; Main brake cylinder pressure | raw [Bar] |  | OBDb Nissan-Qashqai, CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B11 | 1 | 4/5 | Brake Pedal Position | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B12 | 2 | 4/5 | Hydraulic valves and pump.outlet EV RR ; Hydraulic valves and pump.inlet EV RR ; Hydraulic valves and pump.outlet EV RL (+10 signals) |  |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B14 | 1 | 4/5 | Hazard lights activation state | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B15 | 1 | 4/5 | Brake lights activation state | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B1A | 1 | 4/5 | Vehicle Status | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B20 | 1 | 4/5 | AEB Ped function inhibtion state | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B23 | 1 | 4/5 | Vehicule_Hybridation_level | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B24 | 2 | 4/5 | Real Tires Circumference | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B26 | 1 | 4/5 | GearBox Type.GearBoxType | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B27 | 1 | 4/5 | Parking Brake Type | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B2A | 1 | 4/5 | MULTIEXP function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B2B | 1 | 4/5 | HBA function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B2C | 1 | 4/5 | EBP function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B30 | 1 | 4/5 | AEBS function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B31 | 1 | 4/5 | HSA function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B33 | 1 | 4/5 | Calibration variant | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B34 | 1 | 4/5 | Filling status | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B35 | 8 | 4/5 | Function status.EBD function.failure status ; Function status.EBD function.activation status ; Function status.ABS function.failure status (+57 signals) |  |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B36 | 1 | 4/5 | Steering wheel angle offset | (raw - 127) x 0.2 [°] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B37 | 1 | 4/5 | Lateral acceleration offset | (raw - 127) x 0.01 [g] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B38 | 1 | 4/5 | Longitudinal acceleration offset | (raw - 127) x 0.0981 [m/s²] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B3C | 1 | 4/5 | ESC Orientation | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B3E | 1 | 4/5 | ASR function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B3F | 1 | 4/5 | AEB Type | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B40 | 1 | 4/5 | AYC function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B42 | 2 | 4/5 | Steering Wheel Speed | (raw - 32767) x 0.1 [°/s] |  | CanZE Zoe Ph2 (ABS-VDC), same length ; changes between two reads |
| 4B43 | 1 | 4/5 | BLA function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B45 | 1 | 4/5 | Integrated sensors gateway activation deactivation | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B49 | 1 | 4/5 | HLA function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B52 | 1 | 4/5 | GCC function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B54 | 1 | 4/5 | SSF function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B57 | 1 | 4/5 | Roller Bench Mode function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B5C | 1 | 4/5 | OBD function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B5E | 1 | 4/5 | BCR function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4B61 | 1 | 4/5 | DTV Function | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4BA0 | 88 | 4/5 | ECU Activities.GeneralData.Calibration file reference ; ECU Activities.GeneralData.ECU ON time ; ECU Activities.GeneralData.IgnitionCyclesDuration.C1 (+32 signals) |  |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4BA1 | 28 | 4/5 | ECU Activities.ActivationCounters.EBD Activations ; ECU Activities.ActivationCounters.ABS ActivationsByDeceleration.C1 ; ECU Activities.ActivationCounters.ABS ActivationsByDeceleration.C2 (+11 signals) |  |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4BA3 | 233 | 4/5 | ECU Activities.PhysicalData.AxDurationbyLongitudinalAcceleraion.C1 ; ECU Activities.PhysicalData.AxDurationbyLongitudinalAcceleraion.C2 ; ECU Activities.PhysicalData.AxDurationbyLongitudinalAcceleraion.C3 (+91 signals) |  |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4BBA | 1 | 4/5 | Malfunction flags inhibition in development | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4BBB | 1 | 4/5 | Signed Wheel Speed Sensors Configuration | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4BBD | 1 | 4/5 | Ax monitoring inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4BD5 | 1 | 4/5 | AEBS evolved diagnostic activation deactivation | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4BD6 | 8 | 4/5 | AEBS Braking Levels.MaxPedThreshold.ADAS ; AEBS Braking Levels.MaxCityThreshold.ADAS ; AEBS Braking Levels.MaxStrongThreshold.ADAS (+1 signals) | raw [bits 0-15] [N·m] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4BD9 | 1 | 4/5 | SWA parameter configuration | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4BDB | 1 | 4/5 | ConfigModeSSF2 | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4BF0 | 1 | 4/5 | TPMS Indirect function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4BFE | 1 | 4/5 | TPMS KmForAutomaticCalibDemand | raw x 50 [km] | 0xF7 -> 12350 km | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4BFF | 1 | 4/5 | TPMS DaysForAutomaticCalibDemand | raw x 2 [d] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C00 | 1 | 4/5 | TPMS WarningIndicatorPunctureFrontLeft | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C01 | 1 | 4/5 | TPMS WarningIndicatorPunctureFrontRight | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C02 | 1 | 4/5 | TPMS WarningIndicatorPunctureRearLeft | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C03 | 1 | 4/5 | TPMS WarningIndicatorPunctureRearRight | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C04 | 1 | 4/5 | TPMS WarningIndicatorDiffusionFrontLeft | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C05 | 1 | 4/5 | TPMS WarningIndicatorDiffusionFrontRight | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C06 | 1 | 4/5 | TPMS WarningIndicatorDiffusionRearLeft | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C07 | 1 | 4/5 | TPMS WarningIndicatorDiffusionRearRight | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C08 | 2 | 4/5 | TPMS CalibrationKmHistory0 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C09 | 2 | 4/5 | TPMS CalibrationKmHistory1 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C0A | 2 | 4/5 | TPMS CalibrationKmHistory2 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C0B | 2 | 4/5 | TPMS CalibrationKmHistory3 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C0C | 2 | 4/5 | TPMS WarningKmHistory0 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C0D | 2 | 4/5 | TPMS WarningKmHistory1 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C0E | 2 | 4/5 | TPMS WarningKmHistory2 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C0F | 2 | 4/5 | TPMS WarningKmHistory3 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C10 | 1 | 4/5 | TPMS CalibrationTemperatureHistory0 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C11 | 1 | 4/5 | TPMS CalibrationTemperatureHistory1 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C12 | 1 | 4/5 | TPMS CalibrationTemperatureHistory2 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C13 | 1 | 4/5 | TPMS CalibrationTemperatureHistory3 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C14 | 1 | 4/5 | TPMS WarningTemperatureHistory0 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C15 | 1 | 4/5 | TPMS WarningTemperatureHistory1 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C16 | 1 | 4/5 | TPMS WarningTemperatureHistory2 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C17 | 1 | 4/5 | TPMS WarningTemperatureHistory3 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C18 | 2 | 4/5 | TPMS DaysSince1stIgnitionAtCalibrationHistory0 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C19 | 2 | 4/5 | TPMS DaysSince1stIgnitionAtCalibrationHistory1 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C1A | 2 | 4/5 | TPMS DaysSince1stIgnitionAtCalibrationHistory2 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C1C | 2 | 4/5 | TPMS DaysSince1stIgnitionAtWarningHistory0 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C1D | 2 | 4/5 | TPMS DaysSince1stIgnitionAtWarningHistory1 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C1E | 2 | 4/5 | TPMS DaysSince1stIgnitionAtWarningHistory2 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C1F | 2 | 4/5 | TPMS DaysSince1stIgnitionAtWarningHistory3 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C20 | 1 | 4/5 | TPMS TimeFromLastCalibration | raw x 2 [d] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C21 | 2 | 4/5 | TPMS KmFromLastCalibration | raw [km] | 0x3039 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C22 | 2 | 4/5 | TPMS CalibStatusRollRadius.7 ; TPMS CalibStatusRollRadius.6 ; TPMS CalibStatusRollRadius.5 (+4 signals) | raw [bits 2-3] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C23 | 2 | 4/5 | TPMS CalibStatusRollSpectrum_FL.8 ; TPMS CalibStatusRollSpectrum_FL.7 ; TPMS CalibStatusRollSpectrum_FL.6 (+5 signals) | raw [bits 0-1] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C24 | 2 | 4/5 | TPMS CalibStatusRollSpectrum_FR.8 ; TPMS CalibStatusRollSpectrum_FR.7 ; TPMS CalibStatusRollSpectrum_FR.6 (+5 signals) | raw [bits 0-1] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C25 | 2 | 4/5 | TPMS CalibStatusRollSpectrum_RL.8 ; TPMS CalibStatusRollSpectrum_RL.7 ; TPMS CalibStatusRollSpectrum_RL.6 (+5 signals) | raw [bits 0-1] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C26 | 2 | 4/5 | TPMS CalibStatusRollSpectrum_RR.8 ; TPMS CalibStatusRollSpectrum_RR.7 ; TPMS CalibStatusRollSpectrum_RR.6 (+5 signals) | raw [bits 0-1] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C2C | 1 | 4/5 | TPMS WSAModuleOntime | raw x 2.55 [%] | 0x14 -> 51 % | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C2D | 1 | 4/5 | TPMS WRAModuleOntime | raw [%] | 0x32 -> 50 % | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C2E | 1 | 4/5 | TPMS AutomaticAlertByKm | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4C2F | 1 | 4/5 | TPMS AutomaticAlertByDays | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D01 | 2 | 4/5 | EPB.VehicleConfiguration ; EPB.VehicleConfiguration.AutoApplyInhibitionMode ; EPB.VehicleConfiguration.StopAndStartMode (+4 signals) | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D02 | 1 | 4/5 | EPB.Studies_CAN_Frames | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D03 | 1 | 4/5 | EPB.FactoryMode | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D05 | 27 | 4/5 | EPB.Software_Name |  |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D06 | 1 | 4/5 | EPB.ActuatorBatteryVoltageRR | raw x 0.1 [V] | 0x27 -> 3.9 V | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D07 | 1 | 4/5 | EPB.ActuatorBatteryVoltageRL | raw x 0.1 [V] | 0x27 -> 3.9 V | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D08 | 1 | 4/5 | EPB.ActuatorCurrentnominalValueRR | raw x 0.2 [A] | 0x32 -> 10 A | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D09 | 1 | 4/5 | EPB.ActuatorCurrentnominalValueRL | raw x 0.2 [A] | 0x32 -> 10 A | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D0A | 1 | 4/5 | EPB.VehicleForwardSlope | raw [%g] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D0E | 1 | 4/5 | EPB.SwitchState | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D0F | 1 | 4/5 | EPB.FailureLevel | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D10 | 1 | 4/5 | EPB.DynamicBrakingCounter | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D11 | 1 | 4/5 | EPB_BrakeStatusLeft | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D12 | 1 | 4/5 | EPB_BrakeStatusRight | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D14 | 2 | 4/5 | EPB.Highest BrakeDiscTemperature | raw [°C] | 0x0014 -> 20 °C | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D15 | 3 | 4/5 | EPB.MileageAtHighestBrakeDiscTemperature | raw [km] | 0x003039 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D16 | 3 | 4/5 | EPB.ManualApplyCounter | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D17 | 3 | 4/5 | EPB.ApplyCounterLess5 | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D18 | 3 | 4/5 | EPB.ApplyCounterLess10 | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D19 | 3 | 4/5 | EPB.ApplyCounterLess20 | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D1A | 3 | 4/5 | EPB.ApplyCounterLess25 | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D1B | 3 | 4/5 | EPB.ApplyCounterMore25 | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D1C | 3 | 4/5 | EPB.ReclampCounterOnWheelTop | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D1D | 3 | 4/5 | EPB.ReclampCounterHTR | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D1E | 2 | 4/5 | EPB.VehicleSpeedRef | raw [kph] |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D1F | 1 | 4/5 | EPB.ParkingBrakeBindingStatusDisplay | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D20 | 1 | 4/5 | EPB.ParkingBrakeMalfunctionDisplay | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D21 | 1 | 4/5 | EPB.NotImmobilizedVehicleWarning | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D22 | 1 | 4/5 | EPB.NotTightenedWarning | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D23 | 1 | 4/5 | EPBTightenRequestUnavailable | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D24 | 1 | 4/5 | EPB.BrakePedalRequestDisplay | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D25 | 1 | 4/5 | EPB.DynamicBrakingDisplay | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D26 | 1 | 4/5 | EPB.TakeOffInhibitionWarning | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D27 | 1 | 4/5 | EPB.LED_State | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| 4D28 | 1 | 4/5 | EPB.MalfunctionDisplay | raw |  | CanZE Zoe Ph2 (ABS-VDC), same length |
| F011 | 10 | 4/5 | IndexSrvData (name of the ECU diagnostic database) | RCONTIEBA2 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F012 | 10 | 4/5 | Manufacturer software number (Ref C) | 478551391V |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A0 | 1 | 4/5 | diagnosticVersion | 07 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A1 | 10 | 4/5 | Part number (Nissan variant) | 476609701R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A2 | 10 | 4/5 | Configuration file reference | 478578180R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| 4B3A | 20 | 3/5 | Steering Wheel Angle Traceability.Serial Number ; Steering Wheel Angle Traceability.Year ; Steering Wheel Angle Traceability.Month (+3 signals) | raw [bits 0-31] [e+08] |  | CanZE Zoe Ph2 ; different length (20 bytes instead of 16) |
| 4BA2 | 78 | 3/5 | ECU Activities.ActivationTimers.EBD duration ; ECU Activities.ActivationTimers.ABSdurationbypressure level.C1.K1 ; ECU Activities.ActivationTimers.ABSdurationbypressure level.C1.K2 (+38 signals) |  |  | CanZE Zoe Ph2 ; different length (78 bytes instead of 77) |
| 4C1B | 2 | 3/5 | TPMS-DaysSince1stIgn.AtCalib.History3 | raw [bits 0-7] |  | CanZE Zoe Ph2 ; different length (2 bytes instead of 1) |
| 4D0B | 2 | 3/5 | EPB.BrakeForceEstimated ValueRight | raw x 0.1 [bits 0-7] [kN] |  | CanZE Zoe Ph2 ; different length (2 bytes instead of 1) |
| 4D0C | 2 | 3/5 | EPB.BrakeForceEstimated ValueLeft | raw x 0.1 [bits 0-7] [kN] |  | CanZE Zoe Ph2 ; different length (2 bytes instead of 1) |
| 4D13 | 4 | 3/5 | EPB_BrakeDiscTemperature | raw [bits 0-15] [°C] |  | CanZE Zoe Ph2 ; different length (4 bytes instead of 2) |
| 4D29 | 3 | 3/5 | EPB.RequestBrakeControl | raw [bits 0-7] |  | CanZE Zoe Ph2 ; different length (3 bytes instead of 1) |
| F0A0 | 1 | 3/5 | FOTA Status |  |  | same DID named in CanZE (LBC2) |
| F0A1 | 10 | 3/5 | FOTA_Resume flag and Address |  |  | same DID named in CanZE (S-GW3) |
| F0A5 | 1 | 3/5 | FOTA cancel counter |  |  | same DID named in CanZE (LBC2) |
| 012F | 1 | 2/5 | Supply voltage | Zoe formula raw x 0.1 [V] |  | CanZE Zoe Ph2 (ABS-VDC), same length, but the Zoe scale gives more than the 12 V read elsewhere: scale doubtful |
| 4B0C | 2 | 2/5 | Yaw speed | Zoe formula (raw - 32767) x 0.2 [°/s] |  | CanZE Zoe Ph2 (ABS-VDC), same length, but the Zoe formula gives an impossible value at standstill: different scale or offset on the R5 |
| 4D04 | 6 | 2/5 | EPB.PBC_version |  |  | CanZE Zoe Ph2 ; different length (6 bytes instead of 27) |

## Unknown (40)

| DID | Bytes | Remarks |
|---|---|---|
| 4A05 | 1 | all zero in the standstill scan |
| 4A06 | 1 |  |
| 4A07 | 1 | all zero in the standstill scan |
| 4A08 | 1 |  |
| 4A09 | 2 |  |
| 4A0A | 3 | all zero in the standstill scan |
| 4B1F | 1 |  |
| 4B22 | 1 | all zero in the standstill scan |
| 4B44 | 1 | all zero in the standstill scan |
| 4B56 | 1 | all zero in the standstill scan |
| 4B58 | 1 | all zero in the standstill scan |
| 4B59 | 1 | all zero in the standstill scan |
| 4B62 | 1 | all zero in the standstill scan |
| 4B63 | 1 |  |
| 4B66 | 1 |  |
| 4B6B | 1 | all zero in the standstill scan |
| 4B6C | 1 |  |
| 4B6E | 1 | all zero in the standstill scan |
| 4BA4 | 37 | table or structure |
| 4BA5 | 34 | all zero in the standstill scan |
| 4BA6 | 24 | table or structure |
| 4BA7 | 40 | table or structure |
| 4BAA | 18 | table or structure |
| 4BAC | 12 | all zero in the standstill scan |
| 4BB1 | 1 |  |
| 4BB2 | 1 |  |
| 4D36 | 1 |  |
| 4D37 | 1 |  |
| 4D38 | 1 |  |
| 4D3F | 1 | all zero in the standstill scan |
| F062 | 1 | all 0xFF |
| F080 | 40 | table or structure |
| F0A8 | 28 | table or structure |
| F0A9 | 1 |  |
| F0AA | 6 |  |
| F0AB | 6 |  |
| F0B0 | 40 | table or structure |
| FD01 | 256 | opaque block (signature or certificate?) |
| FD02 | 256 | opaque block (signature or certificate?) |
| FD04 | 256 | opaque block (signature or certificate?) |
