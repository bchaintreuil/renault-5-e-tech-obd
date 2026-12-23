# ECU 0xDB: Traction battery BMS (LBC)

Request `18DADBF1`, response `18DAF1DB`, UDS service `22`. Network name (`F011`): `RE2CADBMS3`.

428 DIDs answer: 307 identified, 32 probable, 89 unknown.

Generated from [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) by `tools/build_sheets.py`. Do not edit by hand. No value read on the car is published: the *Example* column holds made-up raw values that only illustrate the formula.

French version: [ecu-db-bms.md](../../fr/pids/ecu-db-bms.md)

## Identified (307)

| DID | Bytes | Confidence | Meaning | Decoding | Example | Evidence and remarks |
|---|---|---|---|---|---|---|
| 9001 | 2 | 5/5 | Real state of charge of the pack, BSOC (%) (CanZE: Battery SOC(Zxx_bsoc_avg) ; Real State of Charge) | (raw - 300) x 0.01 [%] | 0x14B4 -> 50 % | OBDb Renault-R-5-E-Tech, OBDb Renault-Captur, Renault-Scenic, CanZE Zoe Ph2 ; the offset of 300 is confirmed by the supervisor, which publishes the same value (DADA 223011), in five logs ; stays between its bounds 2291B9 and 2291BA ; neither the user state of charge (229002) nor the one of the dashboard ; not read at a high state of charge |
| 9002 | 2 | 5/5 | User state of charge, USOC (%) (CanZE: Battery USOC(Wxx_usoc_avg)) | raw x 0.01 [%] | 0x1388 -> 50 % | OBDb Renault-R-5-E-Tech, OBDb Renault-Captur, Renault-Scenic, CanZE Zoe Ph2 ; truncated by the Mode 01 PID $5B (22F45B), rounded by the supervisor (DADA 2201B9) ; not the percentage of the dashboard: displayed charge = (this value - 2.9) / 0.95, rounded, verified down to about 10 % displayed ; so the car keeps a margin of about 3 points at the bottom and 2 at the top |
| 9005 | 2 | 5/5 | Pack voltage (V) (CanZE: Pack Voltage) | raw/10 [V] | 0x0E10 -> 360 V | CanZE Zoe Ph2, OBDb Renault-Scenic ; equals the sum of the 92 cell voltages (229006) within about 0.01 % ; the name 'open circuit voltage' and the /100 scale of the original OBDb signalset do not hold |
| 9006 | 4 | 5/5 | Sum of the cell voltages (V) (CanZE: Sum of all Cell Voltage) | raw/1024 [V] | 0x0005A000 -> 360 V | CanZE Zoe Ph2, OBDb Nissan-Ariya ; equals the sum of the 92 cells read in the same cycle within about 0.01 % ; the /69632 scale of the original OBDb signalset (average of 68 cells) does not fit a pack of 92 cells |
| 9007 | 2 | 5/5 | Highest cell voltage (V) (CanZE: Maximum Cell Voltage(Wxx_cell_v_max)) | raw/1024 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, CanZE Zoe Ph2 ; equals the maximum of the 92 cells read in the same cycle, within one step |
| 9008 | 1 | 5/5 | Rank of the cell with the highest voltage (CanZE: Number of Maximum Cell Voltage(Wxx_cell_v_max_nr)) | raw, counted from 0: cell number = raw + 1 |  | OBDb Renault-R-5-E-Tech, CanZE Zoe Ph2 ; checked against the 92 cells read in the same cycle |
| 9009 | 2 | 5/5 | Lowest cell voltage (V) (CanZE: Minimum Cell Voltage(Wxx_cell_v_min)) | raw/1024 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, CanZE Zoe Ph2 ; follows the minimum of the 92 cells read in the same cycle, a few steps above it (the cells are read over several seconds) |
| 900A | 1 | 5/5 | Rank of the cell with the lowest voltage (CanZE: Number of Minimum Cell Voltage(Wxx_cell_v_min_nr)) | raw, counted from 0: cell number = raw + 1 |  | OBDb Renault-R-5-E-Tech, CanZE Zoe Ph2 ; weak check: a single value seen, 0, which rules out a count starting at 1 |
| 900D | 4 | 5/5 | Pack current, CAN value (A) (CanZE: Instant Current of Battery(Wxx_bat_i_10ms_out)) | (raw - 48000) x 0.025 [A], positive when charging | 0x0000BD10 -> 10 A | CanZE Zoe Ph2 ; same quantity as 229284, opposite sign, at steady current in both charge types ; not settled while driving, where the current changes faster than the readings |
| 9011 | 2 | 5/5 | 12 V supply voltage seen by the BMS (V) (CanZE: Low Voltage Supply(Wxx_raw_14v_mes)) | raw/1024 [V] | 0x3600 -> 13.5 V | OBDb Renault-R-5-E-Tech, CanZE Zoe Ph2 ; follows the 12 V voltage of the supervisor (DADA 220129) in both charge types ; the /1024 scale comes from the source: the measurement alone does not quite rule out /1000 |
| 9012 | 2 | 5/5 | Average battery temperature (°C) (CanZE: Average Temperature(Wxx_temp_avg)) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; average of the 12 probes 229131 to 22913C, within one step |
| 9013 | 2 | 5/5 | Lowest battery temperature (°C) (CanZE: Minimum Temperature(Wxx_temp_min)) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Renault-Captur, CanZE Zoe Ph2 ; minimum of the 12 probes 229131 to 22913C |
| 9014 | 2 | 5/5 | Highest battery temperature (°C) (CanZE: Maximum Temperature(Wxx_temp_max)) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, CanZE Zoe Ph2 ; maximum of the 12 probes 229131 to 22913C |
| 9018 | 2 | 5/5 | Maximum charging power accepted by the battery, after restriction (kW) (CanZE: Maximum Charge Power(Wxx_chg_pw)) | raw x 0.01 [kW] | 0x1388 -> 50 kW | OBDb Renault-Captur, CanZE Zoe Ph2 ; in DC fast charge the actual power settles on it once steady, and exceeds it at times by a few kilowatts in the first minutes: not a ceiling that is never crossed ; nothing concluded in AC charge or while driving, where it is never approached |
| 9021 | 2 | 5/5 | Battery cell voltage no. 1 (CanZE: Cell 1 Voltage(Wtx_cell_v[0]) ; Cell 01 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9022 | 2 | 5/5 | Battery cell voltage no. 2 (CanZE: Cell 2 Voltage(Wtx_cell_v[1]) ; Cell 02 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9023 | 2 | 5/5 | Battery cell voltage no. 3 (CanZE: Cell 3 Voltage(Wtx_cell_v[2]) ; Cell 03 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9024 | 2 | 5/5 | Battery cell voltage no. 4 (CanZE: Cell 4 Voltage(Wtx_cell_v[3]) ; Cell 04 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9025 | 2 | 5/5 | Battery cell voltage no. 5 (CanZE: Cell 5 Voltage(Wtx_cell_v[4]) ; Cell 05 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9026 | 2 | 5/5 | Battery cell voltage no. 6 (CanZE: Cell 6 Voltage(Wtx_cell_v[5]) ; Cell 06 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9027 | 2 | 5/5 | Battery cell voltage no. 7 (CanZE: Cell 7 Voltage(Wtx_cell_v[6]) ; Cell 07 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9028 | 2 | 5/5 | Battery cell voltage no. 8 (CanZE: Cell 8 Voltage(Wtx_cell_v[7]) ; Cell 08 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9029 | 2 | 5/5 | Battery cell voltage no. 9 (CanZE: Cell 9 Voltage(Wtx_cell_v[8]) ; Cell 09 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 902A | 2 | 5/5 | Battery cell voltage no. 10 (CanZE: Cell 10 Voltage(Wtx_cell_v[9]) ; Cell 10 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 902B | 2 | 5/5 | Battery cell voltage no. 11 (CanZE: Cell 11 Voltage(Wtx_cell_v[10]) ; Cell 11 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 902C | 2 | 5/5 | Battery cell voltage no. 12 (CanZE: Cell 12 Voltage(Wtx_cell_v[11]) ; Cell 12 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 902D | 2 | 5/5 | Battery cell voltage no. 13 (CanZE: Cell 13 Voltage(Wtx_cell_v[12]) ; Cell 13 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 902E | 2 | 5/5 | Battery cell voltage no. 14 (CanZE: Cell 14 Voltage(Wtx_cell_v[13]) ; Cell 14 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 902F | 2 | 5/5 | Battery cell voltage no. 15 (CanZE: Cell 15 Voltage(Wtx_cell_v[14]) ; Cell 15 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9030 | 2 | 5/5 | Battery cell voltage no. 16 (CanZE: Cell 16 Voltage(Wtx_cell_v[15]) ; Cell 16 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9031 | 2 | 5/5 | Battery cell voltage no. 17 (CanZE: Cell 17 Voltage(Wtx_cell_v[16]) ; Cell 17 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9032 | 2 | 5/5 | Battery cell voltage no. 18 (CanZE: Cell 18 Voltage(Wtx_cell_v[17]) ; Cell 18 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9033 | 2 | 5/5 | Battery cell voltage no. 19 (CanZE: Cell 19 Voltage(Wtx_cell_v[18]) ; Cell 19 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9034 | 2 | 5/5 | Battery cell voltage no. 20 (CanZE: Cell 20 Voltage(Wtx_cell_v[19]) ; Cell 20 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9035 | 2 | 5/5 | Battery cell voltage no. 21 (CanZE: Cell 21 Voltage(Wtx_cell_v[20]) ; Cell 21 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9036 | 2 | 5/5 | Battery cell voltage no. 22 (CanZE: Cell 22 Voltage(Wtx_cell_v[21]) ; Cell 22 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9037 | 2 | 5/5 | Battery cell voltage no. 23 (CanZE: Cell 23 Voltage(Wtx_cell_v[22]) ; Cell 23 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9038 | 2 | 5/5 | Battery cell voltage no. 24 (CanZE: Cell 24 Voltage(Wtx_cell_v[23]) ; Cell 24 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9039 | 2 | 5/5 | Battery cell voltage no. 25 (CanZE: Cell 25 Voltage(Wtx_cell_v[24]) ; Cell 25 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 903A | 2 | 5/5 | Battery cell voltage no. 26 (CanZE: Cell 26 Voltage(Wtx_cell_v[25]) ; Cell 26 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 903B | 2 | 5/5 | Battery cell voltage no. 27 (CanZE: Cell 27 Voltage(Wtx_cell_v[26]) ; Cell 27 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 903C | 2 | 5/5 | Battery cell voltage no. 28 (CanZE: Cell 28 Voltage(Wtx_cell_v[27]) ; Cell 28 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 903D | 2 | 5/5 | Battery cell voltage no. 29 (CanZE: Cell 29 Voltage(Wtx_cell_v[28]) ; Cell 29 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 903E | 2 | 5/5 | Battery cell voltage no. 30 (CanZE: Cell 30 Voltage(Wtx_cell_v[29]) ; Cell 30 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 903F | 2 | 5/5 | Battery cell voltage no. 31 (CanZE: Cell 31 Voltage(Wtx_cell_v[30]) ; Cell 31 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9041 | 2 | 5/5 | Battery cell voltage no. 32 (CanZE: Cell 32 Voltage(Wtx_cell_v[31]) ; Cell 32 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9042 | 2 | 5/5 | Battery cell voltage no. 33 (CanZE: Cell 33 Voltage(Wtx_cell_v[32]) ; Cell 33 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9043 | 2 | 5/5 | Battery cell voltage no. 34 (CanZE: Cell 34 Voltage(Wtx_cell_v[33]) ; Cell 34 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9044 | 2 | 5/5 | Battery cell voltage no. 35 (CanZE: Cell 35 Voltage(Wtx_cell_v[34]) ; Cell 35 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9045 | 2 | 5/5 | Battery cell voltage no. 36 (CanZE: Cell 36 Voltage(Wtx_cell_v[35]) ; Cell 36 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9046 | 2 | 5/5 | Battery cell voltage no. 37 (CanZE: Cell 37 Voltage(Wtx_cell_v[36]) ; Cell 37 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9047 | 2 | 5/5 | Battery cell voltage no. 38 (CanZE: Cell 38 Voltage(Wtx_cell_v[37]) ; Cell 38 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9048 | 2 | 5/5 | Battery cell voltage no. 39 (CanZE: Cell 39 Voltage(Wtx_cell_v[38]) ; Cell 39 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9049 | 2 | 5/5 | Battery cell voltage no. 40 (CanZE: Cell 40 Voltage(Wtx_cell_v[39]) ; Cell 40 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 904A | 2 | 5/5 | Battery cell voltage no. 41 (CanZE: Cell 41 Voltage(Wtx_cell_v[40]) ; Cell 41 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 904B | 2 | 5/5 | Battery cell voltage no. 42 (CanZE: Cell 42 Voltage(Wtx_cell_v[41]) ; Cell 42 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 904C | 2 | 5/5 | Battery cell voltage no. 43 (CanZE: Cell 43 Voltage(Wtx_cell_v[42]) ; Cell 43 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 904D | 2 | 5/5 | Battery cell voltage no. 44 (CanZE: Cell 44 Voltage(Wtx_cell_v[43]) ; Cell 44 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 904E | 2 | 5/5 | Battery cell voltage no. 45 (CanZE: Cell 45 Voltage(Wtx_cell_v[44]) ; Cell 45 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 904F | 2 | 5/5 | Battery cell voltage no. 46 (CanZE: Cell 46 Voltage(Wtx_cell_v[45]) ; Cell 46 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9050 | 2 | 5/5 | Battery cell voltage no. 47 (CanZE: Cell 47 Voltage(Wtx_cell_v[46]) ; Cell 47 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9051 | 2 | 5/5 | Battery cell voltage no. 48 (CanZE: Cell 48 Voltage(Wtx_cell_v[47]) ; Cell 48 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9052 | 2 | 5/5 | Battery cell voltage no. 49 (CanZE: Cell 49 Voltage(Wtx_cell_v[48]) ; Cell 49 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9053 | 2 | 5/5 | Battery cell voltage no. 50 (CanZE: Cell 50 Voltage(Wtx_cell_v[49]) ; Cell 50 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9054 | 2 | 5/5 | Battery cell voltage no. 51 (CanZE: Cell 51 Voltage(Wtx_cell_v[50]) ; Cell 51 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9055 | 2 | 5/5 | Battery cell voltage no. 52 (CanZE: Cell 52 Voltage(Wtx_cell_v[51]) ; Cell 52 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9056 | 2 | 5/5 | Battery cell voltage no. 53 (CanZE: Cell 53 Voltage(Wtx_cell_v[52]) ; Cell 53 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9057 | 2 | 5/5 | Battery cell voltage no. 54 (CanZE: Cell 54 Voltage(Wtx_cell_v[53]) ; Cell 54 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9058 | 2 | 5/5 | Battery cell voltage no. 55 (CanZE: Cell 55 Voltage(Wtx_cell_v[54]) ; Cell 55 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9059 | 2 | 5/5 | Battery cell voltage no. 56 (CanZE: Cell 56 Voltage(Wtx_cell_v[55]) ; Cell 56 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 905A | 2 | 5/5 | Battery cell voltage no. 57 (CanZE: Cell 57 Voltage(Wtx_cell_v[56]) ; Cell 57 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 905B | 2 | 5/5 | Battery cell voltage no. 58 (CanZE: Cell 58 Voltage(Wtx_cell_v[57]) ; Cell 58 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 905C | 2 | 5/5 | Battery cell voltage no. 59 (CanZE: Cell 59 Voltage(Wtx_cell_v[58]) ; Cell 59 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 905D | 2 | 5/5 | Battery cell voltage no. 60 (CanZE: Cell 60 Voltage(Wtx_cell_v[59]) ; Cell 60 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 905E | 2 | 5/5 | Battery cell voltage no. 61 (CanZE: Cell 61 Voltage(Wtx_cell_v[60]) ; Cell 61 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 905F | 2 | 5/5 | Battery cell voltage no. 62 (CanZE: Cell 62 Voltage(Wtx_cell_v[61]) ; Cell 62 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9061 | 2 | 5/5 | Battery cell voltage no. 63 (CanZE: Cell 63 Voltage(Wtx_cell_v[62]) ; Cell 63 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9062 | 2 | 5/5 | Battery cell voltage no. 64 (CanZE: Cell 64 Voltage(Wtx_cell_v[63]) ; Cell 64 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9063 | 2 | 5/5 | Battery cell voltage no. 65 (CanZE: Cell 65 Voltage(Wtx_cell_v[64]) ; Cell 65 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9064 | 2 | 5/5 | Battery cell voltage no. 66 (CanZE: Cell 66 Voltage(Wtx_cell_v[65]) ; Cell 66 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9065 | 2 | 5/5 | Battery cell voltage no. 67 (CanZE: Cell 67 Voltage(Wtx_cell_v[66]) ; Cell 67 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9066 | 2 | 5/5 | Battery cell voltage no. 68 (CanZE: Cell 68 Voltage(Wtx_cell_v[67]) ; Cell 68 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9067 | 2 | 5/5 | Battery cell voltage no. 69 (CanZE: Cell 69 Voltage(Wtx_cell_v[68]) ; Cell 69 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9068 | 2 | 5/5 | Battery cell voltage no. 70 (CanZE: Cell 70 Voltage(Wtx_cell_v[69]) ; Cell 70 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9069 | 2 | 5/5 | Battery cell voltage no. 71 (CanZE: Cell 71 Voltage(Wtx_cell_v[70]) ; Cell 71 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 906A | 2 | 5/5 | Battery cell voltage no. 72 (CanZE: Cell 72 Voltage(Wtx_cell_v[71]) ; Cell 72 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 906B | 2 | 5/5 | Battery cell voltage no. 73 (CanZE: Cell 73 Voltage(Wtx_cell_v[72]) ; Cell 73 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 906C | 2 | 5/5 | Battery cell voltage no. 74 (CanZE: Cell 74 Voltage(Wtx_cell_v[73]) ; Cell 74 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 906D | 2 | 5/5 | Battery cell voltage no. 75 (CanZE: Cell 75 Voltage(Wtx_cell_v[74]) ; Cell 75 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 906E | 2 | 5/5 | Battery cell voltage no. 76 (CanZE: Cell 76 Voltage(Wtx_cell_v[75]) ; Cell 76 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 906F | 2 | 5/5 | Battery cell voltage no. 77 (CanZE: Cell 77 Voltage(Wtx_cell_v[76]) ; Cell 77 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9070 | 2 | 5/5 | Battery cell voltage no. 78 (CanZE: Cell 78 Voltage(Wtx_cell_v[77]) ; Cell 78 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9071 | 2 | 5/5 | Battery cell voltage no. 79 (CanZE: Cell 79 Voltage(Wtx_cell_v[78]) ; Cell 79 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9072 | 2 | 5/5 | Battery cell voltage no. 80 (CanZE: Cell 80 Voltage(Wtx_cell_v[79]) ; Cell 80 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9073 | 2 | 5/5 | Battery cell voltage no. 81 (CanZE: Cell 81 Voltage(Wtx_cell_v[80]) ; Cell 81 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9074 | 2 | 5/5 | Battery cell voltage no. 82 (CanZE: Cell 82 Voltage(Wtx_cell_v[81]) ; Cell 82 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9075 | 2 | 5/5 | Battery cell voltage no. 83 (CanZE: Cell 83 Voltage(Wtx_cell_v[82]) ; Cell 83 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9076 | 2 | 5/5 | Battery cell voltage no. 84 (CanZE: Cell 84 Voltage(Wtx_cell_v[83]) ; Cell 84 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9077 | 2 | 5/5 | Battery cell voltage no. 85 (CanZE: Cell 85 Voltage(Wtx_cell_v[84]) ; Cell 85 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9078 | 2 | 5/5 | Battery cell voltage no. 86 (CanZE: Cell 86 Voltage(Wtx_cell_v[85]) ; Cell 86 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 9079 | 2 | 5/5 | Battery cell voltage no. 87 (CanZE: Cell 87 Voltage(Wtx_cell_v[86]) ; Cell 87 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 907A | 2 | 5/5 | Battery cell voltage no. 88 (CanZE: Cell 88 Voltage(Wtx_cell_v[87]) ; Cell 88 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 907B | 2 | 5/5 | Battery cell voltage no. 89 (CanZE: Cell 89 Voltage(Wtx_cell_v[88]) ; Cell 89 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 907C | 2 | 5/5 | Battery cell voltage no. 90 (CanZE: Cell 90 Voltage(Wtx_cell_v[89]) ; Cell 90 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 907D | 2 | 5/5 | Battery cell voltage no. 91 (CanZE: Cell 91 Voltage(Wtx_cell_v[90]) ; Cell 91 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 907E | 2 | 5/5 | Battery cell voltage no. 92 (CanZE: Cell 92 Voltage(Wtx_cell_v[91]) ; Cell 92 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in a repeated survey at standstill, the 92 cells add up to the pack voltage (229006) and their extremes equal 229007 and 229009 |
| 907F | 2 | 5/5 | Unused cell slot no. 93 (CanZE: Cell 93 Voltage(Wtx_cell_v[92]) ; Cell 93 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; zero in every read of a repeated survey: the pack has 92 cells |
| 9081 | 2 | 5/5 | Unused cell slot no. 94 (CanZE: Cell 94 Voltage(Wtx_cell_v[93]) ; Cell 94 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; zero in every read of a repeated survey: the pack has 92 cells |
| 9082 | 2 | 5/5 | Unused cell slot no. 95 (CanZE: Cell 95 Voltage(Wtx_cell_v[94]) ; Cell 95 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; zero in every read of a repeated survey: the pack has 92 cells |
| 9083 | 2 | 5/5 | Unused cell slot no. 96 (CanZE: Cell 96 Voltage(Wtx_cell_v[95]) ; Cell 96 V) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; zero in every read of a repeated survey: the pack has 92 cells |
| 9131 | 2 | 5/5 | Module temperature number 1 (CanZE: Temperature sensor n°1 value.(Wtx_temp[0]) ; Cell 1 Temperature) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in two charge logs, the mean of the 12 probes equals 229012, the lowest 229013 and the highest 229014 |
| 9132 | 2 | 5/5 | Module temperature number 2 (CanZE: Temperature sensor n°2 value.(Wtx_temp[1]) ; Cell 2 Temperature) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in two charge logs, the mean of the 12 probes equals 229012, the lowest 229013 and the highest 229014 |
| 9133 | 2 | 5/5 | Module temperature number 3 (CanZE: Temperature sensor n°3 value.(Wtx_temp[2]) ; Cell 3 Temperature) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in two charge logs, the mean of the 12 probes equals 229012, the lowest 229013 and the highest 229014 |
| 9134 | 2 | 5/5 | Module temperature number 4 (CanZE: Temperature sensor n°4 value.(Wtx_temp[3]) ; Cell 4 Temperature) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in two charge logs, the mean of the 12 probes equals 229012, the lowest 229013 and the highest 229014 |
| 9135 | 2 | 5/5 | Module temperature number 5 (CanZE: Temperature sensor n°5 value.(Wtx_temp[4]) ; Cell 5 Temperature) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in two charge logs, the mean of the 12 probes equals 229012, the lowest 229013 and the highest 229014 |
| 9136 | 2 | 5/5 | Module temperature number 6 (CanZE: Temperature sensor n°6 value.(Wtx_temp[5]) ; Cell 6 Temperature) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in two charge logs, the mean of the 12 probes equals 229012, the lowest 229013 and the highest 229014 |
| 9137 | 2 | 5/5 | Module temperature number 7 (CanZE: Temperature sensor n°7 value.(Wtx_temp[6]) ; Cell 7 Temperature) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in two charge logs, the mean of the 12 probes equals 229012, the lowest 229013 and the highest 229014 |
| 9138 | 2 | 5/5 | Module temperature number 8 (CanZE: Temperature sensor n°8 value.(Wtx_temp[7]) ; Cell 8 Temperature) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in two charge logs, the mean of the 12 probes equals 229012, the lowest 229013 and the highest 229014 |
| 9139 | 2 | 5/5 | Module temperature number 9 (CanZE: Temperature sensor n°9 value(Wtx_temp[8]) ; Cell 9 Temperature) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in two charge logs, the mean of the 12 probes equals 229012, the lowest 229013 and the highest 229014 |
| 913A | 2 | 5/5 | Module temperature number 10 (CanZE: Temperature sensor n°10 value[Wtx_temp[9]] ; Cell 10 Temperature) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in two charge logs, the mean of the 12 probes equals 229012, the lowest 229013 and the highest 229014 |
| 913B | 2 | 5/5 | Module temperature number 11 (CanZE: Temperature sensor n°11 value[Wtx_temp[10]] ; Cell 11 Temperature) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in two charge logs, the mean of the 12 probes equals 229012, the lowest 229013 and the highest 229014 |
| 913C | 2 | 5/5 | Module temperature number 12 (CanZE: Temperature sensor n°12 value[Wtx_temp[11]] ; Cell 12 Temperature) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; in two charge logs, the mean of the 12 probes equals 229012, the lowest 229013 and the highest 229014 |
| 91B9 | 2 | 5/5 | Lower bound of the real state of charge (%) (CanZE: Battery SOC min(Zxx_bsoc_min)) | (raw - 300) x 0.01 [%] | 0x14B4 -> 50 % | CanZE Zoe Ph2 ; 229001 never goes below it ; same scale and offset ; what it stands for (the lowest cell?) is not established |
| 91BA | 2 | 5/5 | Upper bound of the real state of charge (%) (CanZE: Battery SOC max(Zxx_bsoc_max)) | (raw - 300) x 0.01 [%] | 0x14B4 -> 50 % | CanZE Zoe Ph2 ; 229001 never goes above it ; same scale and offset ; what it stands for (the highest cell?) is not established |
| 91C6 | 2 | 5/5 | Internal resistance of the pack, charge direction (mOhm) (CanZE: DC resistance(Wxx_dcr_chg)) | raw x 0.25 [mOhm] |  | CanZE Zoe Ph2 ; falls as the battery warms up, and has the order of magnitude of the voltage drop divided by the current step ; the scale comes from the source, the measurement holds it within about 30 % ; the direction comes from the source alone |
| 91C7 | 2 | 5/5 | Internal resistance of the pack, discharge direction (mOhm) (CanZE: DC resistance(Wxx_dcr_dchg)) | raw x 0.25 [mOhm] |  | CanZE Zoe Ph2 ; falls as the battery warms up, and has the order of magnitude of the voltage drop divided by the current step ; the scale comes from the source, the measurement holds it within about 30 % ; the direction comes from the source alone |
| 91C8 | 3 | 5/5 | Available energy (kWh) (CanZE: Available Energy(Wxx_avl_e)) | raw x 0.001 [kWh] | 0x00C350 -> 50 kWh | OBDb Renault-R-5-E-Tech, OBDb Renault-Captur, Renault-Scenic, CanZE Zoe Ph2 ; roughly proportional to the user state of charge 229002 and moves with the energy exchanged ; not a capacity, as some signalsets call it ; within 0.1 kWh of the battery energy level that the car reports to an Android Automotive app, in a DC fast charge and in an AC charge |
| 91CD | 2 | 5/5 | Temperature of the battery coolant, at the inlet according to the source (°C) (CanZE: Cooling temperature(Wxx_raw_temp_1)) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | OBDb Renault-R-5-E-Tech, CanZE Zoe Ph2 ; close to the average battery temperature at low current, well above then well below it during a DC fast charge ; its gap to the pack sets how fast the pack warms up or cools down: a fluid ; the place of the probe comes from the source alone |
| 9242 | 1 | 5/5 | Rank of the coldest temperature probe (CanZE: Index of thermistor with minimal temperature value(Wxx_temp_min_nr)) | raw, counted from 1 |  | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, CanZE Zoe Ph2 ; points to the coldest of the probes 229131 to 22913C in every cycle read |
| 9243 | 4 | 5/5 | Energy charged at the socket, total (kWh) (CanZE: Cumulated energy in charge (Zxx_kwh_chg)) | raw x 0.001 [kWh] |  | OBDb Renault-Captur, CanZE Zoe Ph2 ; counts the energy entering the battery during a charge, AC or DC: follows voltage times current integrated over time within 2 % ; the energy recovered while driving goes to 229247 ; its increase is about 98 % of the energy metered by the station in a DC fast charge, about 90 % of the energy metered by a portable charging unit in a single-phase AC charge |
| 9245 | 4 | 5/5 | Energy discharged, total (kWh) (CanZE: Cumulated energy in discharge:CD mode(Zxx_kwh_dch_cd)) | raw x 0.001 [kWh] |  | OBDb Renault-R-5-E-Tech, OBDb Renault-Scenic, CanZE Zoe Ph2 ; follows voltage times current integrated over time, within about 5 %, at standstill and in two drives |
| 9247 | 4 | 5/5 | Energy recovered while driving, total (kWh) (CanZE: Cumulated energy in regen : CD mode(Zxx_kwh_rgn_cd)) | raw x 0.001 [kWh] |  | OBDb Renault-Captur, CanZE Zoe Ph2 ; increases only while driving, never during a charge at the socket ; follows the integrated incoming energy within about 5 % on two drives |
| 925F | 4 | 5/5 | Vehicle odometer copied by the BMS (km) (CanZE: Distance Totalizer) | raw/100 [km] | 0x0012D644 -> 12345 km | CanZE Zoe Ph2, which reads it as signed ; equals the odometer of the supervisor (DADA 22F4A6) in four logs ; finer: steps of 10 m instead of 100 m |
| 9261 | 3 | 5/5 | Absolute time of the vehicle (min) (CanZE: Absolute Time of Vehicle saved) | raw [min] |  | OBDb Renault-R-5-E-Tech, CanZE Zoe Ph2 ; gains exactly one per minute |
| 9284 | 4 | 5/5 | Pack current (A) | -(int32)/1000 [A], positive when discharging | 0x00002710 -> -10 A | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya ; the raw value, in milliamperes, is positive when charging: CanZE and OBDb disagree on the sign ; sign and scale settled by the energy counters 229243, 229245 and 229247, while driving and in both charge types |
| 9286 | 4 | 5/5 | Pack current, second reading (A) | -(int32)/1000 [A], positive when discharging | 0x00002710 -> -10 A | same value as 229284 at steady current, in both charge types ; what separates them (filtering, sampling time) is not established |
| F182 | 2 | 5/5 | applicationDataIdentification |  |  | ISO 14229 standard DID |
| F187 | 10 | 5/5 | vehicleManufacturerSparePartNumber (part number) | 293A00375R |  | ISO 14229 standard DID |
| F188 | 10 | 5/5 | vehicleManufacturerECUSoftwareNumber | 293867558R |  | ISO 14229 standard DID |
| F18A | 10 | 5/5 | systemSupplierIdentifier (supplier) | e2cad |  | ISO 14229 standard DID |
| F18C | 20 | 5/5 | ECUSerialNumber |  |  | ISO 14229 standard DID |
| F191 | 10 | 5/5 | vehicleManufacturerECUHardwareNumber | 293A03395R |  | ISO 14229 standard DID |
| F194 | 10 | 5/5 | systemSupplierECUSoftwareNumber | CL01 |  | ISO 14229 standard DID |
| F195 | 32 | 5/5 | systemSupplierECUSoftwareVersionNumber | 9130 |  | ISO 14229 standard DID |
| F196 | 10 | 5/5 | exhaustRegulationOrTypeApprovalNumber | HMLGT8554R |  | ISO 14229 standard DID |
| F197 | 32 | 5/5 | systemNameOrEngineType |  |  | ISO 14229 standard DID |
| F45B | 1 | 5/5 | OBD PID $5B: remaining charge of the hybrid/EV battery pack (%) | raw/2.55 [%] |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; equal to the Mode 01 PID $5B, which only the BMS serves, in the logs ; truncated twice: whole part of (whole part of 229002) x 2.55, so its real resolution is one percent ; for a finer value, use 229002 |
| 9000 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9003 | 2 | 4/5 | State of health of the pack, SOH (%) (CanZE: Battery SOH(Zxx_sohe_avg)) | raw x 0.01 [%] | 0x1388 -> 50 % | OBDb Renault-R-5-E-Tech, OBDb Renault-Captur, Renault-Scenic, CanZE Zoe Ph2 ; constant in the logs, as expected over a few days ; source only, not measured |
| 900E | 2 | 4/5 | Maximum regeneration power accepted, after restriction (kW) (CanZE: Maximum Generated Power(Wxx_rgn_pw_lngtrm)) | raw x 0.01 [kW] | 0x1388 -> 50 kW | CanZE Zoe Ph2 ; moves in live logs, but the actual power never came close to it: nothing shows that it is a limit ; source only, not measured |
| 900F | 2 | 4/5 | Maximum discharge power available, after restriction (kW) (CanZE: Maximum Available Power(Wxx_dchg_pw_lngtrm)) | raw x 0.01 [kW] | 0x1388 -> 50 kW | CanZE Zoe Ph2 ; moves in live logs, but the actual power never came close to it: nothing shows that it is a limit ; source only, not measured |
| 9019 | 1 | 4/5 | End Of Charge flag(Wbx_chg_end) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; no charge up to 100 % in the logs ; source only, not measured |
| 901B | 25 | 4/5 | Battery Identification Number (BIN).25 ; Battery Identification Number (BIN).24 ; Battery Identification Number (BIN).23 (+22 signals) |  |  | CanZE Zoe Ph2 ; identifies the battery: never publish its content ; source only, not measured |
| 901C | 20 | 4/5 | Traceability Identification Number (TIN).19 ; Traceability Identification Number (TIN).18 ; Traceability Identification Number (TIN).17 (+16 signals) |  |  | CanZE Zoe Ph2 ; response longer than the reference ; identifies the battery: never publish its content ; source only, not measured |
| 901D | 8 | 4/5 | Functional Identification Number (FIN).01 ; Functional Identification Number (FIN).02 ; Functional Identification Number (FIN).03 (+5 signals) |  |  | CanZE Zoe Ph2 ; identifies the battery: never publish its content ; source only, not measured |
| 9020 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9040 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9060 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9080 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9120 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9130 | 2 | 4/5 | HV CAN current sensor supply voltage(Wxx_bat_i_can_sply_dg) | raw [V] | 0x0168 -> 360 V | CanZE Zoe Ph2 ; source only, not measured |
| 913D | 2 | 4/5 | Temperature sensor n°13 value[Wtx_temp[12]] | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | CanZE Zoe Ph2 ; source only, not measured |
| 913E | 2 | 4/5 | Temperature sensor n°14 value[Wtx_temp[13]] | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | CanZE Zoe Ph2 ; source only, not measured |
| 913F | 2 | 4/5 | Temperature sensor n°15 value[Wtx_temp[14]] | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | CanZE Zoe Ph2 ; source only, not measured |
| 9140 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9141 | 2 | 4/5 | Temperature sensor n°16 value[Wtx_temp[15]] | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | CanZE Zoe Ph2 ; source only, not measured |
| 9160 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9173 | 2 | 4/5 | Cooling temperature(raw voltage) T1_MEA(Wxx_raw_temp_1_v) | raw x 0.00195312 [bits 4-15] [V] |  | CanZE Zoe Ph2 ; changes between two reads ; moves by one step between the two reads of the scan ; source only, not measured |
| 9174 | 2 | 4/5 | Skin temperature(raw voltage) T2_MEA(Wxx_raw_temp_2_v) | raw x 0.00195312 [bits 4-15] [V] |  | CanZE Zoe Ph2 ; source only, not measured |
| 9175 | 1 | 4/5 | Temperature sensor n°1 raw AD voltage(Wtx_raw_temp_v[0]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source only, not measured |
| 9176 | 1 | 4/5 | Temperature sensor n°2 raw AD voltage(Wtx_raw_temp_v[1]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source only, not measured |
| 9177 | 1 | 4/5 | Temperature sensor n°3 raw AD voltage(Wtx_raw_temp_v[2]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source only, not measured |
| 9178 | 1 | 4/5 | Temperature sensor n°4 raw AD voltage(Wtx_raw_temp_v[3]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source only, not measured |
| 9179 | 1 | 4/5 | Temperature sensor n°5 raw AD voltage(Wtx_raw_temp_v[4]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source only, not measured |
| 917A | 1 | 4/5 | Temperature sensor n°6 raw AD voltage(Wtx_raw_temp_v[5]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source only, not measured |
| 917B | 1 | 4/5 | Temperature sensor n°7 raw AD voltage(Wtx_raw_temp_v[6]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source only, not measured |
| 917C | 1 | 4/5 | Temperature sensor n°8 raw AD voltage(Wtx_raw_temp_v[7]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source only, not measured |
| 917D | 1 | 4/5 | Temperature sensor n°9 raw AD voltage(Wtx_raw_temp_v[8]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source only, not measured |
| 917E | 1 | 4/5 | Temperature sensor n°10 raw AD voltage(Wtx_raw_temp_v[9]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source only, not measured |
| 917F | 1 | 4/5 | Temperature sensor n°11 raw AD voltage(Wtx_raw_temp_v[10]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source only, not measured |
| 9180 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9181 | 1 | 4/5 | Temperature sensor n°12 raw AD voltage(Wtx_raw_temp_v[11]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source only, not measured |
| 9182 | 1 | 4/5 | Temperature sensor n°13 raw AD voltage(Wtx_raw_temp_v[12]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source only, not measured |
| 9183 | 1 | 4/5 | Temperature sensor n°14 raw AD voltage(Wtx_raw_temp_v[13]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source only, not measured |
| 9184 | 1 | 4/5 | Temperature sensor n°15 raw AD voltage(Wtx_raw_temp_v[14]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source only, not measured |
| 9185 | 1 | 4/5 | Temperature sensor n°16 raw AD voltage(Wtx_raw_temp_v[15]) | raw x 0.0625 [V] | 0x3E -> 3.875 V | CanZE Zoe Ph2 ; source only, not measured |
| 91A0 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 91B7 | 2 | 4/5 | Temperature of the BMS board, processor (°C) (CanZE: Board temperature (Main CPU)(Wxx_raw_cpu_temp)) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | CanZE Zoe Ph2 ; moves in live logs within a plausible range ; source only, not measured |
| 91BC | 2 | 4/5 | Battery SOH (Available Power calculation)(Zxx_sohap) | raw x 0.1 [%] | 0x01F4 -> 50 % | CanZE Zoe Ph2 ; source only, not measured |
| 91BD | 2 | 4/5 | Battery SOH (Generated Power calculation)(Zxx_sohgp) | raw x 0.1 [%] | 0x01F4 -> 50 % | CanZE Zoe Ph2 ; source only, not measured |
| 91BE | 2 | 4/5 | ADC 5V reference / P5VPREF_DIAG (MAIN CPU)(Wxx_raw_5v_ref_diag) | raw x 0.00195312 [bits 4-15] [V] |  | CanZE Zoe Ph2 ; source only, not measured |
| 91C0 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 91C1 | 3 | 4/5 | Pack Time Life (since 1st power-up)(Wxx_abs_time_pack) | raw [min] |  | CanZE Zoe Ph2 ; source only, not measured |
| 91CA | 1 | 4/5 | Main relay control request(Wxx_chg_rly_ctl) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 91CB | 1 | 4/5 | Precharge relay control request(Wxx_pchg_rly_ctl) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 91D0 | 1 | 4/5 | Charge relay diag feedback (RELAY1_DIAG)(Wbx_chg_rly_ctl_dg) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 91D1 | 50 | 4/5 | Charge Deplating Driving history (T°Max/BSOC)(Ztx_drv_cd_mtrx).25 ; Charge Deplating Driving history (T°Max/BSOC)(Ztx_drv_cd_mtrx).24 ; Charge Deplating Driving history (T°Max/BSOC)(Ztx_drv_cd_mtrx).23 (+22 signals) |  |  | CanZE Zoe Ph2 ; usage history of the car: do not publish its content ; source only, not measured |
| 91D2 | 50 | 4/5 | Parking history (T°Max/BSOC)(Zxx_prk_mtrx).25 ; Parking history (T°Max/BSOC)(Zxx_prk_mtrx).24 ; Parking history (T°Max/BSOC)(Zxx_prk_mtrx).23 (+22 signals) |  |  | CanZE Zoe Ph2 ; usage history of the car: do not publish its content ; source only, not measured |
| 91DF | 1 | 4/5 | Precharge relay diag feedback (RELAY2_DIAG)(Wbx_rly_2_ctl_dg) | raw [bits 7-7] [%] |  | CanZE Zoe Ph2 ; source only, not measured |
| 91E0 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 91E5 | 1 | 4/5 | VBATP1_CMD - Bypass request(Wbx_lv_sply_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 91E6 | 1 | 4/5 | VBATP1_CMD - Bypass value(Wbx_lv_sply_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 91E7 | 1 | 4/5 | P12VP_CURR_CMD - Bypass request(Wbx_bat_i_can_sply_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 91E8 | 1 | 4/5 | P12VP_CURR_CMD - Bypass value(Wbx_bat_i_can_sply_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 91E9 | 1 | 4/5 | RELAY1_CMD - Bypass request(Wbx_chg_rly_ctl_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 91EA | 1 | 4/5 | RELAY1_CMD - Bypass value(Wbx_chg_rly_ctl_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 91EB | 1 | 4/5 | RELAY2_CMD - Bypass request(Wbx_pchg_rly_ctl_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 91EC | 1 | 4/5 | RELAY2_CMD - Bypass value(Wbx_pchg_rly_ctl_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 91ED | 1 | 4/5 | RELAY3_CMD - Bypass request(Wbx_rly_3_ctl_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 91EE | 1 | 4/5 | RELAY3_CMD - Bypass value(Wbx_rly_3_ctl_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 91F3 | 1 | 4/5 | Relay 3 diag feedback (RELAY3_DIAG)(Wbx_rly_3_ctl_dg) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 91F6 | 1 | 4/5 | Traction battery service plug interlock (CanZE: Interlock1 raw state(Wsx_raw_intlck1)) | raw [bits 5-7] |  | OBDb Renault-R-5-E-Tech, CanZE Zoe Ph2 ; source only, not measured |
| 91F7 | 1 | 4/5 | Traction battery interlock (CanZE: Interlock2 raw state(Wsx_raw_intlck2)) | raw [bits 5-7] |  | OBDb Renault-R-5-E-Tech, CanZE Zoe Ph2 ; source only, not measured |
| 91F8 | 1 | 4/5 | Interlock3 raw state(Wsx_raw_intlck3) | raw [bits 5-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 91F9 | 1 | 4/5 | Interlock4 raw state(Wsx_raw_intlck4) | raw [bits 5-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 91FF | 50 | 4/5 | Charge Sustaining Driving history (T°Max/BSOC)(Ztx_drv_cs_mtrx).25 ; Charge Sustaining Driving history (T°Max/BSOC)(Ztx_drv_cs_mtrx).24 ; Charge Sustaining Driving history (T°Max/BSOC)(Ztx_drv_cs_mtrx).23 (+22 signals) |  |  | CanZE Zoe Ph2 ; usage history of the car: do not publish its content ; source only, not measured |
| 9200 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9210 | 2 | 4/5 | Overall number of complete charge(Zxx_full_chg_ctr) ; Complete charge cycles | raw |  | OBDb Renault-Captur, CanZE Zoe Ph2 ; constant in the logs, whose charges all stopped before 100 % ; source only, not measured |
| 9215 | 2 | 4/5 | Counter of charges, partial ones according to the source (CanZE: Overall number of partial charge(Zxx_partial_chg_ctr)) | raw |  | CanZE Zoe Ph2 ; gains 1 at the end of each of the two charges followed, both stopped before 100 % ; but moves more often than the charge counter of the supervisor (DADA 2230D3): what it counts exactly is not established |
| 9217 | 1 | 4/5 | Relay 3 control (RELAY3_CMD)(Wbx_rly_3_ctl) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 9218 | 1 | 4/5 | Relay 4 control (RELAY4_CMD)(Wbx_rly_4_ctl) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 9219 | 1 | 4/5 | Relay 4 diag feedback (RELAY4_DG)(Wbx_rly_4_ctl_dg) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 921A | 1 | 4/5 | RELAY4_CMD - Bypass request(Wbx_rly_4_ctl_byp_req) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 921B | 1 | 4/5 | RELAY4_CMD - Bypass value(Wbx_rly_4_ctl_byp_val) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 921C | 2 | 4/5 | Skin temperature (T2_MEA)(Wxx_temp_2) | (raw - 640) x 0.0625 [°C] | 0x03C0 -> 20 °C | CanZE Zoe Ph2 ; constant at an implausible value: no probe, or a default value ; source only, not measured |
| 921D | 1 | 4/5 | CAN current sensor failure indicator(Wbx_raw_bat_i_CAN_fail) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 921E | 1 | 4/5 | CAN current sensor failure information(Wsx_raw_bat_i_CAN_errinf) | raw |  | CanZE Zoe Ph2 ; source only, not measured |
| 9220 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9221 | 2 | 4/5 | Bus bar voltage no. 1 (CanZE: Raw busbar voltage 0(Wtx_raw_busbar_v[0])) | int16 x 0.000976563 [V], signed | 0xFFC0 -> -0.0625 V | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; signed like 229224 ; source only, not measured |
| 9222 | 2 | 4/5 | Bus bar voltage no. 2 (CanZE: Raw busbar voltage 1(Wtx_raw_busbar_v[1])) | int16 x 0.000976563 [V], signed | 0xFFC0 -> -0.0625 V | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; signed like 229224 ; source only, not measured |
| 9223 | 2 | 4/5 | Bus bar voltage no. 3 (CanZE: Raw busbar voltage 2(Wtx_raw_busbar_v[2])) | int16 x 0.000976563 [V], signed | 0xFFC0 -> -0.0625 V | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; signed like 229224 ; source only, not measured |
| 9224 | 2 | 4/5 | Bus bar voltage no. 4 (CanZE: Raw busbar voltage 3(Wtx_raw_busbar_v[3])) | int16 x 0.000976563 [V], signed | 0xFFC0 -> -0.0625 V | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; changes between two reads ; signed: slightly negative readings at low current ; source only, not measured |
| 9225 | 2 | 4/5 | Bus bar voltage no. 5 (CanZE: Raw busbar voltage 4(Wtx_raw_busbar_v[4])) | int16 x 0.000976563 [V], signed | 0xFFC0 -> -0.0625 V | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; signed like 229224 ; source only, not measured |
| 9226 | 2 | 4/5 | Bus bar voltage no. 6 (CanZE: Raw busbar voltage 5(Wtx_raw_busbar_v[5])) | int16 x 0.000976563 [V], signed | 0xFFC0 -> -0.0625 V | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; signed like 229224 ; source only, not measured |
| 9227 | 2 | 4/5 | Bus bar voltage no. 7 (CanZE: Raw busbar voltage 6(Wtx_raw_busbar_v[6])) | int16 x 0.000976563 [V], signed | 0xFFC0 -> -0.0625 V | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; signed like 229224 ; source only, not measured |
| 9228 | 2 | 4/5 | Bus bar voltage no. 8 (CanZE: Raw busbar voltage 7(Wtx_raw_busbar_v[7])) | int16 x 0.000976563 [V], signed | 0xFFC0 -> -0.0625 V | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Scenic, CanZE Zoe Ph2 ; signed like 229224 ; source only, not measured |
| 9229 | 2 | 4/5 | Raw busbar voltage 8(Wtx_raw_busbar_v[8]) | int16 x 0.000976563 [V], signed | 0xFFC0 -> -0.0625 V | CanZE Zoe Ph2 ; signed like 229224 ; source only, not measured |
| 922A | 2 | 4/5 | Raw busbar voltage 9(Wtx_raw_busbar_v[9]) | int16 x 0.000976563 [V], signed | 0xFFC0 -> -0.0625 V | CanZE Zoe Ph2 ; signed like 229224 ; source only, not measured |
| 922B | 2 | 4/5 | Raw busbar voltage 10(Wtx_raw_busbar_v[10]) | int16 x 0.000976563 [V], signed | 0xFFC0 -> -0.0625 V | CanZE Zoe Ph2 ; signed like 229224 ; source only, not measured |
| 922C | 2 | 4/5 | Raw busbar voltage 11(Wtx_raw_busbar_v[11]) | int16 x 0.000976563 [V], signed | 0xFFC0 -> -0.0625 V | CanZE Zoe Ph2 ; signed like 229224 ; source only, not measured |
| 9240 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9241 | 1 | 4/5 | Index of thermistor with maximal temperature value(Wxx_temp_max_nr) | raw |  | CanZE Zoe Ph2 ; source only, not measured |
| 9244 | 4 | 4/5 | Cumulated energy in discharge : CS mode(Zxx_kwh_dch_cs) | raw x 0.001 |  | CanZE Zoe Ph2 ; constant: the charge-sustaining mode has no object on an electric car ; source only, not measured |
| 9246 | 4 | 4/5 | Cumulated energy in regen :CS mode(Zxx_kwh_rgn_cs) | raw x 0.001 |  | CanZE Zoe Ph2 ; constant: the charge-sustaining mode has no object on an electric car ; source only, not measured |
| 9248 | 2 | 4/5 | SOHEdegrad_K(Zxx_sohe_dgrd_k) | raw x 0.01 [%] | 0x1388 -> 50 % | CanZE Zoe Ph2 ; source only, not measured |
| 9249 | 2 | 4/5 | SOHEdegrad_K-1(Zxx_sohe_dgrd_km1) | raw x 0.01 [%] | 0x1388 -> 50 % | CanZE Zoe Ph2 ; source only, not measured |
| 924A | 2 | 4/5 | SOHEmodel_K(Zxx_sohe_mdl_k) | raw x 0.01 [%] | 0x1388 -> 50 % | CanZE Zoe Ph2 ; source only, not measured |
| 924B | 2 | 4/5 | SOHEmodel_K-1(Zxx_sohe_mdl_km1) | raw x 0.01 [%] | 0x1388 -> 50 % | CanZE Zoe Ph2 ; source only, not measured |
| 924C | 2 | 4/5 | SOHEAlgo(k)(Zxx_sohe_alg) | raw x 0.01 |  | CanZE Zoe Ph2 ; source only, not measured |
| 924E | 1 | 4/5 | SOHEAlpha(k)(Wxx_sohe_alpha) | raw x 0.5 |  | CanZE Zoe Ph2 ; source only, not measured |
| 924F | 4 | 4/5 | Total cumulated capacity balanced(Zxx_bal_chg_tot) | (raw-0x80000000) x 0.000976562 [Ah] |  | CanZE Zoe Ph2 ; equals 229251 plus 229262 in the full scan: the split and the offset hold, the unit comes from the source ; source only, not measured |
| 9250 | 4 | 4/5 | Total balancing time(Zxx_bal_time_tot) | (raw-0x80000000) x 0.000976562 [h] |  | CanZE Zoe Ph2 ; equals 229252 plus 229263 in the full scan: the split and the offset hold, the unit comes from the source ; source only, not measured |
| 9251 | 4 | 4/5 | Total cumulated capacity balanced in sleep mode(Zxx_bal_chg_tot_slp) | (raw-0x80000000) x 0.000976562 [Ah] |  | CanZE Zoe Ph2 ; part of 22924F, with the car asleep ; source only, not measured |
| 9252 | 4 | 4/5 | Total balancing time in sleep mode(Zxx_bal_time_tot_slp) | (raw-0x80000000) x 0.000976562 [h] |  | CanZE Zoe Ph2 ; part of 229250, with the car asleep ; source only, not measured |
| 9254 | 2 | 4/5 | Lowest cell voltage, 20 ms value (V) (CanZE: 20ms cell minimal voltage(Wxx_cell_v_min_20ms)) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | CanZE Zoe Ph2 ; within a few steps of 229009 in the full scan ; source only, not measured |
| 9255 | 2 | 4/5 | Highest cell voltage, 20 ms value (V) (CanZE field: Wxx_cell_v_max_20ms) | raw x 0.000976563 [V] | 0x0F9A -> 3.9 V | CanZE Zoe Ph2, whose label says 'minimal' but whose field name says max ; within a few steps of 229007 in the full scan ; source only, not measured |
| 9259 | 1 | 4/5 | BMS mode(Wsx_bms_mode_stt_out) | raw |  | CanZE Zoe Ph2 ; source only, not measured |
| 925B | 2 | 4/5 | MCPU reset status | raw |  | CanZE Zoe Ph2 ; source only, not measured |
| 925C | 1 | 4/5 | Relay status | raw [bits 6-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 925E | 3 | 4/5 | Vehicle ID(Zxx_id_vhc) |  |  | CanZE Zoe Ph2 ; may identify the vehicle: never publish its content ; source only, not measured |
| 9260 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9262 | 4 | 4/5 | Balancing quantity, part done with the car awake (Ah) (CanZE: Total balancing quantity) | (raw-0x80000000) x 0.000976562 [Ah] |  | CanZE Zoe Ph2, which calls it a total ; 22924F less 229251 in the full scan ; source only, not measured |
| 9263 | 4 | 4/5 | Balancing time, part done with the car awake (h) (CanZE: Total balancing time) | (raw-0x80000000) x 0.000976562 [h] |  | CanZE Zoe Ph2, which calls it a total ; 229250 less 229252 in the full scan ; source only, not measured |
| 9264 | 3 | 4/5 | Total boost time from HEVC to BMS saved at powerlatch | raw |  | CanZE Zoe Ph2 ; source only, not measured |
| 9265 | 4 | 4/5 | Sum of KWh in CD mode at transisition start | raw x 0.001 |  | CanZE Zoe Ph2 ; source only, not measured |
| 9266 | 1 | 4/5 | SOHE average buffer table current index | raw [bits 2-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 9267 | 2 | 4/5 | SOHE RSA model | raw x 0.01 [%] | 0x1388 -> 50 % | CanZE Zoe Ph2 ; source only, not measured |
| 9268 | 2 | 4/5 | Estimated SOHR for charge direction | (raw + 9900) x 0.01 [%] |  | CanZE Zoe Ph2 ; source only, not measured |
| 9269 | 2 | 4/5 | Estimated SOHR for discharge direction | (raw + 9900) x 0.01 [%] |  | CanZE Zoe Ph2 ; source only, not measured |
| 926A | 40 | 4/5 | SOHE average buffer table.19 ; SOHE average buffer table.18 ; SOHE average buffer table.17 (+17 signals) |  |  | CanZE Zoe Ph2 ; source only, not measured |
| 926B | 3 | 4/5 | Abstime at transistion start | raw [min] |  | CanZE Zoe Ph2 ; source only, not measured |
| 926D | 1 | 4/5 | Boolean to authorize DID writing sequence(Wbx_did_wrt_seq) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 926E | 32 | 4/5 | Delivered charge during mission(Ztx_mission_chg_n).31 ; Delivered charge during mission(Ztx_mission_chg_n).30 ; Delivered charge during mission(Ztx_mission_chg_n).29 (+29 signals) |  |  | CanZE Zoe Ph2 ; source only, not measured |
| 926F | 32 | 4/5 | Accumulated charge during mission(Ztx_mission_chg_p).31 ; Accumulated charge during mission(Ztx_mission_chg_p).30 ; Accumulated charge during mission(Ztx_mission_chg_p).29 (+29 signals) |  |  | CanZE Zoe Ph2 ; source only, not measured |
| 9270 | 32 | 4/5 | BMS State(Ztx_mission_mode).31 ; BMS State(Ztx_mission_mode).30 ; BMS State(Ztx_mission_mode).29 (+29 signals) |  |  | CanZE Zoe Ph2 ; source only, not measured |
| 9271 | 32 | 4/5 | Initial mission temperature(Ztx_mission_temp_beg).31 ; Initial mission temperature(Ztx_mission_temp_beg).30 ; Initial mission temperature(Ztx_mission_temp_beg).29 (+29 signals) |  |  | CanZE Zoe Ph2 ; source only, not measured |
| 9272 | 32 | 4/5 | End of mission temperature(Ztx_mission_temp_end).31 ; End of mission temperature(Ztx_mission_temp_end).30 ; End of mission temperature(Ztx_mission_temp_end).29 (+29 signals) |  |  | CanZE Zoe Ph2 ; source only, not measured |
| 9273 | 32 | 4/5 | Initial mission USOC(Ztx_mission_usoc_beg).31 ; Initial mission USOC(Ztx_mission_usoc_beg).30 ; Initial mission USOC(Ztx_mission_usoc_beg).29 (+29 signals) |  |  | CanZE Zoe Ph2 ; source only, not measured |
| 9274 | 32 | 4/5 | End of mission USOC(Ztx_mission_usoc_end).31 ; End of mission USOC(Ztx_mission_usoc_end).30 ; End of mission USOC(Ztx_mission_usoc_end).29 (+29 signals) |  |  | CanZE Zoe Ph2 ; source only, not measured |
| 9275 | 96 | 4/5 | Initial mission Absolute Pack Time.31 ; Initial mission Absolute Pack Time.30 ; Initial mission Absolute Pack Time.29 (+29 signals) |  |  | CanZE Zoe Ph2 ; source only, not measured |
| 9276 | 96 | 4/5 | End of mission Absolute Pack Time.31 ; End of mission Absolute Pack Time.30 ; End of mission Absolute Pack Time.29 (+29 signals) |  |  | CanZE Zoe Ph2 ; source only, not measured |
| 9277 | 128 | 4/5 | Initial mission Distance Pack.31 ; Initial mission Distance Pack.30 ; Initial mission Distance Pack.29 (+29 signals) |  |  | CanZE Zoe Ph2 ; source only, not measured |
| 9278 | 128 | 4/5 | End of mission Distance Pack.31 ; End of mission Distance Pack.30 ; End of mission Distance Pack.29 (+29 signals) |  |  | CanZE Zoe Ph2 ; source only, not measured |
| 9279 | 1 | 4/5 | Value of mission indice(Zxx_mission_indice) | raw |  | CanZE Zoe Ph2 ; source only, not measured |
| 927B | 2 | 4/5 | MAIN ASIC internal error ID.bit15 ; MAIN ASIC internal error ID.bit14 ; MAIN ASIC internal error ID.bit13 (+13 signals) |  |  | CanZE Zoe Ph2 ; source only, not measured |
| 927C | 1 | 4/5 | MAIN ASIC Communication Failure ID.bit7 ; MAIN ASIC Communication Failure ID.bit6 ; MAIN ASIC Communication Failure ID.bit5 (+5 signals) | raw [bits 0-0] |  | CanZE Zoe Ph2 ; source only, not measured |
| 927D | 1 | 4/5 | MAIN ASIC OC failure ID(Wxx_assp1_oc_id).bit2 ; MAIN ASIC OC failure ID(Wxx_assp1_oc_id).bit1 ; MAIN ASIC OC failure ID(Wxx_assp1_oc_id).bit0 | raw [bits 5-5] |  | CanZE Zoe Ph2 ; source only, not measured |
| 927E | 1 | 4/5 | MAIN ASIC HVMUX failure ID(Wxx_assp1_itl_id).01 ; MAIN ASIC HVMUX failure ID(Wxx_assp1_itl_id).00 | raw [bits 6-6] |  | CanZE Zoe Ph2 ; source only, not measured |
| 927F | 1 | 4/5 | MAIN ASIC SCW failure ID(Wxx_assp1_scw_id).bit1 ; MAIN ASIC SCW failure ID(Wxx_assp1_scw_id).bit0 | raw [bits 6-6] |  | CanZE Zoe Ph2 ; source only, not measured |
| 9280 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9281 | 1 | 4/5 | Boolean to indicate if temporisation before sleep is activated or not(Wbx_slp_tmp_cfg) | raw [bits 7-7] |  | CanZE Zoe Ph2 ; source only, not measured |
| 9282 | 31 | 4/5 | PCB traceability.31 ; PCB traceability.30 ; PCB traceability.29 (+28 signals) |  |  | CanZE Zoe Ph2 ; traceability of the board: never publish its content ; source only, not measured |
| 92A0 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 92C0 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9360 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 9780 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| 99A0 | 4 | 4/5 | Mask of supported DIDs (inherited, does not announce exactly the DIDs that answer) |  |  | CanZE Zoe Ph2 |
| F400 | 4 | 4/5 | OBD PID $00: supported PIDs 01-20 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F440 | 4 | 4/5 | OBD PID $40: supported PIDs 41-60 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F480 | 4 | 4/5 | OBD PID $80: supported PIDs 81-A0 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F49A | 6 | 4/5 | OBD PID $9A: hybrid/EV system data (HV voltage and current) | bytes 3-4, unsigned, /64 [V] ; bytes 5-6, signed, /10 [A] |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; voltage consistent with the other ECUs in the full scan ; standard only, not measured |
| F4B2 | 1 | 4/5 | OBD PID $B2: state of health of the traction battery (%) | raw/2.55 [%] |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; standard only, not measured |
| F4BE | 3 | 4/5 | OBD PID $BE: state of health of the HV battery, system and pack A (%) | byte 1: support bits ; byte 2 the system, byte 3 pack A, raw x 0.4 [%] |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; 3 bytes instead of the 10 of the standard ; standard only, not measured |
| F804 | 16 | 4/5 | OBD InfoType $04: calibration identifiers (CALID) | 293867558R |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) |
| F806 | 4 | 4/5 | OBD InfoType $06: calibration verification numbers (CVN) |  |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) |
| F80A | 20 | 4/5 | OBD InfoType $0A: ECU name | BECM-B+EnergyCtrl |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) |
| F80F | 17 | 4/5 | OBD InfoType $0F: type approval number |  |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) |

## Probable (32)

| DID | Bytes | Confidence | Meaning | Decoding | Example | Evidence and remarks |
|---|---|---|---|---|---|---|
| 91CF | 4 | 4/5 | Mileage stored by the battery (km) (CanZE: Battery mileage) | (raw-0x80000000)/32 [km] |  | original OBDb R5 signalset, CanZE Zoe Ph2 ; rewritten by steps, not continuously: the vehicle odometer at the time of the last update, less an offset specific to the car ; updated on the wake-up that follows a full sleep (hypothesis) ; for the odometer, use 22925F |
| F010 | 16 | 4/5 | Fingerprint (programming fingerprint) |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F011 | 10 | 4/5 | IndexSrvData (name of the ECU diagnostic database) | RE2CADBMS3 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F012 | 10 | 4/5 | Manufacturer software number (Ref C) | 293867558R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A0 | 1 | 4/5 | diagnosticVersion | 06 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A1 | 10 | 4/5 | Part number (Nissan variant) | 293A00375R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A2 | 10 | 4/5 | Configuration file reference |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| 912F | 4 | 3/5 | Temperature sensor module #12 ; Temperature sensor module #11 (+10 signals) (CanZE: Temperature sensors in failure.20 ; Temperature sensors in failure.16 (+19 signals)) |  |  | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Captur, CanZE Zoe Ph2 ; response length differs from the reference (4 bytes instead of 6) ; source only, not measured |
| F000 | 4 | 3/5 | DIDs supported in range [$F001 - $F020] |  |  | same DID named in CanZE (EVC-HCM-VCM) |
| F0A0 | 2 | 3/5 | FOTA Status |  |  | same DID named in CanZE (LBC2) |
| F0A5 | 1 | 3/5 | FOTA cancel counter |  |  | same DID named in CanZE (LBC2) |
| F100 | 4 | 3/5 | DIDs supported in range [$F101 - $F120] |  |  | same DID named in CanZE (LBC2) |
| F111 | 10 | 3/5 | VehicleManufacturerECUHardwareNumber_DAI |  |  | same DID named in CanZE (ABS-VDC) |
| F120 | 4 | 3/5 | DIDs supported in range [$F121 - $F140] |  |  | same DID named in CanZE (EVC-HCM-VCM) |
| F121 | 20 | 3/5 | VehicleManufacturerECUSoftwareNumber_DAI |  |  | same DID named in CanZE (ABS-VDC) |
| 9129 | 2 | 2/5 | Secondary battery controller no. 12 ; Secondary battery controller no. 11 (+10 signals) (CanZE: Slaves Failure Status(Wtx_slv_fail_nr).20 ; Slaves Failure Status(Wtx_slv_fail_nr).19 (+19 signals)) |  |  | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Captur, CanZE Zoe Ph2 ; the sources describe a longer answer (3 or 4 bytes instead of 2): only the name carries over |
| 912B | 12 | 2/5 | Balancing switches status(Wtx_bal_chg_act).256 ; Balancing switches status(Wtx_bal_chg_act).255 ; Balancing switches status(Wtx_bal_chg_act).254 (+252 signals) |  |  | CanZE Zoe Ph2 ; the source describes a longer answer (32 bytes instead of 12) ; 12 bytes would hold one bit for each of the 96 possible cells (hypothesis) |
| 91CC | 2 | 2/5 | Bus bar no. 12 ; Bus bar no. 11 (+10 signals) (CanZE: Busbars number in failure(Wtx_bbar_fail_nr).21 ; Busbars number in failure(Wtx_bbar_fail_nr).20 (+19 signals)) |  |  | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, CanZE Zoe Ph2 ; the sources describe a longer answer (4 bytes instead of 2): only the name carries over |
| 9216 | 8 | 2/5 | Traction battery overheating ; Cells, voltage too high (+2 signals) (CanZE: Carrier to save SafetyMode1 root cause(Ztx_sfty_apv)) |  |  | OBDb Renault-R-5-E-Tech, OBDb Renault-Captur, Renault-Scenic, CanZE Zoe Ph2 ; the sources describe a single byte, the answer has 8: only the name carries over ; constant in the logs |
| 9256 | 12 | 2/5 | Cell, number 96 ; Cell, number 95 (+93 signals) (CanZE: Index of cell in failure(Wtx_cell_fail_nr).256 ; Index of cell in failure(Wtx_cell_fail_nr).255 (+254 signals)) |  |  | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, Renault-Captur, CanZE Zoe Ph2 ; the sources describe a longer answer (32 bytes instead of 12) ; 12 bytes would hold one bit for each of the 96 possible cells (hypothesis) |
| 927A | 12 | 2/5 | State of health cell 96 ; State of health cell 95 (+94 signals) (CanZE: cell SOHP failure table(Wtx_df_sohp_cell_fail_nr).bit255 ; cell SOHP failure table(Wtx_df_sohp_cell_fail_nr).bit254 (+254 signals)) |  |  | OBDb Renault-R-5-E-Tech, OBDb Nissan-Ariya, CanZE Zoe Ph2 ; the sources describe a longer answer (32 bytes instead of 12) ; 12 bytes would hold one bit for each of the 96 possible cells (hypothesis) |
| 92A2 | 2 | 2/5 | Cell voltage (V), maximum or threshold | raw/1024 [V] | 0x0F9A -> 3.9 V | close to the maximum cell voltage |
| 92C6 | 4 | 2/5 | Absolute time (min), variant of 9261 | raw-0x80000000 [min] |  | close to the absolute time in 9261 |
| 9363 | 2 | 2/5 | SOH (%), variante | raw/100 [%] | 0x1388 -> 50 % | close to the state of health |
| 9293 | 192 | 1/5 | Per-cell table (96 x 2 bytes) |  |  | 192 bytes = 96 x 2 |
| 929C | 192 | 1/5 | Per-cell table (96 x 2 bytes) |  |  | 192 bytes = 96 x 2, the maximum number of cells this BMS handles |
| 92A3 | 192 | 1/5 | Per-cell table (96 x 2 bytes) |  |  | 192 bytes = 96 x 2 |
| 92A4 | 192 | 1/5 | Per-cell table (96 x 2 bytes) |  |  | 192 bytes = 96 x 2 |
| 92B1 | 192 | 1/5 | Per-cell table (96 x 2 bytes) |  |  | 192 bytes = 96 x 2 |
| 92B2 | 192 | 1/5 | Per-cell table (96 x 2 bytes) |  |  | 192 bytes = 96 x 2 |
| 92CB | 2 | 1/5 | Temperature (°C) | raw/16-40 |  | value within the plausible range for this quantity during the scan, no other evidence |
| 9364 | 2 | 1/5 | SOH (%), variante | raw/100 [%] | 0x1388 -> 50 % |  |

## Unknown (89)

| DID | Bytes | Remarks |
|---|---|---|
| 9015 | 2 | all zero in the standstill scan ; never followed live |
| 921F | 1 | never followed live |
| 9237 | 2 | never followed live |
| 9238 | 1 | all zero in the standstill scan ; never followed live |
| 9239 | 1 | all zero in the standstill scan ; never followed live |
| 9283 | 4 | changes between two reads ; never followed live |
| 9285 | 4 | never followed live |
| 9287 | 144 | all zero in the standstill scan ; never followed live |
| 9288 | 88 | all zero in the standstill scan ; never followed live |
| 9289 | 1 | never followed live |
| 928B | 1 | never followed live |
| 928D | 1 | all zero in the standstill scan ; never followed live |
| 928E | 1 | all zero in the standstill scan ; never followed live |
| 928F | 2 | all zero in the standstill scan ; never followed live |
| 9290 | 2 | all zero in the standstill scan ; never followed live |
| 9291 | 2 | never followed live |
| 9292 | 1 | all zero in the standstill scan ; never followed live |
| 9294 | 1 | all zero in the standstill scan ; never followed live |
| 92A8 | 40 | all zero in the standstill scan ; never followed live |
| 92A9 | 60 | all zero in the standstill scan ; never followed live |
| 92AA | 3 | never followed live |
| 92AB | 1 | never followed live |
| 92AC | 2 | never followed live |
| 92AD | 2 | never followed live |
| 92AE | 2 | never followed live |
| 92AF | 1 | never followed live |
| 92B0 | 1 | all zero in the standstill scan ; never followed live |
| 92B3 | 4 | never followed live |
| 92B4 | 4 | never followed live |
| 92B5 | 4 | never followed live |
| 92B6 | 1 | never followed live |
| 92B7 | 1 | never followed live |
| 92B8 | 1 | never followed live |
| 92B9 | 1 | never followed live |
| 92BA | 2 | all zero in the standstill scan ; never followed live |
| 92BB | 2 | never followed live |
| 92BC | 1 | all zero in the standstill scan ; never followed live |
| 92BD | 2 | never followed live |
| 92BE | 1 | never followed live |
| 92BF | 1 | never followed live |
| 92C1 | 1 | never followed live |
| 92C2 | 1 | never followed live |
| 92C3 | 1 | never followed live |
| 92C4 | 1 | all zero in the standstill scan ; never followed live |
| 92C5 | 1 | all zero in the standstill scan ; never followed live |
| 92C7 | 2 | never followed live |
| 92C8 | 2 | never followed live |
| 92C9 | 2 | never followed live |
| 92CA | 2 | never followed live |
| 92CC | 1 | all zero in the standstill scan ; never followed live |
| 92CD | 2 | never followed live |
| 92CE | 4 | never followed live |
| 92CF | 2 | never followed live |
| 92D0 | 4 | never followed live |
| 92D1 | 4 | all zero in the standstill scan ; never followed live |
| 92D2 | 50 | table or structure ; never followed live |
| 92D3 | 4 | never followed live |
| 92D4 | 4 | never followed live |
| 92D5 | 2 | never followed live |
| 92D6 | 2 | never followed live |
| 92DB | 1 | all zero in the standstill scan ; never followed live |
| 92DC | 1 | all zero in the standstill scan ; never followed live |
| 92DD | 1 | all zero in the standstill scan ; never followed live |
| 92DE | 1 | all zero in the standstill scan ; never followed live |
| 9362 | 2 | never followed live |
| 9799 | 5 | all zero in the standstill scan ; never followed live |
| 979A | 20 | all zero in the standstill scan ; never followed live |
| 979B | 20 | table or structure ; never followed live |
| 979C | 20 | table or structure ; never followed live |
| 979D | 20 | all zero in the standstill scan ; never followed live |
| 979E | 20 | all zero in the standstill scan ; never followed live |
| 979F | 20 | all zero in the standstill scan ; never followed live |
| 99B9 | 1 | all zero in the standstill scan ; never followed live |
| EF10 | 1 | all zero in the standstill scan ; never followed live |
| EF11 | 1 | all zero in the standstill scan ; never followed live |
| EF12 | 1 | all zero in the standstill scan ; never followed live |
| EF13 | 1 | all zero in the standstill scan ; never followed live |
| EF14 | 4 | never followed live |
| EF15 | 1 | all zero in the standstill scan ; never followed live |
| EF16 | 6 | all 0xFF ; never followed live |
| EF17 | 6 | all 0xFF ; never followed live |
| EF18 | 6 | all 0xFF ; never followed live |
| EF19 | 6 | all 0xFF ; never followed live |
| EF20 | 6 | never followed live |
| EFB2 | 21 | all zero in the standstill scan ; never followed live |
| EFB4 | 21 | all zero in the standstill scan ; never followed live |
| F062 | 1 | all 0xFF ; never followed live |
| FD00 | 256 | opaque block (key, signature or certificate?): do not publish its content ; never followed live |
| FD01 | 256 | opaque block (key, signature or certificate?): do not publish its content ; never followed live |
