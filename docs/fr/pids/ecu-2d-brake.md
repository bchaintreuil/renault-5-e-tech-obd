# ECU 0x2D : Freinage intégré, ABS/ESC (Continental MK C2)

Requête `18DA2DF1`, réponse `18DAF12D`, service UDS `22`. Nom réseau (`F011`) : `RCONTIEBA2`.

204 DIDs répondent : 10 identifiés, 154 probables, 40 inconnus.

Généré depuis [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) par `tools/build_sheets.py`. Ne pas modifier à la main. Aucune valeur relevée sur la voiture n'est publiée : la colonne *Exemple* contient des valeurs brutes inventées, qui illustrent seulement la formule.

Version anglaise : [ecu-2d-brake.md](../../en/pids/ecu-2d-brake.md)

## Identifiés (10)

| DID | Octets | Indice | Signification | Décodage | Exemple | Preuves et remarques |
|---|---|---|---|---|---|---|
| F182 | 10 | 5/5 | applicationDataIdentification |  |  | DID normalisé ISO 14229 |
| F186 | 1 | 5/5 | activeDiagnosticSession |  |  | DID normalisé ISO 14229 |
| F187 | 10 | 5/5 | vehicleManufacturerSparePartNumber (référence pièce) | 476609701R |  | DID normalisé ISO 14229 |
| F188 | 10 | 5/5 | vehicleManufacturerECUSoftwareNumber | 476609701R |  | DID normalisé ISO 14229 |
| F18A | 10 | 5/5 | systemSupplierIdentifier (fournisseur) | CAS |  | DID normalisé ISO 14229 |
| F18C | 20 | 5/5 | ECUSerialNumber |  |  | DID normalisé ISO 14229 |
| F190 | 17 | 5/5 | VIN |  |  | DID normalisé ISO 14229 |
| F191 | 10 | 5/5 | vehicleManufacturerECUHardwareNumber | 285J95274R |  | DID normalisé ISO 14229 |
| F194 | 10 | 5/5 | systemSupplierECUSoftwareNumber | MKC2E |  | DID normalisé ISO 14229 |
| F195 | 32 | 5/5 | systemSupplierECUSoftwareVersionNumber | NC2CG002261  -  MLC7015 |  | DID normalisé ISO 14229 |

## Probables (154)

