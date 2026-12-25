# ECU 0xDC : Seconde entité BMS, isolement (LBC2)

Requête `18DADCF1`, réponse `18DAF1DC`, service UDS `22`. Nom réseau (`F011`) : `RE2CADBMS3`.

93 DIDs répondent : 53 identifiés, 15 probables, 25 inconnus. Preuve des deux premiers : 4 mesurés, 62 connus par une source ou une norme seule, 2 hypothèses.

Généré depuis [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) par `tools/build_sheets.py`. Ne pas modifier à la main. Aucune valeur relevée sur la voiture n'est publiée : la colonne *Exemple* contient des valeurs brutes inventées, qui illustrent seulement la formule.

Version anglaise : [ecu-dc-bms2.md](../../en/pids/ecu-dc-bms2.md)

## Identifiés (53)

| DID | Octets | Indice | Preuve | Signification | Décodage | Exemple | Remarques |
|---|---|---|---|---|---|---|---|
| 9007 | 2 | 5/5 | mesuré | Maximum cell voltage (Wxx_avg_high_voltage) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; à un ou deux pas de DADB 229007 batterie pleine, et lecture compatible dans le balayage complet, à mi-charge ; deux sondages seulement |
| 9009 | 2 | 5/5 | mesuré | Minimum cell voltage (Wxx_avg_low_voltage) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; à un ou deux pas de DADB 229009 batterie pleine, et lecture compatible dans le balayage complet, à mi-charge ; deux sondages seulement |
| 9261 | 3 | 5/5 | mesuré | Temps absolu du véhicule (min) (CanZE : Abs time since first ignition) | raw [min] |  | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; même compteur que DADB 229261 : l'écart entre les deux lectures du balayage complet est le temps écoulé ; de nouveau égal dans un second sondage, plusieurs jours plus tard ; deux sondages seulement |
| F182 | 2 | 5/5 | source | applicationDataIdentification |  |  | DID normalisé ISO 14229 |
| F187 | 10 | 5/5 | source | vehicleManufacturerSparePartNumber (référence pièce) | 293A08154R |  | DID normalisé ISO 14229 |
| F188 | 10 | 5/5 | source | vehicleManufacturerECUSoftwareNumber | 293868428R |  | DID normalisé ISO 14229 |
| F18A | 10 | 5/5 | source | systemSupplierIdentifier (fournisseur) | E2CAD |  | DID normalisé ISO 14229 |
| F18C | 20 | 5/5 | source | ECUSerialNumber |  |  | DID normalisé ISO 14229 ; numéro de série : ne pas le publier |
| F191 | 10 | 5/5 | source | vehicleManufacturerECUHardwareNumber | 293A04450R |  | DID normalisé ISO 14229 |
| F194 | 10 | 5/5 | source | systemSupplierECUSoftwareNumber | CL01 |  | DID normalisé ISO 14229 |
| F195 | 32 | 5/5 | source | systemSupplierECUSoftwareVersionNumber | 9010 |  | DID normalisé ISO 14229 |
| F196 | 10 | 5/5 | source | exhaustRegulationOrTypeApprovalNumber | HMLGT8554R |  | DID normalisé ISO 14229 |
| F197 | 32 | 5/5 | source | systemNameOrEngineType |  |  | DID normalisé ISO 14229 |
| 9000 | 4 | 4/5 | source | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9008 | 1 | 4/5 | source | Number of Maximum Cell Voltage (Wxx_id_avg_high_voltage) | raw, compté à partir de 0 comme sur DADB 229008 : numéro de cellule = raw + 1 |  | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; même grandeur que DADB 229008, et lecture compatible dans le balayage complet ; source seule, non mesuré |
| 900A | 1 | 4/5 | source | Number of Minimum Cell Voltage (Wxx_id_avg_low_voltage) | raw, compté à partir de 0 comme sur DADB 22900A : numéro de cellule = raw + 1 |  | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; même grandeur que DADB 22900A, et lecture compatible dans le balayage complet ; source seule, non mesuré |
| 9013 | 2 | 4/5 | source | Minimum Temperature (Wxx_avg_low_temp) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; même grandeur que DADB 229013, et lecture compatible dans le balayage complet ; source seule, non mesuré |
| 9014 | 2 | 4/5 | source | Maximum Temperature (Wxx_avg_high_temp) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; même grandeur que DADB 229014, et lecture compatible dans le balayage complet ; source seule, non mesuré |
| 9015 | 2 | 4/5 | source | Isolation Impedance (Wxx_hv_isol_imped_rcy) | raw x 200 [Ohm] |  | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; plausible dans le balayage complet ; source seule, non mesuré |
| 9120 | 4 | 4/5 | source | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9129 | 2 | 4/5 | source | Slaves Failure Status (Wxx_slv_fail_nr).16 ; Slaves Failure Status (Wxx_slv_fail_nr).15 ; Slaves Failure Status (Wxx_slv_fail_nr).14 (+13 signaux) |  |  | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; même grandeur que DADB 229129, et lecture compatible dans le balayage complet ; source seule, non mesuré |
| 91A0 | 4 | 4/5 | source | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 91B8 | 2 | 4/5 | source | Board temperature (Wxx_raw_cpu_temp) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; source seule, non mesuré |
| 91BF | 2 | 4/5 | source | ADC 5V reference / P5VPREF_DIAG (Wxx_raw_5v_ref_diag) | raw x 0.00195312 [bits 4-15] [V] |  | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; l'échelle de la source donne une valeur loin des 5 V du nom : échelle non vérifiée ; source seule, non mesuré |
| 91E0 | 4 | 4/5 | source | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 91FA | 2 | 4/5 | source | Raw IRDD Um (Rm voltage)measurement (Wxx_raw_hv_iso_Um_mes) | raw x 0.001 [V] | 0x0F3C -> 3.9 V | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; varie entre deux lectures ; source seule, non mesuré |
| 91FB | 2 | 4/5 | source | IRDD Um (Rm voltage) Measurement (Wxx_hv_iso_Um_mes) | raw x 0.001 [V] | 0x0F3C -> 3.9 V | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; varie entre deux lectures ; source seule, non mesuré |
| 91FC | 2 | 4/5 | source | Low Voltage Supply (SUB CPU) (Wxx_raw_14v_mes) | raw x 0.000976563 [V] | 0x3600 -> 13.5 V | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; varie entre deux lectures ; même tension d'alimentation que DADB 229011, et lecture compatible dans le balayage complet ; source seule, non mesuré |
| 91FD | 1 | 4/5 | source | VBATP2_CMD - Bypass request (Wbx_lv_sply_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; source seule, non mesuré |
| 91FE | 1 | 4/5 | source | VBATP2_CMD - Bypass value (Wbx_lv_sply_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; source seule, non mesuré |
| 9200 | 4 | 4/5 | source | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9201 | 1 | 4/5 | source | S1_CMD - Bypass request (Wbx_hv_iso_switch_main_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; source seule, non mesuré |
| 9202 | 1 | 4/5 | source | S1_CMD - Bypass value (Wbx_hv_iso_switch_main_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; source seule, non mesuré |
| 9203 | 1 | 4/5 | source | S2_CMD - Bypass request (Wbx_hv_iso_switch_diag_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; source seule, non mesuré |
| 9204 | 1 | 4/5 | source | S2_CMD - Bypass value (Wbx_hv_iso_switch_diag_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; source seule, non mesuré |
| 9205 | 1 | 4/5 | source | P0VP_IRDD(0/60V)IRDD Bypass request (Wbx_hv_iso_supply_ctl_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; source seule, non mesuré |
| 9206 | 1 | 4/5 | source | P0VP_IRDD - 0 or 60V IRDD Bypass value (Wbx_hv_iso_supply_ctl_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; source seule, non mesuré |
| 9207 | 1 | 4/5 | source | P60VP_IRDD - PWM Bypass request (Wbx_hv_iso_supply_ena_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; source seule, non mesuré |
| 9208 | 1 | 4/5 | source | P60VP_IRDD - PWM Bypass value (Wbx_hv_iso_supply_ena_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; source seule, non mesuré |
| 920A | 2 | 4/5 | source | IRDD_MEA (with P5VP_REF2 as ADC reference) | raw x 0.001 [V] | 0x0F3C -> 3.9 V | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; varie entre deux lectures ; source seule, non mesuré |
| 9220 | 4 | 4/5 | source | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9240 | 4 | 4/5 | source | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9259 | 1 | 4/5 | source | BMS mode | raw |  | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; source seule, non mesuré |
| 925A | 1 | 4/5 | source | Index of thermistor with maximal temperature value (Wxx_id_avg_high_temp) | raw, sans doute compté à partir de 0 |  | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; un de moins que DADB 229241 dans le balayage complet : sans doute compté à partir de 0 ; source seule, non mesuré |
| 925B | 1 | 4/5 | source | Index of thermistor with minimal temperature value (Wxx_id_avg_low_temp) | raw |  | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; départ du compte non établi ; source seule, non mesuré |
| 925C | 1 | 4/5 | source | Relay status | raw [bits 6-7] |  | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; même grandeur que DADB 22925C, et lecture compatible dans le balayage complet ; source seule, non mesuré |
| 925D | 2 | 4/5 | source | ASIC internal failure identifier(Wxx_assp1_tron_id).16 ; ASIC internal failure identifier(Wxx_assp1_tron_id).15 ; ASIC internal failure identifier(Wxx_assp1_tron_id).14 (+13 signaux) |  |  | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; source seule, non mesuré |
| 925E | 2 | 4/5 | source | CPU2 reset context(Wxx_rst_chk_sum_id).15 ; CPU2 reset context(Wxx_rst_chk_sum_id).14 ; CPU2 reset context(Wxx_rst_chk_sum_id).13 (+13 signaux) |  |  | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; source seule, non mesuré |
| 9260 | 4 | 4/5 | source | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9262 | 4 | 4/5 | mesuré | Kilométrage véhicule (km) | (raw-0x80000000)/100 [km] |  | CanZE Zoe Ph2 (LBC2) « Vehicle distance totalizer » ; il faut retrancher 0x80000000 pour retrouver l'odomètre ; lu un peu au-dessus de DADB 22925F, du même écart dans le balayage complet et dans un second sondage, plusieurs jours et trajets plus tard, pour une raison non établie ; deux sondages seulement |
| 9280 | 4 | 4/5 | source | Masque des DIDs supportés (hérité, n'annonce pas exactement les DIDs qui répondent) |  |  | CanZE Zoe Ph2 |
| 9281 | 1 | 4/5 | source | Sleep condition force | raw [bits 7-7] |  | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; source seule, non mesuré |
| 9282 | 31 | 4/5 | source | PCB traceability.01 ; PCB traceability.02 ; PCB traceability.03 (+28 signaux) |  |  | CanZE Zoe Ph2 (LBC2), même famille de calculateur, longueur identique ; traçabilité de la carte électronique : ne jamais publier son contenu ; source seule, non mesuré |

## Probables (15)

| DID | Octets | Indice | Preuve | Signification | Décodage | Exemple | Remarques |
|---|---|---|---|---|---|---|---|
| F010 | 16 | 4/5 | source | Fingerprint (empreinte de programmation) |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) ; peut contenir une partie d'un numéro de série : ne pas publier son contenu |
| F011 | 10 | 4/5 | source | IndexSrvData (nom de la base diag du calculateur) | RE2CADBMS3 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F012 | 10 | 4/5 | source | Numéro de logiciel constructeur (Ref C) | 293868428R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A0 | 1 | 4/5 | source | diagnosticVersion (version de diagnostic) | 06 |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A1 | 10 | 4/5 | source | Référence pièce (variante Nissan) | 293A08154R |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F1A2 | 10 | 4/5 | source | Référence du fichier de configuration |  |  | DID d'identification commun aux calculateurs Renault (nom CanZE Zoe Ph2) |
| F000 | 4 | 3/5 | source | DIDs supported in range [$F001 - $F020] |  |  | même DID nommé dans CanZE (EVC-HCM-VCM) |
| F0A0 | 2 | 3/5 | source | FOTA Status |  |  | même DID nommé dans CanZE (LBC2) |
| F0A5 | 1 | 3/5 | source | FOTA cancel counter |  |  | même DID nommé dans CanZE (LBC2) |
| F100 | 4 | 3/5 | source | DIDs supported in range [$F101 - $F120] |  |  | même DID nommé dans CanZE (LBC2) |
| F111 | 10 | 3/5 | source | VehicleManufacturerECUHardwareNumber_DAI |  |  | même DID nommé dans CanZE (ABS-VDC) |
| F120 | 4 | 3/5 | source | DIDs supported in range [$F121 - $F140] |  |  | même DID nommé dans CanZE (EVC-HCM-VCM) |
| F121 | 20 | 3/5 | source | VehicleManufacturerECUSoftwareNumber_DAI |  |  | même DID nommé dans CanZE (ABS-VDC) |
| 9209 | 2 | 2/5 | hypothèse | Spare SCPU ANA input (Hot Spot Temp) (Wxx_raw_hspt_temp) |  |  | CanZE Zoe Ph2 (LBC2) ; la source décrit 1 octet, la réponse en compte 2 : seul le nom est repris |
| 920B | 4 | 1/5 | hypothèse | Énergie nominale du pack (Wh) ? | raw [Wh] ? |  | sa valeur est l'énergie nominale du pack de 52 kWh en wattheures ; une seule lecture, aucune source |

## Inconnus (25)

| DID | Octets | Remarques |
|---|---|---|
| 920E | 2 | jamais suivi en direct |
| 921F | 1 | jamais suivi en direct |
| 9231 | 1 | jamais suivi en direct |
| 9232 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 9233 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 9234 | 1 | jamais suivi en direct |
| 9236 | 2 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 9237 | 2 | jamais suivi en direct |
| 9238 | 2 | jamais suivi en direct |
| 925F | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| 9283 | 4 | jamais suivi en direct |
| EF10 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| EF11 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| EF12 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| EF13 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| EF15 | 1 | tout à zéro au scan à l'arrêt ; jamais suivi en direct |
| EF16 | 6 | tout à 0xFF ; jamais suivi en direct |
| EF17 | 6 | tout à 0xFF ; jamais suivi en direct |
| EF18 | 6 | tout à 0xFF ; jamais suivi en direct |
| EF19 | 6 | tout à 0xFF ; jamais suivi en direct |
| EF20 | 6 | jamais suivi en direct |
| F062 | 1 | tout à 0xFF ; jamais suivi en direct |
| F112 | 10 | table ou structure ; jamais suivi en direct |
| FD00 | 256 | bloc opaque de 256 octets (clé, signature ou certificat ?) : privé par défaut ; CanZE décrit sous ce numéro un « Supplier reserved » de 2 octets pour la Zoe |
| FD01 | 256 | bloc opaque de 256 octets (clé, signature ou certificat ?) : privé par défaut ; CanZE décrit sous ce numéro un « Supplier reserved » de 2 octets pour la Zoe |
