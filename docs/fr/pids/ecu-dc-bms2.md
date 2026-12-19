# ECU 0xDC : Seconde entité BMS, isolement (LBC2)

Requête `18DADCF1`, réponse `18DAF1DC`, service UDS `22`. Nom réseau (`F011`) : `RE2CADBMS3`.

93 DIDs répondent : 56 identifiés, 14 probables, 23 inconnus.

Généré depuis [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) par `tools/build_sheets.py`. Ne pas modifier à la main. Aucune valeur relevée sur la voiture n'est publiée : la colonne *Exemple* contient des valeurs brutes inventées, qui illustrent seulement la formule.

Version anglaise : [ecu-dc-bms2.md](../../en/pids/ecu-dc-bms2.md)

## Identifiés (56)

| DID | Octets | Indice | Signification | Décodage | Exemple | Preuves et remarques |
|---|---|---|---|---|---|---|
| F182 | 2 | 5/5 | applicationDataIdentification |  |  | DID normalisé ISO 14229 |
| F187 | 10 | 5/5 | vehicleManufacturerSparePartNumber (référence pièce) | 293A08154R |  | DID normalisé ISO 14229 |
| F188 | 10 | 5/5 | vehicleManufacturerECUSoftwareNumber | 293868428R |  | DID normalisé ISO 14229 |
| F18A | 10 | 5/5 | systemSupplierIdentifier (fournisseur) | E2CAD |  | DID normalisé ISO 14229 |
| F18C | 20 | 5/5 | ECUSerialNumber |  |  | DID normalisé ISO 14229 |
| F191 | 10 | 5/5 | vehicleManufacturerECUHardwareNumber | 293A04450R |  | DID normalisé ISO 14229 |
| F194 | 10 | 5/5 | systemSupplierECUSoftwareNumber | CL01 |  | DID normalisé ISO 14229 |
| F195 | 32 | 5/5 | systemSupplierECUSoftwareVersionNumber | 9010 |  | DID normalisé ISO 14229 |
| F196 | 10 | 5/5 | exhaustRegulationOrTypeApprovalNumber | HMLGT8554R |  | DID normalisé ISO 14229 |
| F197 | 32 | 5/5 | systemNameOrEngineType |  |  | DID normalisé ISO 14229 |
| 9000 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9007 | 2 | 4/5 | Maximum cell voltage (Wxx_avg_high_voltage) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 9008 | 1 | 4/5 | Number of Maximum Cell Voltage (Wxx_id_avg_high_voltage) | raw |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 9009 | 2 | 4/5 | Minimum cell voltage (Wxx_avg_low_voltage) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 900A | 1 | 4/5 | Number of Minimum Cell Voltage (Wxx_id_avg_low_voltage) | raw |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 9013 | 2 | 4/5 | Minimum Temperature (Wxx_avg_low_temp) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 9014 | 2 | 4/5 | Maximum Temperature (Wxx_avg_high_temp) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 9015 | 2 | 4/5 | Isolation Impedance (Wxx_hv_isol_imped_rcy) | raw x 200 [Ohm] |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 9120 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9129 | 2 | 4/5 | Slaves Failure Status (Wxx_slv_fail_nr).16 ; Slaves Failure Status (Wxx_slv_fail_nr).15 ; Slaves Failure Status (Wxx_slv_fail_nr).14 (+13 signaux) |  |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 91A0 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 91B8 | 2 | 4/5 | Board temperature (Wxx_raw_cpu_temp) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 91BF | 2 | 4/5 | ADC 5V reference / P5VPREF_DIAG (Wxx_raw_5v_ref_diag) | raw x 0.00195312 [bits 4-15] [V] |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 91E0 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 91FA | 2 | 4/5 | Raw IRDD Um (Rm voltage)measurement (Wxx_raw_hv_iso_Um_mes) | raw x 0.001 [V] | 0x0F3C -> 3.9 V | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique ; varie entre deux lectures |
| 91FB | 2 | 4/5 | IRDD Um (Rm voltage) Measurement (Wxx_hv_iso_Um_mes) | raw x 0.001 [V] | 0x0F3C -> 3.9 V | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique ; varie entre deux lectures |
| 91FC | 2 | 4/5 | Low Voltage Supply (SUB CPU) (Wxx_raw_14v_mes) | raw x 0.000976563 [V] | 0x3600 -> 13.5 V | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique ; varie entre deux lectures |
| 91FD | 1 | 4/5 | VBATP2_CMD - Bypass request (Wbx_lv_sply_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 91FE | 1 | 4/5 | VBATP2_CMD - Bypass value (Wbx_lv_sply_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 9200 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9201 | 1 | 4/5 | S1_CMD - Bypass request (Wbx_hv_iso_switch_main_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 9202 | 1 | 4/5 | S1_CMD - Bypass value (Wbx_hv_iso_switch_main_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 9203 | 1 | 4/5 | S2_CMD - Bypass request (Wbx_hv_iso_switch_diag_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 9204 | 1 | 4/5 | S2_CMD - Bypass value (Wbx_hv_iso_switch_diag_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 9205 | 1 | 4/5 | P0VP_IRDD(0/60V)IRDD Bypass request (Wbx_hv_iso_supply_ctl_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 9206 | 1 | 4/5 | P0VP_IRDD - 0 or 60V IRDD Bypass value (Wbx_hv_iso_supply_ctl_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 9207 | 1 | 4/5 | P60VP_IRDD - PWM Bypass request (Wbx_hv_iso_supply_ena_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 9208 | 1 | 4/5 | P60VP_IRDD - PWM Bypass value (Wbx_hv_iso_supply_ena_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 9209 | 2 | 4/5 | Spare SCPU ANA input (Hot Spot Temp) (Wxx_raw_hspt_temp) | (raw - 40) [bits 0-7] [°C] |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 920A | 2 | 4/5 | IRDD_MEA (with P5VP_REF2 as ADC reference) | raw x 0.001 [V] | 0x0F3C -> 3.9 V | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique ; varie entre deux lectures |
| 9220 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9240 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9259 | 1 | 4/5 | BMS mode | raw |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 925A | 1 | 4/5 | Index of thermistor with maximal temperature value (Wxx_id_avg_high_temp) | raw |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 925B | 1 | 4/5 | Index of thermistor with minimal temperature value (Wxx_id_avg_low_temp) | raw |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 925C | 1 | 4/5 | Relay status | raw [bits 6-7] |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 925D | 2 | 4/5 | ASIC internal failure identifier(Wxx_assp1_tron_id).16 ; ASIC internal failure identifier(Wxx_assp1_tron_id).15 ; ASIC internal failure identifier(Wxx_assp1_tron_id).14 (+13 signaux) |  |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 925E | 2 | 4/5 | CPU2 reset context(Wxx_rst_chk_sum_id).15 ; CPU2 reset context(Wxx_rst_chk_sum_id).14 ; CPU2 reset context(Wxx_rst_chk_sum_id).13 (+13 signaux) |  |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 9260 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9261 | 3 | 4/5 | Abs time since first ignition | raw ['] |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 9262 | 4 | 4/5 | Kilométrage véhicule (km) | (raw-0x80000000)/100 [km] |  | CanZE Zoe Ph2 LBC2 « Vehicle distance totalizer » ; il faut retirer 0x80000000 pour retrouver l'odomètre |
| 9280 | 4 | 4/5 | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9281 | 1 | 4/5 | Sleep condition force | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| 9282 | 31 | 4/5 | PCB traceability.01 ; PCB traceability.02 ; PCB traceability.03 (+28 signaux) |  |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| FD00 | 256 | 4/5 | Supplier reserved | raw [bits 0-15] |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |
| FD01 | 256 | 4/5 | Supplier reserved1 | raw [bits 0-15] |  | CanZE Zoe Ph2 (LBC2), même logiciel BMS, longueur identique |

## Probables (14)

| DID | Octets | Indice | Signification | Décodage | Exemple | Preuves et remarques |
|---|---|---|---|---|---|---|
| F010 | 16 | 4/5 | Fingerprint (empreinte de programmation) |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F011 | 10 | 4/5 | IndexSrvData (nom de la base diag du calculateur) | RE2CADBMS3 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F012 | 10 | 4/5 | Numéro de logiciel constructeur (Ref C) | 293868428R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A0 | 1 | 4/5 | diagnosticVersion (version de diagnostic) | 06 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A1 | 10 | 4/5 | Référence pièce (variante Nissan) | 293A08154R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A2 | 10 | 4/5 | Référence du fichier de configuration |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F000 | 4 | 3/5 | DIDs supported in range [$F001 - $F020] |  |  | même DID nommé dans CanZE (EVC-HCM-VCM) |
| F0A0 | 2 | 3/5 | FOTA Status |  |  | même DID nommé dans CanZE (LBC2) |
| F0A5 | 1 | 3/5 | FOTA cancel counter |  |  | même DID nommé dans CanZE (LBC2) |
| F100 | 4 | 3/5 | DIDs supported in range [$F101 - $F120] |  |  | même DID nommé dans CanZE (LBC2) |
| F111 | 10 | 3/5 | VehicleManufacturerECUHardwareNumber_DAI |  |  | même DID nommé dans CanZE (ABS-VDC) |
| F120 | 4 | 3/5 | DIDs supported in range [$F121 - $F140] |  |  | même DID nommé dans CanZE (EVC-HCM-VCM) |
| F121 | 20 | 3/5 | VehicleManufacturerECUSoftwareNumber_DAI |  |  | même DID nommé dans CanZE (ABS-VDC) |
| 920B | 4 | 1/5 | Énergie nominale du pack (Wh) ? | raw |  | 52000, comme les 52 kWh du pack |

## Inconnus (23)

| DID | Octets | Remarques |
|---|---|---|
| 920E | 2 |  |
| 921F | 1 |  |
| 9231 | 1 |  |
| 9232 | 1 | tout à zéro au scan à l'arrêt |
| 9233 | 1 | tout à zéro au scan à l'arrêt |
| 9234 | 1 |  |
| 9236 | 2 | tout à zéro au scan à l'arrêt |
| 9237 | 2 |  |
| 9238 | 2 |  |
| 925F | 1 | tout à zéro au scan à l'arrêt |
| 9283 | 4 |  |
| EF10 | 1 | tout à zéro au scan à l'arrêt |
| EF11 | 1 | tout à zéro au scan à l'arrêt |
| EF12 | 1 | tout à zéro au scan à l'arrêt |
| EF13 | 1 | tout à zéro au scan à l'arrêt |
| EF15 | 1 | tout à zéro au scan à l'arrêt |
| EF16 | 6 | tout à 0xFF |
| EF17 | 6 | tout à 0xFF |
| EF18 | 6 | tout à 0xFF |
| EF19 | 6 | tout à 0xFF |
| EF20 | 6 |  |
| F062 | 1 | tout à 0xFF |
| F112 | 10 | table ou structure |