| DID | Octets | Indice | Signification | Décodage | Exemple | Preuves et remarques |
|---|---|---|---|---|---|---|
| 4B06 | 4 | 5/5 | Internal odometer (odomètre interne) | raw [bits 4-31] x 10 m [km] |  | CanZE Zoe Ph2 (ABS-VDC) ; identique à l'odomètre du BMS (DADB 22925F) |
| 0100 | 2 | 4/5 | Steering Wheel Angle ; Steering angle | (raw - 32767) x 0.1 [°] |  | OBDb Nissan-Qashqai, CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B00 | 2 | 4/5 | WheelSpeed FL ; Front left wheel speed | raw x 0.01 [km/h] | 0x1388 -> 50 km/h | OBDb Nissan-Ariya, CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B01 | 2 | 4/5 | WheelSpeed FR ; Front right wheel speed | raw x 0.01 [km/h] | 0x1388 -> 50 km/h | OBDb Nissan-Ariya, CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B02 | 2 | 4/5 | WheelSpeed RL ; Rear left wheel speed | raw x 0.01 [km/h] | 0x1388 -> 50 km/h | OBDb Nissan-Ariya, CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B03 | 2 | 4/5 | WheelSpeed RR ; Rear right wheel speed | raw x 0.01 [km/h] | 0x1388 -> 50 km/h | OBDb Nissan-Ariya, CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B04 | 2 | 4/5 | Vehicle speed | raw x 0.01 [km/h] | 0x1388 -> 50 km/h | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B07 | 1 | 4/5 | Longitudinal acceleration | (raw - 127) x 0.1 [m/s²] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B0B | 1 | 4/5 | Lateral acceleration | (raw - 127) x 0.02 [g] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B0D | 1 | 4/5 | Activation switch state | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B0E | 1 | 4/5 | Braking pressure ; Main brake cylinder pressure | raw [Bar] |  | OBDb Nissan-Qashqai, CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B11 | 1 | 4/5 | Brake Pedal Position | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B12 | 2 | 4/5 | Hydraulic valves and pump.outlet EV RR ; Hydraulic valves and pump.inlet EV RR ; Hydraulic valves and pump.outlet EV RL (+10 signaux) |  |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B14 | 1 | 4/5 | Hazard lights activation state | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B15 | 1 | 4/5 | Brake lights activation state | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B1A | 1 | 4/5 | Vehicle Status | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B20 | 1 | 4/5 | AEB Ped function inhibtion state | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B23 | 1 | 4/5 | Vehicule_Hybridation_level | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B24 | 2 | 4/5 | Real Tires Circumference | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B26 | 1 | 4/5 | GearBox Type.GearBoxType | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B27 | 1 | 4/5 | Parking Brake Type | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B2A | 1 | 4/5 | MULTIEXP function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B2B | 1 | 4/5 | HBA function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B2C | 1 | 4/5 | EBP function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B30 | 1 | 4/5 | AEBS function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B31 | 1 | 4/5 | HSA function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B33 | 1 | 4/5 | Calibration variant | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B34 | 1 | 4/5 | Filling status | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B35 | 8 | 4/5 | Function status.EBD function.failure status ; Function status.EBD function.activation status ; Function status.ABS function.failure status (+57 signaux) |  |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B36 | 1 | 4/5 | Steering wheel angle offset | (raw - 127) x 0.2 [°] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B37 | 1 | 4/5 | Lateral acceleration offset | (raw - 127) x 0.01 [g] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B38 | 1 | 4/5 | Longitudinal acceleration offset | (raw - 127) x 0.0981 [m/s²] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B3C | 1 | 4/5 | ESC Orientation | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B3E | 1 | 4/5 | ASR function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B3F | 1 | 4/5 | AEB Type | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B40 | 1 | 4/5 | AYC function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B42 | 2 | 4/5 | Steering Wheel Speed | (raw - 32767) x 0.1 [°/s] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique ; varie entre deux lectures |
| 4B43 | 1 | 4/5 | BLA function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B45 | 1 | 4/5 | Integrated sensors gateway activation deactivation | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B49 | 1 | 4/5 | HLA function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B52 | 1 | 4/5 | GCC function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B54 | 1 | 4/5 | SSF function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B57 | 1 | 4/5 | Roller Bench Mode function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B5C | 1 | 4/5 | OBD function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B5E | 1 | 4/5 | BCR function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4B61 | 1 | 4/5 | DTV Function | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4BA0 | 88 | 4/5 | ECU Activities.GeneralData.Calibration file reference ; ECU Activities.GeneralData.ECU ON time ; ECU Activities.GeneralData.IgnitionCyclesDuration.C1 (+32 signaux) |  |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4BA1 | 28 | 4/5 | ECU Activities.ActivationCounters.EBD Activations ; ECU Activities.ActivationCounters.ABS ActivationsByDeceleration.C1 ; ECU Activities.ActivationCounters.ABS ActivationsByDeceleration.C2 (+11 signaux) |  |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4BA3 | 233 | 4/5 | ECU Activities.PhysicalData.AxDurationbyLongitudinalAcceleraion.C1 ; ECU Activities.PhysicalData.AxDurationbyLongitudinalAcceleraion.C2 ; ECU Activities.PhysicalData.AxDurationbyLongitudinalAcceleraion.C3 (+91 signaux) |  |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4BBA | 1 | 4/5 | Malfunction flags inhibition in development | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4BBB | 1 | 4/5 | Signed Wheel Speed Sensors Configuration | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4BBD | 1 | 4/5 | Ax monitoring inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4BD5 | 1 | 4/5 | AEBS evolved diagnostic activation deactivation | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4BD6 | 8 | 4/5 | AEBS Braking Levels.MaxPedThreshold.ADAS ; AEBS Braking Levels.MaxCityThreshold.ADAS ; AEBS Braking Levels.MaxStrongThreshold.ADAS (+1 signaux) | raw [bits 0-15] [N·m] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4BD9 | 1 | 4/5 | SWA parameter configuration | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4BDB | 1 | 4/5 | ConfigModeSSF2 | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4BF0 | 1 | 4/5 | TPMS Indirect function inhibition state | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4BFE | 1 | 4/5 | TPMS KmForAutomaticCalibDemand | raw x 50 [km] | 0xF7 -> 12350 km | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4BFF | 1 | 4/5 | TPMS DaysForAutomaticCalibDemand | raw x 2 [d] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C00 | 1 | 4/5 | TPMS WarningIndicatorPunctureFrontLeft | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C01 | 1 | 4/5 | TPMS WarningIndicatorPunctureFrontRight | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C02 | 1 | 4/5 | TPMS WarningIndicatorPunctureRearLeft | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C03 | 1 | 4/5 | TPMS WarningIndicatorPunctureRearRight | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C04 | 1 | 4/5 | TPMS WarningIndicatorDiffusionFrontLeft | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C05 | 1 | 4/5 | TPMS WarningIndicatorDiffusionFrontRight | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C06 | 1 | 4/5 | TPMS WarningIndicatorDiffusionRearLeft | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C07 | 1 | 4/5 | TPMS WarningIndicatorDiffusionRearRight | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C08 | 2 | 4/5 | TPMS CalibrationKmHistory0 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C09 | 2 | 4/5 | TPMS CalibrationKmHistory1 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C0A | 2 | 4/5 | TPMS CalibrationKmHistory2 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C0B | 2 | 4/5 | TPMS CalibrationKmHistory3 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C0C | 2 | 4/5 | TPMS WarningKmHistory0 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C0D | 2 | 4/5 | TPMS WarningKmHistory1 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C0E | 2 | 4/5 | TPMS WarningKmHistory2 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C0F | 2 | 4/5 | TPMS WarningKmHistory3 | raw x 5 [km] | 0x09A5 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C10 | 1 | 4/5 | TPMS CalibrationTemperatureHistory0 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C11 | 1 | 4/5 | TPMS CalibrationTemperatureHistory1 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C12 | 1 | 4/5 | TPMS CalibrationTemperatureHistory2 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C13 | 1 | 4/5 | TPMS CalibrationTemperatureHistory3 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C14 | 1 | 4/5 | TPMS WarningTemperatureHistory0 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C15 | 1 | 4/5 | TPMS WarningTemperatureHistory1 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C16 | 1 | 4/5 | TPMS WarningTemperatureHistory2 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C17 | 1 | 4/5 | TPMS WarningTemperatureHistory3 | (raw - 6) x 5 [bits 4-7] [°C] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C18 | 2 | 4/5 | TPMS DaysSince1stIgnitionAtCalibrationHistory0 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C19 | 2 | 4/5 | TPMS DaysSince1stIgnitionAtCalibrationHistory1 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C1A | 2 | 4/5 | TPMS DaysSince1stIgnitionAtCalibrationHistory2 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C1C | 2 | 4/5 | TPMS DaysSince1stIgnitionAtWarningHistory0 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C1D | 2 | 4/5 | TPMS DaysSince1stIgnitionAtWarningHistory1 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C1E | 2 | 4/5 | TPMS DaysSince1stIgnitionAtWarningHistory2 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C1F | 2 | 4/5 | TPMS DaysSince1stIgnitionAtWarningHistory3 | raw x 2 [bits 4-15] [d] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C20 | 1 | 4/5 | TPMS TimeFromLastCalibration | raw x 2 [d] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C21 | 2 | 4/5 | TPMS KmFromLastCalibration | raw [km] | 0x3039 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C22 | 2 | 4/5 | TPMS CalibStatusRollRadius.7 ; TPMS CalibStatusRollRadius.6 ; TPMS CalibStatusRollRadius.5 (+4 signaux) | raw [bits 2-3] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C23 | 2 | 4/5 | TPMS CalibStatusRollSpectrum_FL.8 ; TPMS CalibStatusRollSpectrum_FL.7 ; TPMS CalibStatusRollSpectrum_FL.6 (+5 signaux) | raw [bits 0-1] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C24 | 2 | 4/5 | TPMS CalibStatusRollSpectrum_FR.8 ; TPMS CalibStatusRollSpectrum_FR.7 ; TPMS CalibStatusRollSpectrum_FR.6 (+5 signaux) | raw [bits 0-1] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C25 | 2 | 4/5 | TPMS CalibStatusRollSpectrum_RL.8 ; TPMS CalibStatusRollSpectrum_RL.7 ; TPMS CalibStatusRollSpectrum_RL.6 (+5 signaux) | raw [bits 0-1] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C26 | 2 | 4/5 | TPMS CalibStatusRollSpectrum_RR.8 ; TPMS CalibStatusRollSpectrum_RR.7 ; TPMS CalibStatusRollSpectrum_RR.6 (+5 signaux) | raw [bits 0-1] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C2C | 1 | 4/5 | TPMS WSAModuleOntime | raw x 2.55 [%] | 0x14 -> 51 % | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C2D | 1 | 4/5 | TPMS WRAModuleOntime | raw [%] | 0x32 -> 50 % | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C2E | 1 | 4/5 | TPMS AutomaticAlertByKm | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4C2F | 1 | 4/5 | TPMS AutomaticAlertByDays | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D01 | 2 | 4/5 | EPB.VehicleConfiguration ; EPB.VehicleConfiguration.AutoApplyInhibitionMode ; EPB.VehicleConfiguration.StopAndStartMode (+4 signaux) | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D02 | 1 | 4/5 | EPB.Studies_CAN_Frames | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D03 | 1 | 4/5 | EPB.FactoryMode | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D05 | 27 | 4/5 | EPB.Software_Name |  |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D06 | 1 | 4/5 | EPB.ActuatorBatteryVoltageRR | raw x 0.1 [V] | 0x27 -> 3.9 V | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D07 | 1 | 4/5 | EPB.ActuatorBatteryVoltageRL | raw x 0.1 [V] | 0x27 -> 3.9 V | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D08 | 1 | 4/5 | EPB.ActuatorCurrentnominalValueRR | raw x 0.2 [A] | 0x32 -> 10 A | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D09 | 1 | 4/5 | EPB.ActuatorCurrentnominalValueRL | raw x 0.2 [A] | 0x32 -> 10 A | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D0A | 1 | 4/5 | EPB.VehicleForwardSlope | raw [%g] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D0E | 1 | 4/5 | EPB.SwitchState | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D0F | 1 | 4/5 | EPB.FailureLevel | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D10 | 1 | 4/5 | EPB.DynamicBrakingCounter | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D11 | 1 | 4/5 | EPB_BrakeStatusLeft | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D12 | 1 | 4/5 | EPB_BrakeStatusRight | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D14 | 2 | 4/5 | EPB.Highest BrakeDiscTemperature | raw [°C] | 0x0014 -> 20 °C | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D15 | 3 | 4/5 | EPB.MileageAtHighestBrakeDiscTemperature | raw [km] | 0x003039 -> 12345 km | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D16 | 3 | 4/5 | EPB.ManualApplyCounter | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D17 | 3 | 4/5 | EPB.ApplyCounterLess5 | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D18 | 3 | 4/5 | EPB.ApplyCounterLess10 | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D19 | 3 | 4/5 | EPB.ApplyCounterLess20 | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D1A | 3 | 4/5 | EPB.ApplyCounterLess25 | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D1B | 3 | 4/5 | EPB.ApplyCounterMore25 | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D1C | 3 | 4/5 | EPB.ReclampCounterOnWheelTop | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D1D | 3 | 4/5 | EPB.ReclampCounterHTR | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D1E | 2 | 4/5 | EPB.VehicleSpeedRef | raw [kph] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D1F | 1 | 4/5 | EPB.ParkingBrakeBindingStatusDisplay | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D20 | 1 | 4/5 | EPB.ParkingBrakeMalfunctionDisplay | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D21 | 1 | 4/5 | EPB.NotImmobilizedVehicleWarning | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D22 | 1 | 4/5 | EPB.NotTightenedWarning | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D23 | 1 | 4/5 | EPBTightenRequestUnavailable | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D24 | 1 | 4/5 | EPB.BrakePedalRequestDisplay | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D25 | 1 | 4/5 | EPB.DynamicBrakingDisplay | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D26 | 1 | 4/5 | EPB.TakeOffInhibitionWarning | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D27 | 1 | 4/5 | EPB.LED_State | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| 4D28 | 1 | 4/5 | EPB.MalfunctionDisplay | raw |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique |
| F011 | 10 | 4/5 | IndexSrvData (nom de la base diag du calculateur) | RCONTIEBA2 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F012 | 10 | 4/5 | Numéro de logiciel constructeur (Ref C) | 478551391V |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A0 | 1 | 4/5 | diagnosticVersion (version de diagnostic) | 07 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A1 | 10 | 4/5 | Référence pièce (variante Nissan) | 476609701R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A2 | 10 | 4/5 | Référence du fichier de configuration | 478578180R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| 4B3A | 20 | 3/5 | Steering Wheel Angle Traceability.Serial Number ; Steering Wheel Angle Traceability.Year ; Steering Wheel Angle Traceability.Month (+3 signaux) | raw [bits 0-31] [e+08] |  | CanZE Zoe Ph2 ; longueur différente (20 octets pour 16) |
| 4BA2 | 78 | 3/5 | ECU Activities.ActivationTimers.EBD duration ; ECU Activities.ActivationTimers.ABSdurationbypressure level.C1.K1 ; ECU Activities.ActivationTimers.ABSdurationbypressure level.C1.K2 (+38 signaux) |  |  | CanZE Zoe Ph2 ; longueur différente (78 octets pour 77) |
| 4C1B | 2 | 3/5 | TPMS-DaysSince1stIgn.AtCalib.History3 | raw [bits 0-7] |  | CanZE Zoe Ph2 ; longueur différente (2 octets pour 1) |
| 4D0B | 2 | 3/5 | EPB.BrakeForceEstimated ValueRight | raw x 0.1 [bits 0-7] [kN] |  | CanZE Zoe Ph2 ; longueur différente (2 octets pour 1) |
| 4D0C | 2 | 3/5 | EPB.BrakeForceEstimated ValueLeft | raw x 0.1 [bits 0-7] [kN] |  | CanZE Zoe Ph2 ; longueur différente (2 octets pour 1) |
| 4D13 | 4 | 3/5 | EPB_BrakeDiscTemperature | raw [bits 0-15] [°C] |  | CanZE Zoe Ph2 ; longueur différente (4 octets pour 2) |
| 4D29 | 3 | 3/5 | EPB.RequestBrakeControl | raw [bits 0-7] |  | CanZE Zoe Ph2 ; longueur différente (3 octets pour 1) |
| F0A0 | 1 | 3/5 | FOTA Status |  |  | même DID nommé dans CanZE (LBC2) |
| F0A1 | 10 | 3/5 | FOTA_Resume flag and Address |  |  | même DID nommé dans CanZE (S-GW3) |
| F0A5 | 1 | 3/5 | FOTA cancel counter |  |  | même DID nommé dans CanZE (LBC2) |
| 012F | 1 | 2/5 | Supply voltage (tension d'alimentation) | formule Zoe raw x 0.1 [V] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique, mais l'échelle Zoe donne plus que le 12 V lu ailleurs : échelle douteuse |
| 4B0C | 2 | 2/5 | Yaw speed (vitesse de lacet) | formule Zoe (raw - 32767) x 0.2 [°/s] |  | CanZE Zoe Ph2 (ABS-VDC), longueur identique, mais la formule Zoe donne une valeur impossible à l'arrêt : échelle ou décalage différents sur la R5 |
| 4D04 | 6 | 2/5 | EPB.PBC_version |  |  | CanZE Zoe Ph2 ; longueur différente (6 octets pour 27) |

## Inconnus (40)

| DID | Octets | Remarques |
|---|---|---|
| 4A05 | 1 | tout à zéro au scan à l'arrêt |
| 4A06 | 1 |  |
| 4A07 | 1 | tout à zéro au scan à l'arrêt |
| 4A08 | 1 |  |
| 4A09 | 2 |  |
| 4A0A | 3 | tout à zéro au scan à l'arrêt |
| 4B1F | 1 |  |
| 4B22 | 1 | tout à zéro au scan à l'arrêt |
| 4B44 | 1 | tout à zéro au scan à l'arrêt |
| 4B56 | 1 | tout à zéro au scan à l'arrêt |
| 4B58 | 1 | tout à zéro au scan à l'arrêt |
| 4B59 | 1 | tout à zéro au scan à l'arrêt |
| 4B62 | 1 | tout à zéro au scan à l'arrêt |
| 4B63 | 1 |  |
| 4B66 | 1 |  |
| 4B6B | 1 | tout à zéro au scan à l'arrêt |
| 4B6C | 1 |  |
| 4B6E | 1 | tout à zéro au scan à l'arrêt |
| 4BA4 | 37 | table ou structure |
| 4BA5 | 34 | tout à zéro au scan à l'arrêt |
| 4BA6 | 24 | table ou structure |
| 4BA7 | 40 | table ou structure |
| 4BAA | 18 | table ou structure |
| 4BAC | 12 | tout à zéro au scan à l'arrêt |
| 4BB1 | 1 |  |
| 4BB2 | 1 |  |
| 4D36 | 1 |  |
| 4D37 | 1 |  |
| 4D38 | 1 |  |
| 4D3F | 1 | tout à zéro au scan à l'arrêt |
| F062 | 1 | tout à 0xFF |
| F080 | 40 | table ou structure |
| F0A8 | 28 | table ou structure |
| F0A9 | 1 |  |
| F0AA | 6 |  |
| F0AB | 6 |  |
| F0B0 | 40 | table ou structure |
| FD01 | 256 | bloc opaque (signature ou certificat ?) |
| FD02 | 256 | bloc opaque (signature ou certificat ?) |
| FD04 | 256 | bloc opaque (signature ou certificat ?) |
