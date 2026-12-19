# ECU 0xDC: Secondary BMS entity, insulation (LBC2)

Request `18DADCF1`, response `18DAF1DC`, UDS service `22`. Network name (`F011`): `RE2CADBMS3`.

93 DIDs answer: 56 identified, 14 probable, 23 unknown.

Generated from [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) by `tools/build_sheets.py`. Do not edit by hand. No value read on the car is published: the *Example* column holds made-up raw values that only illustrate the formula.

French version: [ecu-dc-bms2.md](../../fr/pids/ecu-dc-bms2.md)

## Identified (56)

| DID | Bytes | Confidence | Meaning | Decoding | Example | Evidence and remarks |
|---|---|---|---|---|---|---|
| F182 | 2 | 5/5 | applicationDataIdentification |  |  | ISO 14229 standard DID |
| F187 | 10 | 5/5 | vehicleManufacturerSparePartNumber (part number) | 293A08154R |  | ISO 14229 standard DID |
| F188 | 10 | 5/5 | vehicleManufacturerECUSoftwareNumber | 293868428R |  | ISO 14229 standard DID |
| F18A | 10 | 5/5 | systemSupplierIdentifier (supplier) | E2CAD |  | ISO 14229 standard DID |
| F18C | 20 | 5/5 | ECUSerialNumber |  |  | ISO 14229 standard DID |
| F191 | 10 | 5/5 | vehicleManufacturerECUHardwareNumber | 293A04450R |  | ISO 14229 standard DID |
| F194 | 10 | 5/5 | systemSupplierECUSoftwareNumber | CL01 |  | ISO 14229 standard DID |
| F195 | 32 | 5/5 | systemSupplierECUSoftwareVersionNumber | 9010 |  | ISO 14229 standard DID |
| F196 | 10 | 5/5 | exhaustRegulationOrTypeApprovalNumber | HMLGT8554R |  | ISO 14229 standard DID |
| F197 | 32 | 5/5 | systemNameOrEngineType |  |  | ISO 14229 standard DID |
| 9000 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9007 | 2 | 4/5 | Maximum cell voltage (Wxx_avg_high_voltage) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 9008 | 1 | 4/5 | Number of Maximum Cell Voltage (Wxx_id_avg_high_voltage) | raw |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 9009 | 2 | 4/5 | Minimum cell voltage (Wxx_avg_low_voltage) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 900A | 1 | 4/5 | Number of Minimum Cell Voltage (Wxx_id_avg_low_voltage) | raw |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 9013 | 2 | 4/5 | Minimum Temperature (Wxx_avg_low_temp) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 9014 | 2 | 4/5 | Maximum Temperature (Wxx_avg_high_temp) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 9015 | 2 | 4/5 | Isolation Impedance (Wxx_hv_isol_imped_rcy) | raw x 200 [Ohm] |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 9120 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9129 | 2 | 4/5 | Slaves Failure Status (Wxx_slv_fail_nr).16 ; Slaves Failure Status (Wxx_slv_fail_nr).15 ; Slaves Failure Status (Wxx_slv_fail_nr).14 (+13 signals) |  |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 91A0 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 91B8 | 2 | 4/5 | Board temperature (Wxx_raw_cpu_temp) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 91BF | 2 | 4/5 | ADC 5V reference / P5VPREF_DIAG (Wxx_raw_5v_ref_diag) | raw x 0.00195312 [bits 4-15] [V] |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 91E0 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 91FA | 2 | 4/5 | Raw IRDD Um (Rm voltage)measurement (Wxx_raw_hv_iso_Um_mes) | raw x 0.001 [V] | 0x0F3C -> 3.9 V | CanZE Zoe Ph2 (LBC2), same BMS software, same length ; changes between two reads |
| 91FB | 2 | 4/5 | IRDD Um (Rm voltage) Measurement (Wxx_hv_iso_Um_mes) | raw x 0.001 [V] | 0x0F3C -> 3.9 V | CanZE Zoe Ph2 (LBC2), same BMS software, same length ; changes between two reads |
| 91FC | 2 | 4/5 | Low Voltage Supply (SUB CPU) (Wxx_raw_14v_mes) | raw x 0.000976563 [V] | 0x3600 -> 13.5 V | CanZE Zoe Ph2 (LBC2), same BMS software, same length ; changes between two reads |
| 91FD | 1 | 4/5 | VBATP2_CMD - Bypass request (Wbx_lv_sply_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 91FE | 1 | 4/5 | VBATP2_CMD - Bypass value (Wbx_lv_sply_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 9200 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9201 | 1 | 4/5 | S1_CMD - Bypass request (Wbx_hv_iso_switch_main_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 9202 | 1 | 4/5 | S1_CMD - Bypass value (Wbx_hv_iso_switch_main_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 9203 | 1 | 4/5 | S2_CMD - Bypass request (Wbx_hv_iso_switch_diag_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 9204 | 1 | 4/5 | S2_CMD - Bypass value (Wbx_hv_iso_switch_diag_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 9205 | 1 | 4/5 | P0VP_IRDD(0/60V)IRDD Bypass request (Wbx_hv_iso_supply_ctl_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 9206 | 1 | 4/5 | P0VP_IRDD - 0 or 60V IRDD Bypass value (Wbx_hv_iso_supply_ctl_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 9207 | 1 | 4/5 | P60VP_IRDD - PWM Bypass request (Wbx_hv_iso_supply_ena_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 9208 | 1 | 4/5 | P60VP_IRDD - PWM Bypass value (Wbx_hv_iso_supply_ena_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 9209 | 2 | 4/5 | Spare SCPU ANA input (Hot Spot Temp) (Wxx_raw_hspt_temp) | (raw - 40) [bits 0-7] [°C] |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 920A | 2 | 4/5 | IRDD_MEA (with P5VP_REF2 as ADC reference) | raw x 0.001 [V] | 0x0F3C -> 3.9 V | CanZE Zoe Ph2 (LBC2), same BMS software, same length ; changes between two reads |
| 9220 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9240 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9259 | 1 | 4/5 | BMS mode | raw |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 925A | 1 | 4/5 | Index of thermistor with maximal temperature value (Wxx_id_avg_high_temp) | raw |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 925B | 1 | 4/5 | Index of thermistor with minimal temperature value (Wxx_id_avg_low_temp) | raw |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 925C | 1 | 4/5 | Relay status | raw [bits 6-7] |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 925D | 2 | 4/5 | ASIC internal failure identifier(Wxx_assp1_tron_id).16 ; ASIC internal failure identifier(Wxx_assp1_tron_id).15 ; ASIC internal failure identifier(Wxx_assp1_tron_id).14 (+13 signals) |  |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 925E | 2 | 4/5 | CPU2 reset context(Wxx_rst_chk_sum_id).15 ; CPU2 reset context(Wxx_rst_chk_sum_id).14 ; CPU2 reset context(Wxx_rst_chk_sum_id).13 (+13 signals) |  |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 9260 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9261 | 3 | 4/5 | Abs time since first ignition | raw ['] |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 9262 | 4 | 4/5 | Vehicle odometer (km) | (raw-0x80000000)/100 [km] |  | CanZE Zoe Ph2 LBC2 'Vehicle distance totalizer' ; 0x80000000 must be subtracted to get the odometer |
| 9280 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9281 | 1 | 4/5 | Sleep condition force | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| 9282 | 31 | 4/5 | PCB traceability.01 ; PCB traceability.02 ; PCB traceability.03 (+28 signals) |  |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| FD00 | 256 | 4/5 | Supplier reserved | raw [bits 0-15] |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |
| FD01 | 256 | 4/5 | Supplier reserved1 | raw [bits 0-15] |  | CanZE Zoe Ph2 (LBC2), same BMS software, same length |

## Probable (14)

| DID | Bytes | Confidence | Meaning | Decoding | Example | Evidence and remarks |
|---|---|---|---|---|---|---|
| F010 | 16 | 4/5 | Fingerprint (programming fingerprint) |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F011 | 10 | 4/5 | IndexSrvData (name of the ECU diagnostic database) | RE2CADBMS3 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F012 | 10 | 4/5 | Manufacturer software number (Ref C) | 293868428R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A0 | 1 | 4/5 | diagnosticVersion | 06 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A1 | 10 | 4/5 | Part number (Nissan variant) | 293A08154R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A2 | 10 | 4/5 | Configuration file reference |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F000 | 4 | 3/5 | DIDs supported in range [$F001 - $F020] |  |  | same DID named in CanZE (EVC-HCM-VCM) |
| F0A0 | 2 | 3/5 | FOTA Status |  |  | same DID named in CanZE (LBC2) |
| F0A5 | 1 | 3/5 | FOTA cancel counter |  |  | same DID named in CanZE (LBC2) |
| F100 | 4 | 3/5 | DIDs supported in range [$F101 - $F120] |  |  | same DID named in CanZE (LBC2) |
| F111 | 10 | 3/5 | VehicleManufacturerECUHardwareNumber_DAI |  |  | same DID named in CanZE (ABS-VDC) |
| F120 | 4 | 3/5 | DIDs supported in range [$F121 - $F140] |  |  | same DID named in CanZE (EVC-HCM-VCM) |
| F121 | 20 | 3/5 | VehicleManufacturerECUSoftwareNumber_DAI |  |  | same DID named in CanZE (ABS-VDC) |
| 920B | 4 | 1/5 | Nominal pack energy (Wh)? | raw |  | 52000, like the 52 kWh of the pack |

## Unknown (23)

| DID | Bytes | Remarks |
|---|---|---|
| 920E | 2 |  |
| 921F | 1 |  |
| 9231 | 1 |  |
| 9232 | 1 | all zero in the standstill scan |
| 9233 | 1 | all zero in the standstill scan |
| 9234 | 1 |  |
| 9236 | 2 | all zero in the standstill scan |
| 9237 | 2 |  |
| 9238 | 2 |  |
| 925F | 1 | all zero in the standstill scan |
| 9283 | 4 |  |
| EF10 | 1 | all zero in the standstill scan |
| EF11 | 1 | all zero in the standstill scan |
| EF12 | 1 | all zero in the standstill scan |
| EF13 | 1 | all zero in the standstill scan |
| EF15 | 1 | all zero in the standstill scan |
| EF16 | 6 | all 0xFF |
| EF17 | 6 | all 0xFF |
| EF18 | 6 | all 0xFF |
| EF19 | 6 | all 0xFF |
| EF20 | 6 |  |
| F062 | 1 | all 0xFF |
| F112 | 10 | table or structure |
