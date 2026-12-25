# ECU 0xDC: Secondary BMS entity, insulation (LBC2)

Request `18DADCF1`, response `18DAF1DC`, UDS service `22`. Network name (`F011`): `RE2CADBMS3`.

93 DIDs answer: 53 identified, 15 probable, 25 unknown. Evidence for the first two: 4 measured, 62 from a source or a standard alone, 2 hypotheses.

Generated from [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) by `tools/build_sheets.py`. Do not edit by hand. No value read on the car is published: the *Example* column holds made-up raw values that only illustrate the formula.

French version: [ecu-dc-bms2.md](../../fr/pids/ecu-dc-bms2.md)

## Identified (53)

| DID | Bytes | Confidence | Evidence | Meaning | Decoding | Example | Remarks |
|---|---|---|---|---|---|---|---|
| 9007 | 2 | 5/5 | measured | Maximum cell voltage (Wxx_avg_high_voltage) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; within a step or two of DADB 229007 with a full battery, and a compatible reading in the full scan, at mid charge ; two surveys only |
| 9009 | 2 | 5/5 | measured | Minimum cell voltage (Wxx_avg_low_voltage) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; within a step or two of DADB 229009 with a full battery, and a compatible reading in the full scan, at mid charge ; two surveys only |
| 9261 | 3 | 5/5 | measured | Absolute time of the vehicle (min) (CanZE: Abs time since first ignition) | raw [min] |  | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; same counter as DADB 229261: the difference between the two reads of the full scan is the time elapsed ; equal again in a second survey several days later ; two surveys only |
| F182 | 2 | 5/5 | source | applicationDataIdentification |  |  | ISO 14229 standard DID |
| F187 | 10 | 5/5 | source | vehicleManufacturerSparePartNumber (part number) | 293A08154R |  | ISO 14229 standard DID |
| F188 | 10 | 5/5 | source | vehicleManufacturerECUSoftwareNumber | 293868428R |  | ISO 14229 standard DID |
| F18A | 10 | 5/5 | source | systemSupplierIdentifier (supplier) | E2CAD |  | ISO 14229 standard DID |
| F18C | 20 | 5/5 | source | ECUSerialNumber |  |  | ISO 14229 standard DID ; serial number: do not publish it |
| F191 | 10 | 5/5 | source | vehicleManufacturerECUHardwareNumber | 293A04450R |  | ISO 14229 standard DID |
| F194 | 10 | 5/5 | source | systemSupplierECUSoftwareNumber | CL01 |  | ISO 14229 standard DID |
| F195 | 32 | 5/5 | source | systemSupplierECUSoftwareVersionNumber | 9010 |  | ISO 14229 standard DID |
| F196 | 10 | 5/5 | source | exhaustRegulationOrTypeApprovalNumber | HMLGT8554R |  | ISO 14229 standard DID |
| F197 | 32 | 5/5 | source | systemNameOrEngineType |  |  | ISO 14229 standard DID |
| 9000 | 4 | 4/5 | source | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9008 | 1 | 4/5 | source | Number of Maximum Cell Voltage (Wxx_id_avg_high_voltage) | raw, counted from 0 as on DADB 229008: cell number = raw + 1 |  | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; same quantity as DADB 229008, and a compatible reading in the full scan ; source only, not measured |
| 900A | 1 | 4/5 | source | Number of Minimum Cell Voltage (Wxx_id_avg_low_voltage) | raw, counted from 0 as on DADB 22900A: cell number = raw + 1 |  | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; same quantity as DADB 22900A, and a compatible reading in the full scan ; source only, not measured |
| 9013 | 2 | 4/5 | source | Minimum Temperature (Wxx_avg_low_temp) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; same quantity as DADB 229013, and a compatible reading in the full scan ; source only, not measured |
| 9014 | 2 | 4/5 | source | Maximum Temperature (Wxx_avg_high_temp) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; same quantity as DADB 229014, and a compatible reading in the full scan ; source only, not measured |
| 9015 | 2 | 4/5 | source | Isolation Impedance (Wxx_hv_isol_imped_rcy) | raw x 200 [Ohm] |  | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; plausible in the full scan ; source only, not measured |
| 9120 | 4 | 4/5 | source | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9129 | 2 | 4/5 | source | Slaves Failure Status (Wxx_slv_fail_nr).16 ; Slaves Failure Status (Wxx_slv_fail_nr).15 ; Slaves Failure Status (Wxx_slv_fail_nr).14 (+13 signals) |  |  | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; same quantity as DADB 229129, and a compatible reading in the full scan ; source only, not measured |
| 91A0 | 4 | 4/5 | source | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 91B8 | 2 | 4/5 | source | Board temperature (Wxx_raw_cpu_temp) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; source only, not measured |
| 91BF | 2 | 4/5 | source | ADC 5V reference / P5VPREF_DIAG (Wxx_raw_5v_ref_diag) | raw x 0.00195312 [bits 4-15] [V] |  | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; the source scale gives a value far from the 5 V of the name: scale not checked ; source only, not measured |
| 91E0 | 4 | 4/5 | source | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 91FA | 2 | 4/5 | source | Raw IRDD Um (Rm voltage)measurement (Wxx_raw_hv_iso_Um_mes) | raw x 0.001 [V] | 0x0F3C -> 3.9 V | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; changes between two reads ; source only, not measured |
| 91FB | 2 | 4/5 | source | IRDD Um (Rm voltage) Measurement (Wxx_hv_iso_Um_mes) | raw x 0.001 [V] | 0x0F3C -> 3.9 V | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; changes between two reads ; source only, not measured |
| 91FC | 2 | 4/5 | source | Low Voltage Supply (SUB CPU) (Wxx_raw_14v_mes) | raw x 0.000976563 [V] | 0x3600 -> 13.5 V | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; changes between two reads ; same supply voltage as DADB 229011, and a compatible reading in the full scan ; source only, not measured |
| 91FD | 1 | 4/5 | source | VBATP2_CMD - Bypass request (Wbx_lv_sply_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; source only, not measured |
| 91FE | 1 | 4/5 | source | VBATP2_CMD - Bypass value (Wbx_lv_sply_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; source only, not measured |
| 9200 | 4 | 4/5 | source | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9201 | 1 | 4/5 | source | S1_CMD - Bypass request (Wbx_hv_iso_switch_main_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; source only, not measured |
| 9202 | 1 | 4/5 | source | S1_CMD - Bypass value (Wbx_hv_iso_switch_main_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; source only, not measured |
| 9203 | 1 | 4/5 | source | S2_CMD - Bypass request (Wbx_hv_iso_switch_diag_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; source only, not measured |
| 9204 | 1 | 4/5 | source | S2_CMD - Bypass value (Wbx_hv_iso_switch_diag_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; source only, not measured |
| 9205 | 1 | 4/5 | source | P0VP_IRDD(0/60V)IRDD Bypass request (Wbx_hv_iso_supply_ctl_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; source only, not measured |
| 9206 | 1 | 4/5 | source | P0VP_IRDD - 0 or 60V IRDD Bypass value (Wbx_hv_iso_supply_ctl_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; source only, not measured |
| 9207 | 1 | 4/5 | source | P60VP_IRDD - PWM Bypass request (Wbx_hv_iso_supply_ena_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; source only, not measured |
| 9208 | 1 | 4/5 | source | P60VP_IRDD - PWM Bypass value (Wbx_hv_iso_supply_ena_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; source only, not measured |
| 920A | 2 | 4/5 | source | IRDD_MEA (with P5VP_REF2 as ADC reference) | raw x 0.001 [V] | 0x0F3C -> 3.9 V | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; changes between two reads ; source only, not measured |
| 9220 | 4 | 4/5 | source | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9240 | 4 | 4/5 | source | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9259 | 1 | 4/5 | source | BMS mode | raw |  | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; source only, not measured |
| 925A | 1 | 4/5 | source | Index of thermistor with maximal temperature value (Wxx_id_avg_high_temp) | raw, probably counted from 0 |  | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; one less than DADB 229241 in the full scan: probably counted from 0 ; source only, not measured |
| 925B | 1 | 4/5 | source | Index of thermistor with minimal temperature value (Wxx_id_avg_low_temp) | raw |  | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; start of the count not established ; source only, not measured |
| 925C | 1 | 4/5 | source | Relay status | raw [bits 6-7] |  | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; same quantity as DADB 22925C, and a compatible reading in the full scan ; source only, not measured |
| 925D | 2 | 4/5 | source | ASIC internal failure identifier(Wxx_assp1_tron_id).16 ; ASIC internal failure identifier(Wxx_assp1_tron_id).15 ; ASIC internal failure identifier(Wxx_assp1_tron_id).14 (+13 signals) |  |  | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; source only, not measured |
| 925E | 2 | 4/5 | source | CPU2 reset context(Wxx_rst_chk_sum_id).15 ; CPU2 reset context(Wxx_rst_chk_sum_id).14 ; CPU2 reset context(Wxx_rst_chk_sum_id).13 (+13 signals) |  |  | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; source only, not measured |
| 9260 | 4 | 4/5 | source | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9262 | 4 | 4/5 | measured | Vehicle odometer (km) | (raw-0x80000000)/100 [km] |  | CanZE Zoe Ph2 (LBC2) 'Vehicle distance totalizer' ; 0x80000000 must be subtracted to get the odometer ; read slightly above DADB 22925F, by the same amount in the full scan and in a second survey several days and drives later, for a reason not established ; two surveys only |
| 9280 | 4 | 4/5 | source | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9281 | 1 | 4/5 | source | Sleep condition force | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; source only, not measured |
| 9282 | 31 | 4/5 | source | PCB traceability.01 ; PCB traceability.02 ; PCB traceability.03 (+28 signals) |  |  | CanZE Zoe Ph2 (LBC2), same ECU family, same length ; traceability of the board: never publish its content ; source only, not measured |

## Probable (15)

| DID | Bytes | Confidence | Evidence | Meaning | Decoding | Example | Remarks |
|---|---|---|---|---|---|---|---|
| F010 | 16 | 4/5 | source | Fingerprint (programming fingerprint) |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) ; may hold part of a serial number: do not publish its content |
| F011 | 10 | 4/5 | source | IndexSrvData (name of the ECU diagnostic database) | RE2CADBMS3 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F012 | 10 | 4/5 | source | Manufacturer software number (Ref C) | 293868428R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A0 | 1 | 4/5 | source | diagnosticVersion | 06 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A1 | 10 | 4/5 | source | Part number (Nissan variant) | 293A08154R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A2 | 10 | 4/5 | source | Configuration file reference |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F000 | 4 | 3/5 | source | DIDs supported in range [$F001 - $F020] |  |  | same DID named in CanZE (EVC-HCM-VCM) |
| F0A0 | 2 | 3/5 | source | FOTA Status |  |  | same DID named in CanZE (LBC2) |
| F0A5 | 1 | 3/5 | source | FOTA cancel counter |  |  | same DID named in CanZE (LBC2) |
| F100 | 4 | 3/5 | source | DIDs supported in range [$F101 - $F120] |  |  | same DID named in CanZE (LBC2) |
| F111 | 10 | 3/5 | source | VehicleManufacturerECUHardwareNumber_DAI |  |  | same DID named in CanZE (ABS-VDC) |
| F120 | 4 | 3/5 | source | DIDs supported in range [$F121 - $F140] |  |  | same DID named in CanZE (EVC-HCM-VCM) |
| F121 | 20 | 3/5 | source | VehicleManufacturerECUSoftwareNumber_DAI |  |  | same DID named in CanZE (ABS-VDC) |
| 9209 | 2 | 2/5 | hypothesis | Spare SCPU ANA input (Hot Spot Temp) (Wxx_raw_hspt_temp) |  |  | CanZE Zoe Ph2 (LBC2) ; the source describes 1 byte, the answer has 2: only the name carries over |
| 920B | 4 | 1/5 | hypothesis | Nominal pack energy (Wh)? | raw [Wh]? |  | its value is the nominal energy of the 52 kWh pack in watt-hours ; a single read, no source |

## Unknown (25)

| DID | Bytes | Remarks |
|---|---|---|
| 920E | 2 | never followed live |
| 921F | 1 | never followed live |
| 9231 | 1 | never followed live |
| 9232 | 1 | all zero in the standstill scan ; never followed live |
| 9233 | 1 | all zero in the standstill scan ; never followed live |
| 9234 | 1 | never followed live |
| 9236 | 2 | all zero in the standstill scan ; never followed live |
| 9237 | 2 | never followed live |
| 9238 | 2 | never followed live |
| 925F | 1 | all zero in the standstill scan ; never followed live |
| 9283 | 4 | never followed live |
| EF10 | 1 | all zero in the standstill scan ; never followed live |
| EF11 | 1 | all zero in the standstill scan ; never followed live |
| EF12 | 1 | all zero in the standstill scan ; never followed live |
| EF13 | 1 | all zero in the standstill scan ; never followed live |
| EF15 | 1 | all zero in the standstill scan ; never followed live |
| EF16 | 6 | all 0xFF ; never followed live |
| EF17 | 6 | all 0xFF ; never followed live |
| EF18 | 6 | all 0xFF ; never followed live |
| EF19 | 6 | all 0xFF ; never followed live |
| EF20 | 6 | never followed live |
| F062 | 1 | all 0xFF ; never followed live |
| F112 | 10 | table or structure ; never followed live |
| FD00 | 256 | opaque block of 256 bytes (key, signature or certificate?): private by default ; CanZE describes a 2-byte 'Supplier reserved' under this number for the Zoe |
| FD01 | 256 | opaque block of 256 bytes (key, signature or certificate?): private by default ; CanZE describes a 2-byte 'Supplier reserved' under this number for the Zoe |
