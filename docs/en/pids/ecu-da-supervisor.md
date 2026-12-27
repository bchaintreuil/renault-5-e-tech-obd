# ECU 0xDA: EV supervisor (HEVC, Bosch)

Request `18DADAF1`, response `18DAF1DA`, UDS service `22`. Network name (`F011`): `RBOSCHEVC3`.

1040 DIDs answer: 183 identified, 199 probable, 658 unknown. Evidence for the first two: 307 measured, 41 from a source or a standard alone, 34 hypotheses.

Generated from [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) by `tools/build_sheets.py`. Do not edit by hand. No value read on the car is published: the *Example* column holds made-up raw values that only illustrate the formula.

French version: [ecu-da-supervisor.md](../../fr/pids/ecu-da-supervisor.md)

## Identified (183)

| DID | Bytes | Confidence | Evidence | Meaning | Decoding | Example | Remarks |
|---|---|---|---|---|---|---|---|
| 0129 | 2 | 5/5 | measured | 12 V network voltage (V) | raw/100 [V] | 0x0546 -> 13.5 V | identical to the OBD PID mirror 22F442 ; same DID on the inverter ; follows 22F442 and the voltage measured by the adapter at rest, in DC fast charge and in AC charge ; a few tenths of a volt below the output of the 14 V converter (DADD 223004) |
| 012B | 2 | 5/5 | measured | Voltage setpoint of the 14 V converter (V) | raw/100 [V] |  | a value without noise that the measured output of the converter (DADD 223004) follows closely ; same value as 22012D and 220138 while the converter runs ; higher during a charge, AC or DC ; falls back to a fixed low value when the converter is off ; the role of setpoint is deduced from this behaviour |
| 012D | 2 | 5/5 | measured | Voltage setpoint of the 14 V converter, second reading (V) | raw/100 [V] |  | same value as 22012B and 220138 while the converter runs ; its rest value, converter off, is another one |
| 0138 | 2 | 5/5 | measured | Voltage setpoint of the 14 V converter, third reading (V) | raw/100 [V] |  | same value as 22012B, converter running or off |
| 013C | 1 | 5/5 | measured | Current of the 14 V network (A) | raw [A], whole amperes |  | equals the output current of the 14 V converter read on the charger (DADD 223005) in three logs ; rises with the brake pedal, steering, blower and rear defrost |
| 017D | 4 | 5/5 | measured | Distance counter in 10 m steps | raw, large offset |  | step count matches the distance driven on two trips (10 m per step) ; advances at the rate given by the brake ECU speed (DA2D 224B04) |
| 019D | 2 | 5/5 | measured | Motor speed (rpm) | raw-32768 |  | proportional to speed (about 84 rpm per km/h), negative in reverse ; constant ratio to the wheel speed 2230C7, as a single-speed reduction gear gives |
| 01A1 | 2 | 5/5 | measured | High-voltage network voltage, after the contactors (V) | about raw/13 [V] |  | close to 0 with the contactors open, car asleep ; otherwise about one volt below the pack voltage of the BMS, whatever the current ; scale fitted on the readings ; which ECU measures it is not established |
| 01B9 | 1 | 5/5 | measured | User state of charge, whole percent (%) | raw [%] |  | the user state of charge of the BMS (DADB 229002) rounded to the nearest percent, in five logs ; not the state of charge shown on the dashboard |
| 01BE | 2 | 5/5 | measured | Motor torque limit (Nm) | raw-1024 [Nm] |  | equals the published motor torque at low speed, then the published power divided by the motor speed ; 1024 when the car is not ready |
| 01DE | 2 | 5/5 | measured | Motor torque limit, finer scale (Nm) | (raw - 32768)/32 [Nm] |  | same limit as 2201BE: published motor torque at low speed, then published power divided by the motor speed |
| 01E5 | 4 | 5/5 | measured | Distance driven, recent value (km) | (raw - 0x80000000)/1652 [km], in steps of 128 units |  | advances like the odometer 22F4A6 in six logs, within 1 % ; the recent value has restarted once, as the first word of 22F817 did ; scale fitted on the readings |
| 01E6 | 4 | 5/5 | measured | Distance driven, total (km) | (raw - 0x80000000)/1652 [km], in steps of 128 units |  | agrees with the odometer 22F4A6 ; scale fitted on the readings |
| 01F0 | 2 | 5/5 | measured | Vehicle speed (km/h) | raw/100 [km/h] |  | equals the brake ECU speed (DA2D 224B04) within its resolution in four logs, slope of one within 0.1 % ; finer than 22F40D, which is its whole part |
| 0259 | 1 | 5/5 | measured | Temperature of the power electronics (°C) | raw-40 [°C] |  | same temperature as the charger reads (DADD 223022, DADD 223036) ; within one unit of 2230BA ; which part it belongs to is not established ; the earlier reading as a 12 V voltage is withdrawn |
| 026F | 2 | 5/5 | measured | User state of charge (%) | raw x 100 / 65535 [%] |  | copy of the user state of charge of the BMS (DADB 229002), in five logs ; advances by 0.02 point ; not the state of charge shown on the dashboard |
| 0291 | 1 | 5/5 | measured | Longitudinal deceleration (m/s2) | int8/10 [m/s2], positive when slowing down |  | follows the derivative of a phone GPS speed in four road logs and the accelerometer of the brake ECU (DA2D 224B07) in one ; scale known to about 5 % ; lags by about one second, so probably filtered ; computed from the speed: 0 at every stop, while the accelerometer senses the slope |
| 0296 | 1 | 5/5 | measured | Parking brake applied | 1 applied, 0 released |  | every announced apply and release found in four logs ; agrees with the parking brake state read on the brake ECU (DA2D 224D11) ; read 0 with the brake applied in one sleep before the ignition was switched on and 1 in the three other logs with the car asleep |
| 02A3 | 2 | 5/5 | measured | Motor torque (Nm) | int16/10 [Nm], positive in traction, negative in regeneration |  | torque times motor speed (22019D) matches voltage times current of the BMS in a road log ; includes the regeneration commanded by the brake pedal |
| 02B8 | 2 | 5/5 | measured | Motor torque, whole Nm (Nm) | int16 [Nm], positive in traction |  | a tenth of 2202A3 ; same power balance against the BMS in a road log |
| 02BE | 2 | 5/5 | measured | Minimum cell voltage (V) | raw/100 [V] | 0x0186 -> 3.9 V | equals the BMS pack voltage (DADB 229005) divided by 92 cells, to the resolution of this DID ; 2202BE is never above 2202BF and the average falls between them, in four logs ; not compared with the extremes DADB 229009 and DADB 229007 ; coarse: prefer DADB 229007 and DADB 229009 for a cell spread |
| 02BF | 2 | 5/5 | measured | Maximum cell voltage (V) | raw/100 [V] | 0x0186 -> 3.9 V | equals the BMS pack voltage (DADB 229005) divided by 92 cells, to the resolution of this DID ; 2202BE is never above 2202BF and the average falls between them, in four logs ; not compared with the extremes DADB 229009 and DADB 229007 ; coarse, as 2202BE |
| 02C1 | 2 | 5/5 | measured | HV battery voltage (V) | raw/10 [V] | 0x0E10 -> 360 V | copy of the BMS pack voltage (DADB 229005) with no measurable lag, driving and charging, in four logs ; stays at the pack voltage when the contactors are open, unlike 2201A1 |
| 0324 | 1 | 5/5 | measured | Usable energy of the battery at 100 % user state of charge (kWh) | raw [kWh], mostly rounded up |  | matches the available energy of the BMS (DADB 2291C8) divided by the user state of charge (DADB 229002) in three logs ; grows with the battery temperature ; first published as a temperature, which is wrong |
| 0326 | 2 | 5/5 | measured | Current of the 14 V converter on the high-voltage side (A) | raw/100 [A] |  | equals the converter power read on the charger (DADD 223013) divided by the pack voltage, in two logs |
| 038E | 2 | 5/5 | measured | Atmospheric pressure (hPa) | raw [hPa] |  | at nine stops over two days, the average of each stop fits the sea-level pressure of weather data brought to the GPS altitude, within about 3 hPa and with no offset ; single readings drift by a few hPa ; reads low on the road, by up to about 6 hPa in one fast log (airflow around the sensor? hypothesis) ; 22015C is the raw voltage of the same sensor |
| 0394 | 2 | 5/5 | measured | Speed shown on the dashboard (km/h) | raw/100 [km/h], floor at 20 km/h |  | about 1.02 x the actual speed + 2 km/h, in eight logs ; identified on two stretches of cruise control announced at the displayed speed ; not a motor speed |
| 03DB | 2 | 5/5 | measured | HV battery current (A) | (raw - 32768)/16.384 [A], positive when charging, negative when discharging |  | equals the BMS current (DADB 229284) at standstill and during both charge types, in three logs ; strong discharges on the road not checked, for lack of fast readings |
| 1153 | 2 | 5/5 | measured | High-voltage network voltage, after the contactors (V) | raw x 5000/65535 [V] |  | equals the pack voltage with the contactors closed ; close to 0 with the contactors open, car asleep or just before a charge, while the pack keeps its voltage (2202C1) |
| 11C8 | 2 | 5/5 | measured | Vehicle speed (km/h) | raw/10 [km/h] |  | matches the brake ECU speed (slope within 1 % of unity) |
| 3011 | 1 | 5/5 | measured | Real state of charge (%) | raw/2 [%] |  | the BMS reading DADB 229001 less 3 points, that is (its raw value - 300) x 0.01, in five logs ; the gap with the displayed state of charge varies: up to about five points above it, below it close to full ; rounded to the whole percent: no half point was ever read |
| 3048 | 2 | 5/5 | measured | Charging power planned or permitted, not the power received (kW) | raw [kW], whole kilowatts |  | in DC fast charge: whole part of the power the battery allows (DADB 229018), also when it receives less or more ; in AC charge: set before the current starts, far below that limit ; 0 when not charging, regeneration included, and with the battery at its charge limit ; first published as the received charge power, which is wrong ; "planned" is an assumption on its role |
| 3049 | 2 | 5/5 | measured | Current supplied by the DC charging station (A) | raw [A], whole amperes |  | whole part of 225023 ; close to the battery current of the BMS (DADB 229284), from which what the car itself draws is missing ; 0 outside an active DC fast charge |
| 304E | 2 | 5/5 | measured | Mains voltage (V) | raw [V], whole volts ; 0 outside an AC charge |  | equals the mains voltage read on the charger (DADD 225000) in two logs |
| 3050 | 1 | 5/5 | measured | Charge active | 1 from the start to the end of a charge, AC or DC, 0 otherwise, also while plugged in and waiting |  | checked against the battery current in both charge types ; back to 0 within seconds of the end of the current, plug still in, for a DC charge and for an AC charge up to a full battery ; 0 too with an AC charge stopped at the limit of the driver ; one static scan read 1 in AC with the battery at its limit, the mains present and the charger hardly loaded: it does not prove that current flows into the battery |
| 3052 | 1 | 5/5 | measured | Mains current during an AC charge (A) | raw [A], whole amperes ; 0 outside an active AC charge |  | whole part of the first current measurement of the charger (DADD 225005), in two logs ; not the limit announced by the wallbox |
| 3055 | 1 | 5/5 | measured | Duty cycle of the charging pilot signal, whole percent (%) | raw [%] |  | whole part of 22E187 in seven logs ; not a charge state: in AC the value depends on the current offered by the wallbox |
| 3056 | 1 | 5/5 | measured | Charge state | 0 no session, 5 charge active (AC or DC), 8 or 9 plugged in without an active charge (waiting for the timer, DC charge over) |  | value 5 checked against the battery current of the BMS in nine logs ; what tells 8 from 9 is not established |
| 3057 | 1 | 5/5 | measured | AC plug inserted | 3 while an AC plug is in, waiting or charging, 4 otherwise, DC plug included |  | one value per phase in every charge log ; checked against the pilot current read on the charger (DADD 225032), in three logs |
| 305A | 1 | 5/5 | measured | Plug inserted, and its type | 0 no plug, 1 AC plug, 2 DC plug |  | keeps its value as long as the plug is in, charging or not ; seen with both plug types ; checked against the pilot current read on the charger (DADD 225032) in AC and against the battery current in DC |
| 305F | 2 | 5/5 | measured | Energy charged since the last restart from zero (kWh) | raw [kWh], whole kilowatt-hours |  | restarts from zero at times, perhaps when the fault codes are cleared (cause not proven) ; the total is 223061 ; same count as word 5 of 22F81C in the full scan |
| 3061 | 4 | 5/5 | measured | Energy charged, total (kWh) | raw-0x80000000 [kWh], whole kilowatt-hours |  | follows the counter of the BMS (DADB 229243) with a constant offset, in both charge types ; same count as word 6 of 22F81C in the full scan |
| 3066 | 2 | 5/5 | measured | Torque requested by the driver (Nm) | int16/10 [Nm] |  | traction torque when accelerating, lift-off torque with the pedal released, one level per regeneration setting ; does not follow the brake pedal, unlike the actual torque 2202A3 ; power balance checked against the BMS, brake released |
| 3088 | 1 | 5/5 | measured | DC fast charge active | 1 during an active DC fast charge, 0 otherwise, AC charge included |  | checked against the battery current of the BMS ; 1 from the start to the end of the current |
| 3093 | 1 | 5/5 | measured | Battery temperature, mean (°C) | raw-40 [°C] |  | DADB 229012 rounded to the whole degree |
| 309D | 1 | 5/5 | measured | DC fast charge active, other coding | 9 during an active DC fast charge, 18 otherwise |  | checked against the battery current of the BMS |
| 30A5 | 2 | 5/5 | measured | Maximum charging power allowed by the battery (kW) | raw [kW], whole kilowatts |  | DADB 229018 rounded to the nearest kilowatt, not truncated |
| 30AF | 4 | 5/5 | measured | Traction power limit (W) | raw [W] |  | exactly the published motor power above 5000 rpm, less below ; 100 when the car is not ready |
| 30B3 | 1 | 5/5 | measured | Battery temperature, warmest probe (°C) | raw-40 [°C] | 0x3C -> 20 °C | copy of DADB 229014 to the whole degree, in three logs |
| 30B4 | 1 | 5/5 | measured | Battery temperature, coldest probe (°C) | raw-40 [°C] | 0x3C -> 20 °C | copy of DADB 229013 to the whole degree, in three logs |
| 30B6 | 1 | 5/5 | measured | Coolant temperature at the battery inlet (°C) | raw-40 [°C] | 0x3C -> 20 °C | DADB 2291CD rounded to the whole degree, in three logs |
| 30BA | 1 | 5/5 | measured | Temperature of the power electronics, second reading (°C) | raw-40 [°C] |  | within one unit of 220259 ; same temperature as the charger reads (DADD 223022, DADD 223036) ; which part it belongs to is not established ; the earlier reading as a 12 V voltage is withdrawn |
| 30C7 | 2 | 5/5 | measured | Wheel speed (rpm) | raw [rpm] |  | proportional to speed, with a ratio that matches the tyre circumference |
| 30C8 | 2 | 5/5 | measured | Wheel speed (rpm) | raw [rpm] |  | proportional to speed, with a ratio that matches the tyre circumference |
| 30CE | 2 | 5/5 | measured | Vehicle speed (km/h) | raw/100 [km/h] |  | matches the brake ECU speed (slope within 1 % of unity) |
| 30E1 | 1 | 5/5 | measured | DC fast charge active, inverted | 0 during an active DC fast charge, 1 otherwise |  | checked against the battery current of the BMS |
| 30EF | 1 | 5/5 | measured | DC fast charge active, inverted, second reading | 0 during an active DC fast charge, 1 otherwise |  | checked against the battery current of the BMS |
| 3145 | 1 | 5/5 | measured | Coolant temperature at the battery inlet, second reading (°C) | raw-40 [°C] |  | DADB 2291CD to the whole degree, as 2230B6, in three logs |
| 31B3 | 2 | 5/5 | measured | Electrical power of the climate compressor (W) | raw x 10 [W] |  | air conditioning and heat pump ; scale checked on the balance of the currents seen by the supervisor, at moderate power only ; zero with the climate system off, and the refrigerant pressure rises with it |
| 31D4 | 4 | 5/5 | measured | Energy taken by the 14 V converter on the high-voltage side (J) | raw-0x80000000 [J], cumulative counter |  | its pace is the converter power read on the charger (DADD 223013), in two logs ; zero assumed, by analogy with the awake-time counter 220430 |
| 5011 | 1 | 5/5 | measured | DC fast charge active, other reading | 1 during an active DC fast charge, 0 otherwise |  | checked against the battery current of the BMS |
| 5013 | 1 | 5/5 | measured | DC fast charge active, other reading | 1 during an active DC fast charge, 0 otherwise |  | checked against the battery current of the BMS |
| 5014 | 1 | 5/5 | measured | DC fast charge active, other reading | 1 during an active DC fast charge, 0 otherwise |  | checked against the battery current of the BMS |
| 5019 | 1 | 5/5 | measured | Phase of a DC fast charge | 10 during an active DC fast charge, 1 while it is being prepared, 0 otherwise |  | value 10 checked against the battery current ; value 1 read once, shortly before the current |
| 501D | 1 | 5/5 | measured | Phase of a DC fast charge, third coding | 6 during an active DC fast charge, 1 while it is being prepared, 0 otherwise |  | value 6 checked against the battery current ; value 1 read once, shortly before the current |
| 5023 | 2 | 5/5 | measured | Current supplied by the DC charging station (A) | (raw - 20000)/10 [A], 0 outside an active DC fast charge |  | measured on the station side: above the battery current of the BMS (DADB 229284) by what the auxiliaries draw, much more while the battery is being heated |
| 502C | 2 | 5/5 | measured | Power supplied to the car by the charging infrastructure (kW) | raw/20 [kW] |  | in AC charge: the power the on-board charger draws from the mains (DADD 225011), above what reaches the battery ; in DC fast charge: pack voltage times station current 225023 ; keeps a small value after the end of a DC charge while the plug is in |
| E10A | 2 | 5/5 | measured | 12 V network voltage, other reading (V) | raw x 0.02 [V] |  | same voltage as 22F442 ; a few tenths of a volt below the output of the 14 V converter (DADD 223004) |
| E149 | 2 | 5/5 | measured | Charge active, other coding | 10000 while a charge is active, AC or DC, 0 otherwise |  | checked against the battery current of the BMS ; a command at 100.00 %? (hypothesis on the unit) |
| E14E | 2 | 5/5 | measured | DC fast charge active (first byte) | first byte: 32 during an active DC fast charge, 0 otherwise |  | checked against the battery current of the BMS |
| E14F | 2 | 5/5 | measured | DC fast charge active, other coding | 10000 during an active DC fast charge, 0 otherwise |  | checked against the battery current of the BMS ; a command at 100.00 %, of the DC contactors? (hypothesis) |
| E151 | 2 | 5/5 | measured | DC fast charge active (first byte), second reading | first byte: 32 during an active DC fast charge, 0 otherwise |  | checked against the battery current of the BMS |
| E152 | 2 | 5/5 | measured | DC fast charge active, other coding, second reading | 10000 during an active DC fast charge, 0 otherwise |  | checked against the battery current of the BMS ; always together with 22E14F |
| E187 | 2 | 5/5 | measured | Duty cycle of the charging pilot signal (%) | raw/100 [%] ; between 10 and 85 %, current offered by the wallbox = duty cycle x 0.6 A (IEC 61851-1) ; about 5 % in DC fast charge (digital communication) ; 0 unplugged |  | gives back the pilot current read on the charger (DADD 225032) in one AC charge log and in the full scan ; one wallbox rating seen only ; reads 100 % once a DC charge is over with the plug still in |
| F0D0 | 3 | 5/5 | measured | Vehicle odometer (whole km) | raw [km] |  | equals the odometer copied by the BMS (DADB 22925F) to the kilometre ; moves to the next kilometre a little before 22F4A6, so it can read one more than the dashboard |
| F182 | 10 | 5/5 | source | applicationDataIdentification |  |  | ISO 14229 standard DID |
| F187 | 10 | 5/5 | source | vehicleManufacturerSparePartNumber (part number) | 237D40976R |  | ISO 14229 standard DID |
| F188 | 10 | 5/5 | source | vehicleManufacturerECUSoftwareNumber | 237D52288R |  | ISO 14229 standard DID |
| F18A | 10 | 5/5 | source | systemSupplierIdentifier (supplier) | BOSCH |  | ISO 14229 standard DID |
| F18C | 20 | 5/5 | source | ECUSerialNumber |  |  | ISO 14229 standard DID ; serial number: do not publish it |
| F18E | 10 | 5/5 | source | vehicleManufacturerKitAssemblyPartNumber |  |  | ISO 14229 standard DID |
| F190 | 17 | 5/5 | source | VIN |  |  | ISO 14229 standard DID ; identifies the car: never publish its content |
| F191 | 10 | 5/5 | source | vehicleManufacturerECUHardwareNumber | 237D40975R |  | ISO 14229 standard DID |
| F194 | 10 | 5/5 | source | systemSupplierECUSoftwareNumber | A211 |  | ISO 14229 standard DID |
| F195 | 32 | 5/5 | source | systemSupplierECUSoftwareVersionNumber | 9811 |  | ISO 14229 standard DID |
| F196 | 10 | 5/5 | source | exhaustRegulationOrTypeApprovalNumber | HMLGT7028R |  | ISO 14229 standard DID |
| F197 | 32 | 5/5 | source | systemNameOrEngineType | HPCM-HybridPtCtrl |  | ISO 14229 standard DID |
| F40D | 1 | 5/5 | measured | OBD PID $0D: vehicle speed (km/h) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; whole part of the brake ECU speed (DA2D 224B04) in four logs ; for a finer speed, use 2201F0 |
| F442 | 2 | 5/5 | measured | OBD PID $42: control module voltage (V, raw/1000) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; advances by 0.02 V ; the 12 V network as the supervisor sees it, a few tenths of a volt below the output of the 14 V converter (DADD 223004) |
| F446 | 1 | 5/5 | measured | OBD PID $46: ambient air temperature (°C, raw-40) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; rounding of 2202BD, which is finer ; equal to the outside temperature of the dashboard within one degree |
| F449 | 1 | 5/5 | measured | OBD PID $49: accelerator pedal position D (%, raw/2.55) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; same byte as the Mode 01 PID $49, served by the charger ; the useful travel does not run from 0 to 100 %: for a demand from 0 to 100, see 22029F |
| F44A | 1 | 5/5 | measured | OBD PID $4A: accelerator pedal position E (%, raw/2.55) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; equal to position D (22F449) on two logs |
| F45B | 1 | 5/5 | measured | OBD PID $5B: hybrid/EV battery pack remaining charge (%, raw/2.55) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; rounding of the user state of charge of the BMS (DADB 229002) times 2.55, in four logs ; finer than the Mode 01 PID $5B, served by the BMS and truncated to the percent ; not the state of charge of the dashboard |
| F49A | 6 | 5/5 | measured | OBD PID $9A: hybrid/EV system data (HV voltage and current) | bytes 3-4, unsigned, /64 [V] ; bytes 5-6, signed, /10 [A], positive out of the battery |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; agrees with the BMS voltage and current on steady stretches ; renewed about once per second, about 0.75 s behind the BMS: for the current, prefer DADB 229284 |
| F4A6 | 4 | 5/5 | measured | OBD PID $A6: odometer (km, raw/10) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; equal to the odometer copied by the BMS (DADB 22925F) within 0.2 km ; the dashboard shows its whole part |
| F4B7 | 7 | 5/5 | measured | OBD PID $B7: battery temperatures (°C) | byte 1: support bits ; bytes 2 to 4, raw-40 [°C]: minimum, maximum, average ; then, according to the standard: byte 5 bus bar (not supported on this car), byte 6, raw-40 [°C]: coolant, byte 7: state of the thermal circuit ; bytes 5 to 7 not read live |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; minimum, maximum and average equal DADB 229013, DADB 229014 and DADB 229012 to the whole degree, in three logs |
| F817 | 16 | 5/5 | measured | OBD InfoType $17: vehicle operation data, recent and total distance (km) | 4 words of 4 bytes: recent distance, then total distance, raw/10 [km] ; then recent and total fuel used, at zero on an electric car |  | the recent distance advances like the distance counter 22017D ; it has restarted from zero once ; not the trip meter of the dashboard, whose resets leave it unchanged ; the total agrees with the odometer to about a kilometre in the full scan ; named in the manual of an OBD simulator (Au Group Electronics, tables 2-7 and 4-13) with the same four words |
| 0106 | 1 | 4/5 | measured | Ignition off | 7 off, 0 on |  | inverse of 22E16A, same instants |
| 0116 | 2 | 4/5 | measured | Charge active (first byte) and bit field: ignition, pedals, gear, motion (second byte) | first byte: 1 while a charge is active (AC or DC), 0 otherwise ; second byte, bit field: bit 0 (0x01) ignition off, bit 1 (0x02) accelerator pressed, bit 2 (0x04) brake pressed, bit 3 (0x08) gear engaged (R or D), bit 4 (0x10) car moving |  | first byte checked against the battery current read by the BMS in twelve logs, car at standstill ; at the end of an AC charge it drops with 223050, plug still in ; like it, 1 in one static scan with the battery at its limit ; the bits of the second byte follow the announced ignition, pedal and selector actions ; bit 4 sets as soon as the car creeps ; bit 2 may be set with no press while the supervisor is asleep |
| 012C | 1 | 4/5 | measured | Vehicle wake state | 0 supervisor asleep (car off only, also while charging with the ignition off), 1 awake without being ready, 3 ready to drive |  | the change to 3 does not depend on selecting D ; while it reads 0, other DIDs of this ECU hold a default value: 2201F3 then reads 1, as if the brake were pressed |
| 0159 | 2 | 4/5 | measured | 12 V network voltage, measurement no. 2 (V) | raw/100 [V] | 0x0546 -> 13.5 V | same value as 0129 ; same DID on the inverter ; follows 22F442 and the voltage measured by the adapter at rest, in DC fast charge and in AC charge |
| 015A | 4 | 4/5 | measured | Absolute time since first power-up (min) | raw-0xFF800000 [min] |  | same DID on the inverter, offset by the time elapsed between the two scans ; consistent with DADB 229261 ; +1 per minute in live logging |
| 015B | 4 | 4/5 | measured | Absolute time since first power-up (s) | raw-0x80000000 [s] |  | +1 per second between two reads ; same DID on the inverter with the expected time offset ; changes between two reads ; +1 per second over a 30 min log |
| 0193 | 1 | 4/5 | measured | Ready to drive | 4 ready, 0 otherwise, including ignition on without being ready |  | switches together with 22012C in three logs |
| 01BA | 1 | 4/5 | measured | Ready to drive | 1 ready, 0 otherwise |  | switches together with 22012C ; 220319 is also 1 while charging |
| 01C2 | 1 | 4/5 | measured | Power state | 1 ready to drive, 2 off, 0 ignition on without being ready, or, after some sleeps, ignition off and not switched on since (bit 0 (0x01) ready, bit 1 (0x02) ignition off) |  | follows 22E16A and 220193 through repeated off, ignition and ready cycles in two logs ; agrees with the wake state (22012C) and the ignition state (22E16A) on every read of a road log, a DC fast charge log and an AC charge log, including one phase with ignition on without ready ; reads 0 instead of 2, ignition off, in a deep sleep, and with the car awake but not switched on since (two episodes) ; reads 2 as expected with the supervisor asleep during a charge, and awake again after it ; prefer 2202D3, which tells these cases apart |
| 01E8 | 1 | 4/5 | measured | Ignition on | 1 on, 0 off |  | ignition on and off found in two logs |
| 01EB | 2 | 4/5 | measured | Accelerator pedal, track 1 (raw, unit not established) | raw |  | grows with the pedal position 22F449 in every road log ; non-zero at rest |
| 01EC | 2 | 4/5 | measured | Accelerator pedal, track 2 (raw, unit not established) | raw |  | half of track 1 (2201EB) in ten logs |
| 01EF | 1 | 4/5 | measured | Ignition on without being ready | 3 in that state, 0 otherwise |  | found in every such phase of twelve logs, without exception ; follows 22E16A and 220193 |
| 01F3 | 1 | 4/5 | measured | Brake pedal pressed | 0 released, 1 pressed |  | every announced press found in four logs ; reads 1 with no press while the supervisor is asleep (wake state 22012C at 0) ; 22026A, 22026B, 2203F5 and 2203F7 read released in that state during a charge, but not always otherwise ; some short presses seen by the other brake readings are missing here (cause not settled) |
| 01FA | 1 | 4/5 | measured | Accelerator pedal at end of travel | 1 at full travel, 0 otherwise |  | follows the announced actions in two logs, always together with bit 10 of 220393 ; stays at 0 when the pedal is only partly pressed |
| 020D | 1 | 4/5 | measured | Selector position | 2 = R, 3 = N, 4 = D |  | every announced selector change found in four logs ; reads 3 whenever the car is off or asleep or charging |
| 020F | 1 | 4/5 | measured | Selector position | 1 = R, 2 = N, 3 = D |  | same instants as 22020D |
| 0215 | 1 | 4/5 | measured | Reverse selected | 1 in R, 3 otherwise |  | in R only, in two logs |
| 0219 | 1 | 4/5 | measured | Ready to drive | 1 ready, 0 otherwise |  | switches together with 22012C ; 220319 is also 1 while charging |
| 0256 | 1 | 4/5 | measured | Combined state: ready to drive or charging | 170 ready to drive, 85 AC charge active, 43 DC fast charge active, 0 otherwise |  | switches together with 22012C and in both charge types ; returns to 0 when the charge ends, plug still in, whether it was stopped or the battery is full ; like 223050, still at its charge value (85) in one static scan with the battery at its limit |
| 026A | 1 | 4/5 | measured | Brake pedal pressed | 1 released, 4 pressed, 2 light press or in passing |  | agrees with the pedal state 2201F3 in all but a few of the readings where the two are read together ; while the supervisor is asleep (22012C at 0), reads released during a charge, but pressed with no press in a deep sleep before the ignition was switched on (one episode): read no brake state when 22012C is at 0 |
| 026B | 1 | 4/5 | measured | Brake pedal pressed | 0 released, 1 pressed |  | every announced press found in four logs ; while the supervisor is asleep (22012C at 0), reads released during a charge, but pressed with no press in a deep sleep before the ignition was switched on (one episode): read no brake state when 22012C is at 0 |
| 0272 | 1 | 4/5 | measured | Not ready to drive | 1 ready, 3 otherwise |  | follows 220193 without exception ; a third value appears briefly at the start of an AC charge |
| 0295 | 1 | 4/5 | measured | Accelerator pedal released | 1 foot off the pedal, 0 otherwise |  | agrees with the pedal position 22F449, at rest or not, in twelve logs |
| 0299 | 1 | 4/5 | measured | Powertrain response setting | 0 normal, 1 eco, 2 sport |  | follows the powertrain response chosen in the custom drive mode, not the drive mode itself ; follows the announced changes in three logs, at standstill and on the road ; does not change with the regeneration level |
| 02A8 | 1 | 4/5 | measured | Accelerator pedal travel | raw, 0 at rest to 250 at full travel |  | follows the announced actions in two logs, zero whenever the pedal is at rest ; that is 0.4 % of travel per unit if 250 is full travel ; the scale of 2201F5 is taken from it |
| 02A9 | 1 | 4/5 | measured | Accelerator pedal travel, second track | raw, 0 at rest to 255 at full travel |  | follows the announced actions in two logs, zero whenever the pedal is at rest |
| 02AA | 1 | 4/5 | measured | Accelerator pedal, other scale | raw, 0 at rest to 255 at full travel |  | follows the announced actions in two logs ; rises faster than 2202A8 and 2202A9 and saturates before them |
| 02C6 | 1 | 4/5 | measured | Speed limiter selected | 1 selected, 0 otherwise |  | changes together with 22032C and bit 11 of 220393 ; follows the announced actions in two logs, no change outside them |
| 02D2 | 1 | 4/5 | measured | Hazard lights on | 1 on, 0 off |  | follows the announced hazard lights in three logs |
| 02D3 | 1 | 4/5 | measured | Power state, other coding | 6 ready to drive, 3 ignition on without being ready, 2 off and awake (also in passing at start-up), 0 supervisor asleep, 5 seen around falling asleep and waking in two charge logs |  | follows 22E16A and 220193 through repeated off, ignition and ready cycles in two logs ; agrees with the wake state (22012C) and the ignition state (22E16A) in a road log and two charge logs ; 0 is read with the supervisor asleep, during a charge or before the ignition is switched on ; 5 only in two charge logs |
| 0319 | 1 | 4/5 | measured | Ready to drive, or charge active | 1 ready or charging (AC or DC), 0 otherwise |  | first published as "ready to drive" alone ; 1 in every charging phase of the logs, 0 when the charge is over with the plug still in, stopped or battery full ; like 223050, 1 in one static scan with the battery at its limit |
| 031E | 1 | 4/5 | measured | Driver seat belt unfastened | 0 fastened, 1 unfastened, 2 seen once, unfastened with the door open |  | follows the announced actions in two logs ; does not react to the door alone when the belt is fastened |
| 032C | 1 | 4/5 | measured | Speed limiter selected, other coding | 2 selected, 0 otherwise |  | changes together with 2202C6 ; follows the announced actions in two logs, no change outside them |
| 032F | 1 | 4/5 | measured | Bit field: neutral, brake pedal, cruise control or limiter | bit 4 (0x10) = selector in N, bit 2 (0x04) = brake pedal pressed, bit 0 (0x01) = cruise control or speed limiter selected with the ignition on |  | bit 4 agrees with the selector (22020D) on every read, bit 2 with the brake pedal (2201F3) in four logs ; bit 0 needs a closer definition: on one trip it is set while 220338 and 2202C6 read 0 ; bit 2 may be set with no press while the supervisor is asleep |
| 0330 | 1 | 4/5 | measured | Bit field: parking brake and reverse | bit 4 (0x10) = parking brake applied, bit 1 (0x02) = reverse selected |  | follows 220296 and 220215 in fourteen logs, without exception |
| 0338 | 1 | 4/5 | measured | Cruise control state | 0 off, 3 selected (may stay at 3 after the ignition goes off, 0 after the car has slept), 6 regulating, 4 suspended after regulating, 8 seen in passing when the car becomes ready |  | selected and off follow the announced actions in two logs at standstill ; 6 read only inside the two announced stretches of cruise control, few readings ; 4 after each of them |
| 033E | 1 | 4/5 | measured | Ignition off, and supervisor sleep | 0 ignition on, and at times ignition off with the car awake after a sleep and not switched on since ; 1 ignition off, supervisor awake ; 2 or 3 supervisor asleep |  | follows 22E16A and the wake state 22012C in nine logs ; what tells 2 from 3 is not established ; exception, in three logs: 0 instead of 1 with the ignition off, car awake after a sleep and not switched on since ; in a fourth log it read 1, as expected, in that case ; prefer 22E16A |
| 0349 | 1 | 4/5 | measured | Ready to drive | 2 ready, 0 otherwise |  | switches together with 22012C |
| 034C | 1 | 4/5 | measured | Driver door open | 1 open, 0 closed |  | follows the announced actions in two logs |
| 0390 | 2 | 4/5 | measured | Brake pedal pressed | first byte: 0 released, 0x90 pressed (0xB0 read once), 0x80 light press or in passing ; with the supervisor asleep, 0x10 alone during a charge, 0xB0 in a deep sleep |  | agrees with the pedal state 2201F3 in all but a few of the readings where the two are read together ; while the supervisor is asleep (22012C at 0), reads released during a charge, but pressed with no press in a deep sleep before the ignition was switched on (one episode): read no brake state when 22012C is at 0 |
| 0393 | 2 | 4/5 | measured | Bit field: accelerator end of travel, speed limiter | bit 10 (0x0400) = pedal at end of travel, bit 11 (0x0800) = speed limiter selected |  | follows 2201FA and 2202C6 and the announced actions, in three logs ; the other bits never changed |
| 03F5 | 1 | 4/5 | measured | Brake pedal pressed | 1 released or light press, 4 firmly pressed ; 2 read only with the supervisor asleep |  | agrees with the pedal state 2201F3 in all but a few of the readings where the two are read together ; while the supervisor is asleep (22012C at 0), reads released during a charge, but pressed with no press in a deep sleep before the ignition was switched on (one episode): read no brake state when 22012C is at 0 |
| 03F7 | 1 | 4/5 | measured | Brake pedal pressed | 1 released, 2 pressed |  | agrees with the pedal state 2201F3 in all but a few of the readings where the two are read together ; while the supervisor is asleep (22012C at 0), reads released during a charge, but pressed with no press in a deep sleep before the ignition was switched on (one episode): read no brake state when 22012C is at 0 |
| 0430 | 4 | 4/5 | measured | Time awake, cumulative (s) | raw-0x80000000 [s] |  | one step per second as long as the car is awake, stops during a complete sleep ; same counter as 2230DF and 2230E2 ; zero checked: the total agrees with the whole hours of 22045F to about 1 % |
| 0442 | 1 | 4/5 | measured | Powertrain response setting, other coding | 1 normal, 3 eco, 2 sport |  | changes together with 220299, whose value it gives in another coding ; follows the announced changes in three logs, at standstill and on the road |
| 1086 | 1 | 4/5 | measured | Not ready to drive, other coding | 1 ready, 2 otherwise, 0 instead of 2 after some sleeps, ignition on or off, until the car is ready to drive, and at times in passing at a change of state (bit 0 (0x01) = ready) |  | follows 220193 without exception |
| 309B | 1 | 4/5 | measured | Gear engaged (R or D) | 1 engaged, 0 in N |  | agrees with the selector 22020D on every read of twelve logs |
| 309C | 1 | 4/5 | measured | Selector in N | 1 in N, 0 in R or D |  | inverse of 22309B ; agrees with the selector 22020D on every read of eleven logs |
| 30DC | 2 | 4/5 | measured | Motor speed (rpm), signed | int16 [rpm] |  | equals 22019D minus 32768, in two logs |
| 30DF | 4 | 4/5 | measured | Time awake, cumulative, second reading (s) | raw-0x80000000 [s] |  | same counter as 220430: one step per second as long as the car is awake, stops during a complete sleep ; same zero |
| 30E2 | 4 | 4/5 | measured | Time awake, cumulative, third reading (s) | raw-0x80000000 [s] |  | same counter as 220430: one step per second as long as the car is awake, stops during a complete sleep ; same zero |
| 3186 | 1 | 4/5 | measured | Discharge limit of the V2L set by the driver (%) | raw [%] | 0x32 -> 50 % | follows the two announced changes of that setting, in one log ; the only one to change among the 626 DIDs read in that log, the long ones on their first four bytes only ; constant in the eight other logs that read it, at the value it held before the first change ; whether the V2L stops at that displayed percentage was not tested |
| 318A | 4 | 4/5 | measured | Time awake, cumulative, separate counter (s) | raw-0x80000000 [s] |  | one step per second as long as the car is awake, stops during a complete sleep ; restarts about one second after 220430 at each wake-up ; the total agrees with 220430, and with the whole hours of 22045F, to about 1 % |
| 318B | 4 | 4/5 | measured | Time awake, cumulative, separate counter, second reading (s) | raw-0x80000000 [s] |  | as 22318A |
| 31A7 | 1 | 4/5 | measured | Ignition on | 1 on, 0 off |  | ignition on and off found in two logs |
| 5001 | 2 | 4/5 | measured | Gear engaged (R or D) | 1000 engaged, 0 in N |  | agrees with the selector 22020D on every read of eleven logs |
| 502E | 1 | 4/5 | measured | Charge limit set by the driver, in displayed percent (%) | raw [%] | 0x32 -> 50 % | follows every announced change of the limit, in three logs ; on the scale of the dashboard, not of the user state of charge DADB 229002 |
| E10B | 1 | 4/5 | measured | Brake pedal pressed | 0 released or light press, 1 firmly pressed ; reads 1 while the supervisor is asleep |  | agrees with the pedal state 2201F3 in almost every reading ; differs from it on a light press, which 2201F3 sees and this one does not |
| E16A | 1 | 4/5 | measured | Ignition on | 1 on, 0 off |  | every announced change found ; agrees in eighteen logs, without exception |
| E175 | 2 | 4/5 | measured | Reverse selected | first byte: 32 in R (8192 on two bytes), 0 otherwise |  | in R only, in two logs |
| F0D3 | 3 | 4/5 | measured | Absolute time since first power-up, second reading (min) | raw [min] |  | same clock as 22015A ; +1 per minute in live logging ; the name 'Display_Temperature' found in another database does not apply |
| F400 | 4 | 4/5 | source | OBD PID $00: supported PIDs 01-20 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F403 | 2 | 4/5 | source | OBD PID $03: fuel system status |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; constant, as expected on an electric car ; standard only, not measured |
| F41F | 2 | 4/5 | measured | OBD PID $1F: run time since start (s) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; one step per second while the car is ready |
| F420 | 4 | 4/5 | source | OBD PID $20: supported PIDs 21-40 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F440 | 4 | 4/5 | source | OBD PID $40: supported PIDs 41-60 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F451 | 1 | 4/5 | source | OBD PID $51: fuel type (8 = electric) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; standard only, not measured |
| F460 | 4 | 4/5 | source | OBD PID $60: supported PIDs 61-80 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F461 | 1 | 4/5 | source | OBD PID $61: driver demanded torque (%, raw-125) |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; constant while driving and in every selector position: present but not populated ; standard only, not measured |
| F465 | 2 | 4/5 | source | OBD PID $65: auxiliary inputs/outputs |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; standard only, not measured |
| F480 | 4 | 4/5 | source | OBD PID $80: supported PIDs 81-A0 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F4A0 | 4 | 4/5 | source | OBD PID $A0: supported PIDs A1-C0 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F4A4 | 4 | 4/5 | source | OBD PID $A4: transmission actual gear |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; constant while driving and in every selector position: present but not populated ; standard only, not measured |
| F4B2 | 1 | 4/5 | source | OBD PID $B2: state of health of the traction battery (%) | raw/2.55 [%] |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; populated, with the same value as the Mode 01 PID $B2 served by the BMS ; constant in every log ; standard only, not measured |
| F4B3 | 19 | 4/5 | measured | OBD PID $B3: actual charging power of the HV battery (kW) | bytes 2-3, unsigned, /20 [kW] ; the other fields are known from the standard only |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; power entering the battery during a charge, checked against the BMS in both charge types ; zero while driving, regeneration included |
| F4BE | 10 | 4/5 | source | OBD PID $BE: state of health of the HV battery, system and packs (%) | byte 1: support bits ; byte 2 the system, byte 3 pack A, then the other packs, raw x 0.4 [%], 0xFF absent |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs ; constant in every log ; standard only, not measured |
| F4C0 | 4 | 4/5 | source | OBD PID $C0: supported PIDs C1-E0 |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F4E0 | 4 | 4/5 | source | OBD PID $E0: supported PIDs E1-FF |  |  | UDS mirror (22 F4xx) of the SAE J1979 PIDs |
| F802 | 17 | 4/5 | source | OBD InfoType $02: VIN |  |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) ; identifies the car: never publish its content |
| F804 | 144 | 4/5 | source | OBD InfoType $04: calibration identifiers (CALID) | 237D32290R |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) |
| F806 | 36 | 4/5 | source | OBD InfoType $06: calibration verification numbers (CVN) |  |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) |
| F80A | 20 | 4/5 | source | OBD InfoType $0A: ECU name | PCM-PowertrainCtrl |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) ; a byte that cannot be printed follows PCM |
| F80F | 17 | 4/5 | source | OBD InfoType $0F: type approval number |  |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) ; the content looks like a Renault part reference ; name given by CanZE Zoe Ph2 and by the manual of an OBD simulator, not checked in the standard itself |
| F810 | 1 | 4/5 | source | OBD InfoType $10: protocol identification | 1 OBD on UDS, 2 classic OBD, according to the manual of an OBD simulator |  | UDS mirror (22 F8xx) of the SAE J1979 InfoTypes (service 09) ; name given by CanZE Zoe Ph2 and by the manual of an OBD simulator, not checked in the standard itself |
| F81C | 24 | 4/5 | source | OBD InfoType $1C: plug-in vehicle grid data, energy charged (kWh) | 6 words of 4 bytes: words 5 and 6 = recent and total energy charged, raw/10 [kWh] ; words 1 to 4, specific to plug-in hybrids, at zero |  | equal to 22305F and 223061 to the kilowatt-hour in the full scan, a single read ; named in the manual of an OBD simulator (Au Group Electronics, tables 2-7 and 4-13) with the same six words, the last two being the grid energy into the battery ; source only, not measured |

## Probable (199)

| DID | Bytes | Confidence | Evidence | Meaning | Decoding | Example | Remarks |
|---|---|---|---|---|---|---|---|
| 0118 | 4 | 4/5 | measured | Time spent between about 1.6 and 60 km/h (city driving), recent value | raw x 2 [s], two top bits masked |  | both speed thresholds measured on the road in four logs, about 2 and 60 km/h ; the 1.6 km/h of the name is that of the Californian rules ; same count as word 5 of 22F819 in the full scan ; same definition as city driving in the Californian rules on usage data (13 CCR 1962.5) ; the recent value has restarted from zero once, the total 220119 has not |
| 0119 | 4 | 4/5 | measured | Time spent between about 1.6 and 60 km/h (city driving), total | raw x 2 [s], two top bits masked |  | advances with 220118 ; same count as word 6 of 22F819 in the full scan |
| 011A | 4 | 4/5 | measured | Time ready to drive at standstill, recent value | raw x 2 [s], two top bits masked |  | same count as word 3 of 22F819 in the full scan ; the pedal condition of the Californian definition of idle was not tested |
| 011B | 4 | 4/5 | measured | Time ready to drive at standstill, total | raw x 2 [s], two top bits masked |  | advances with 22011A ; same count as word 4 of 22F819 in the full scan |
| 011C | 4 | 4/5 | measured | Time ready to drive, recent value | raw x 2 [s], two top bits masked |  | advances by one step every two seconds, moving or not, as long as the car is ready ; same count as word 1 of 22F819, in the full scan and in live logs |
| 011D | 4 | 4/5 | measured | Time ready to drive, total | raw x 2 [s], two top bits masked |  | advances with 22011C ; same count as word 2 of 22F819 in the full scan |
| 015C | 2 | 4/5 | measured | Atmospheric pressure, raw voltage of the sensor | raw |  | proportional to the pressure 22038E in nine logs |
| 016F | 4 | 4/5 | measured | Counter of wake-ups after a complete sleep of the car | raw |  | advances only in the intervals where the awake-time counters (220430, 22318A, 22318B) lose time ; not a charge counter |
| 0186 | 1 | 4/5 | measured | Climate system running, or car not ready | 6 when the climate system runs or the car is not ready, 1 when the car is ready and the climate system off |  | follows announced climate and heating actions ; same value for cold and hot air ; not a flag of the climate system alone, since it also reads 6 with the car off |
| 018F | 1 | 4/5 | measured | Climate system running, or car not ready, second reading | 6 when the climate system runs or the car is not ready, 1 when the car is ready and the climate system off (2 in passing) ; 7 sometimes in place of 6 |  | same behaviour as 220186 ; not a flag of the climate system alone ; 7 read in five logs: in passing with the car ready in two of them, from an AC charge to the end of the log, unplugged, in the third, and after an AC charge, unplugged, in two logs of the same morning ; reason not found |
| 01C7 | 40 | 4/5 | measured | History of the last 10 charges: car driven since the previous charge | 10 x 4 bytes, most recent first, int32 + 600000: 1 yes, 0 no |  | the table shifts by one entry at each charge ; agrees with every charge known from the logs ; written when the charge starts |
| 01D3 | 40 | 4/5 | measured | History of the last 10 charges: odometer (km) | 10 x 4 bytes, most recent first, raw-0xFF800000 [km] |  | same quantity as 22306E with another offset ; within one kilometre of the odometer at the known charges ; history of the car: do not publish its content |
| 01D5 | 10 | 4/5 | measured | History of the last 10 charges: user state of charge at the start (%) | 10 x 1 byte, most recent first, raw/2.55 [%] |  | written as soon as the charge starts ; same quantity as 223065, finer |
| 01D7 | 10 | 4/5 | measured | History of the last 10 charges: user state of charge at the end (%) | 10 x 1 byte, most recent first, raw/2.55 [%] |  | written when the charge ends ; same quantity as 22306D, finer |
| 01DB | 40 | 4/5 | measured | History of the last 10 charges: odometer at the start of the charge (km) | 10 x 4 bytes, most recent first, (raw-0xFFFF0001)/10 [km], modulo 2^32 (wrap assumed) |  | written when the charge starts ; within half a kilometre of the odometer for four charges seen in the logs ; same quantity as 2201D3, finer ; some entries read zero or close to it instead, the most recent one included, for a reason not found (seen after an interrupted charge): 2201D3 is safer ; history of the car: do not publish its content |
| 01F5 | 2 | 4/5 | measured | Accelerator pedal position (%) | raw/10 [%], 0 foot off the pedal |  | linear function of pedal track 2 (2201EC) after a small dead zone, in three logs ; scale taken from 2202A8, full travel not read |
| 0262 | 4 | 4/5 | measured | Ready to drive | four bytes at 0xFF when not ready, at 0 when ready |  | no exception in ten logs ; could be a 4-byte quantity that is invalid outside the ready state |
| 026C | 2 | 4/5 | measured | Motor torque, other reading (Nm) | (raw - 20000)/10 [Nm] |  | follows the actual torque 2202A3 at the same scale ; checked in four driving logs, zero at standstill |
| 026D | 1 | 4/5 | measured | Climate compressor stopped | 1 stopped, 0 running |  | agrees with the compressor power 2231B3, zero or not, on every read of nine logs ; its switching every one to three minutes is the cycle of the compressor |
| 029D | 2 | 4/5 | measured | Accelerator pedal, follows track 1 | raw |  | grows with 2201EB in three road logs |
| 029E | 2 | 4/5 | measured | Accelerator pedal, follows track 1, second reading | raw |  | almost equal to 22029D in three road logs |
| 029F | 1 | 4/5 | measured | Driver demand from the accelerator (%) | raw, 0 at rest to 100 at full travel |  | zero with the foot off the pedal and growing with the pedal position 22F449 in every road log ; rises faster than pedal travel at mid-stroke, so probably taken after the pedal map ; the pedal law of each drive mode is not established |
| 02BD | 2 | 4/5 | measured | Outside temperature (°C) | raw x 265/65535 - 60 [°C] |  | same quantity as 22F446, which is its rounding, in six logs ; advances by a quarter of a degree |
| 02C5 | 1 | 4/5 | measured | Cruise control or speed limiter selected, ignition on | 1 selected, 0 otherwise |  | equals bit 0 of 22032F on every read of four logs ; first published as "ignition on", which is wrong: it reads 0 during a long stretch of driving with neither function selected ; needs a closer definition: on one trip it reads 1 while 220338 and 2202C6 read 0, see 22032F |
| 0323 | 2 | 4/5 | measured | Maximum regeneration power allowed, copy of the BMS value (kW) | raw/100 [kW], in steps of 0.25 kW |  | copy of DADB 22900E, whose role and unit come from the source only ; regeneration stayed well below this value in the logs, so nothing shows that it limits |
| 032A | 2 | 4/5 | measured | Traction current, estimated (A) | int16/10 [A], positive in traction, zero without torque |  | within a few percent of the battery current less the 14 V converter and the climate compressor, so part of the losses is left out ; a power in steps of about 35 W is not ruled out |
| 032D | 1 | 4/5 | measured | Supervisor asleep | 4 asleep, 0 awake or ready |  | follows the wake state 22012C in ten logs, car off, charging or not ; the first reading "specific to AC charging" is withdrawn |
| 032E | 1 | 4/5 | measured | Supervisor asleep | 8 asleep, 0 awake or ready |  | follows the wake state 22012C in ten logs, car off, charging or not ; the first reading "specific to AC charging" is withdrawn |
| 039F | 2 | 4/5 | measured | Counter of wake-ups after a complete sleep of the car, 2 bytes | raw |  | advances in the same intervals as 22016F, with one step more in one night ; not a charge counter |
| 03E2 | 1 | 4/5 | measured | Supervisor asleep | 1 asleep, 0 awake or ready |  | follows the wake state 22012C in ten logs, car off, charging or not ; the first reading "specific to AC charging" is withdrawn |
| 03E3 | 1 | 4/5 | measured | Supervisor asleep | 1 asleep, 0 awake or ready |  | follows the wake state 22012C in ten logs, car off, charging or not ; the first reading "specific to AC charging" is withdrawn |
| 03E4 | 1 | 4/5 | measured | Supervisor asleep | 1 asleep, 0 awake or ready |  | follows the wake state 22012C in ten logs, car off, charging or not ; the first reading "specific to AC charging" is withdrawn |
| 03E7 | 1 | 4/5 | measured | Supervisor asleep | 1 asleep, 0 awake or ready |  | follows the wake state 22012C in ten logs, car off, charging or not ; the first reading "specific to AC charging" is withdrawn |
| 03FA | 1 | 4/5 | measured | Supervisor asleep | 1 asleep, 0 awake or ready |  | follows the wake state 22012C in ten logs, car off, charging or not ; the first reading "specific to AC charging" is withdrawn |
| 0401 | 1 | 4/5 | measured | Climate system running (cooling or heating) | 40 running, 10 off |  | follows the announced climate and heating actions ; same value for cold and hot air ; two short drops without an announced action ; which component it reflects is not established |
| 0408 | 1 | 4/5 | measured | Supervisor asleep | 1 asleep, 0 awake or ready |  | follows the wake state 22012C in ten logs, car off, charging or not ; the first reading "specific to AC charging" is withdrawn |
| 0432 | 4 | 4/5 | measured | Time spent in traction (s) | raw-0x80000000 [s] |  | at most one step per second, and only while the motor pulls ; not an energy ; zero assumed to be that of 220430: the total stays below the time ready to drive 22011D |
| 045F | 2 | 4/5 | measured | Time awake, cumulative, whole hours (h) | raw [h] |  | follows 220430 in nine logs |
| 304B | 1 | 4/5 | measured | Charge requested | 1 plugged in while a charge is awaited or active (timer, AC, DC), and in AC until unplugging once the charge is over ; 0 otherwise, also once a DC charge is over with the plug still in |  | one value per phase in every charge log ; to detect a charge in progress, use 223050 |
| 304C | 1 | 4/5 | measured | Temperature of a probe of the AC charging inlet (°C) | raw-40 [°C] |  | follows 22501E and 22501F within one degree in eight logs ; the three move apart from the probes of the DC inlet (225025 to 225027) during a charge |
| 3053 | 1 | 4/5 | measured | AC charge active | 3 during an active AC charge, 0 otherwise, also while waiting for the timer and in DC fast charge |  | one value per phase in every charge log |
| 3054 | 1 | 4/5 | measured | AC charge active, other coding | 7 during an active AC charge, 11 otherwise, also while waiting for the timer and in DC fast charge |  | one value per phase in every charge log |
| 3058 | 1 | 4/5 | measured | Charge flap open | 1 from the opening of the flap to its closing, plugged in or not, 0 flap closed |  | rises with the flap alone, before any plug ; not a charge in progress, as first published |
| 305C | 1 | 4/5 | measured | AC charge active, other coding | 1 during an active AC charge, 4 otherwise, also while waiting for the timer and in DC fast charge |  | one value per phase in every charge log |
| 305D | 1 | 4/5 | measured | AC charge active, other coding | 1 during an active AC charge, 4 otherwise, also while waiting for the timer and in DC fast charge |  | one value per phase in every charge log |
| 3063 | 40 | 4/5 | measured | History of the last 10 charges: start time (min) | 10 x 4 bytes, most recent first, raw [min], on the clock of 22F0D3 (raw) and of 22015A (once decoded) |  | written when the charge ends ; same origin as 223070 ; age of the charge = 22F0D3 minus this value, in minutes ; history of the car: do not publish its content |
| 3064 | 20 | 4/5 | measured | History of the last 10 charges: duration (min) | 10 x 2 bytes, most recent first, raw [min] |  | written when the charge ends ; equals 223070 minus 223063 |
| 3065 | 10 | 4/5 | measured | History of the last 10 charges: user state of charge at the start (%) | 10 x 1 byte, most recent first, raw [%] |  | written when the charge ends ; 2201D5 holds the same quantity, finer and written earlier |
| 3068 | 10 | 4/5 | measured | History of the last 10 charges: warmest battery probe at the start (°C) | 10 x 1 byte, most recent first, raw-40 [°C] |  | written when the charge ends ; the average temperature was tried and does not fit |
| 3069 | 10 | 4/5 | measured | History of the last 10 charges: highest temperature of the inlet used (°C) | 10 x 1 byte, most recent first, raw-40 [°C] |  | written when the charge ends ; highest of 225025 to 225027 in DC fast charge, of 22304C, 22501E and 22501F in AC charge |
| 306B | 20 | 4/5 | measured | History of the last 10 charges: maximum power available (kW) | 10 x 2 bytes, most recent first, raw [kW] |  | written when the charge ends ; highest value of 22502D during the charge: what the station or the wallbox offers, not what the car takes |
| 306C | 20 | 4/5 | measured | History of the last 10 charges: average power available (kW) | 10 x 2 bytes, most recent first, raw [kW] |  | written when the charge ends ; average of 22502D, not the average power delivered, which is lower in DC fast charge |
| 306D | 10 | 4/5 | measured | History of the last 10 charges: user state of charge at the end (%) | 10 x 1 byte, most recent first, raw [%] |  | written when the charge ends ; 2201D7 holds the same quantity, finer |
| 306E | 40 | 4/5 | measured | History of the last 10 charges: odometer (km) | 10 x 4 bytes, most recent first, raw-0x80000000 [km] |  | written when the charge ends ; 2201D3 holds the same quantity with another offset ; history of the car: do not publish its content |
| 3070 | 40 | 4/5 | measured | History of the last 10 charges: end time (min) | 10 x 4 bytes, most recent first, raw [min], on the clock of 22F0D3 (raw) and of 22015A (once decoded) |  | written when the charge ends ; same origin as 223063 ; age of the charge = 22F0D3 minus this value, in minutes ; history of the car: do not publish its content |
| 3072 | 1 | 4/5 | measured | Climate system running (cooling or heating) | 245 running, 25 off, 242 another running state not identified |  | follows the announced climate and heating actions, together with 220401 and 22E157 ; same value for cold and hot air ; 242 is read among others at the start of DC fast charges: a demand of the thermal circuit without cabin climate? (hypothesis) |
| 3075 | 2 | 4/5 | measured | Charge requested (first byte) | first byte: 170 when a charge is requested (22304B at 1), 0 otherwise ; second byte not decoded |  | one value per phase in every charge log |
| 3076 | 1 | 4/5 | measured | Charge requested, second reading | 1 plugged in while a charge is awaited or active, 0 otherwise |  | same value as 22304B in the charge logs that read both ; not read in the log of the end of an AC charge, where 22304B stays at 1 until unplugging |
| 3082 | 1 | 4/5 | measured | Plugged in without an active charge | 1 while waiting for the timer or once a DC charge is over with the plug still in, 0 otherwise |  | one value per phase in every charge log |
| 3083 | 1 | 4/5 | measured | Plug inserted, whatever its type | 1 plugged in, 0 otherwise |  | stays at 1 after the current stops, until the connector is removed ; 0 with the flap open and no plug ; not a charge in progress |
| 3087 | 1 | 4/5 | measured | AC charge active | 1 during an active AC charge, 0 otherwise, also while waiting and in DC fast charge |  | one value per phase in every charge log ; the first reading as an ignition-off state is ruled out |
| 3089 | 1 | 4/5 | measured | Plug inserted, whatever its type, second reading | 1 plugged in, 0 otherwise |  | same value as 223083 in every charge log ; not a charge in progress |
| 308A | 1 | 4/5 | measured | Plugged in without an active charge, second reading | 1 while waiting for the timer or once a DC charge is over with the plug still in, 0 otherwise |  | as 223082 ; also read at 1 for a moment at the start of one DC fast charge |
| 308C | 1 | 4/5 | measured | 2210D4 divided by 100 (role not established) | raw |  | same steps as 2210D4 in ten logs |
| 30A2 | 1 | 4/5 | measured | Progress of the charge | 0 no session, 1 waiting for the timer, 3 charge active with current, 2 charge over with the plug still in, 6 flap open before the plug is seen |  | one value per phase of the charge in every charge log ; 2 also read in AC, with the battery at the limit of the driver and with a full battery, until unplugging ; 6 read once in each of two logs, the only readings made with the flap open (223058) and no plug seen yet (22305A): state of the open flap, or detection of the plug? (hypothesis) |
| 30A3 | 1 | 4/5 | measured | AC charge active, other coding | 4 during an active AC charge, 0 otherwise, also while waiting for the timer and in DC fast charge |  | one value per phase in every charge log |
| 30A4 | 1 | 4/5 | measured | Doors locked recently, not the state of the locks | goes to 1 when the doors lock, back to 0 about two minutes later with the doors still locked ; stays at 1 during charges |  | follows announced locking in two logs and the automatic locking at departure ; 0 does not mean unlocked |
| 30B1 | 4 | 4/5 | measured | Mechanical power of the motor (W) | int32 [W], 100 at rest |  | equals torque 22308F times motor speed (22019D) in five logs, within a few percent ; with torque 2202A3 the agreement is not established (gaps of up to about 20 %) |
| 30B7 | 2 | 4/5 | measured | Electrical power of the thermal circuit (W) | raw x 0.24 [W] |  | compressor and battery heating together ; follows the compressor power 2231B3 and the pace of the heating in nine logs |
| 30BC | 1 | 4/5 | measured | 2210D4 divided by 100, second reading (role not established) | raw |  | same steps as 2210D4 in ten logs |
| 30C4 | 10 | 4/5 | measured | History of the last 10 charges: type | 10 x 1 byte, most recent first: 1 AC, 2 DC, 0 when the car powers a device (V2L) |  | written when the charge ends ; agrees with every charge known from the logs |
| 30D3 | 2 | 4/5 | measured | Counter of charges longer than five minutes | raw |  | one step about five minutes after the start of a charge, AC or DC ; not a number of cells, as first supposed |
| 30EE | 1 | 4/5 | measured | 22E111 divided by 100 (role not established) | raw |  | rounded, checked on four levels ; the first reading as "not ready to drive" is withdrawn |
| 3185 | 1 | 4/5 | measured | Powertrain mode | 0 neither ready nor charging, 1 DC fast charge active, 2 AC charge active, 4 ready to drive |  | one value per phase in every log ; 0 while waiting for the timer, and once an AC charge is over with the plug still in ; like 223050, still at its charge value (2) in one static scan with the battery at its limit |
| 31D3 | 4 | 4/5 | measured | Energy taken by the climate compressor (J) | raw-0x80000000 [J], cumulative counter |  | its pace is the compressor power 2231B3 in eight logs ; zero assumed, by analogy with the awake-time counter 220430 |
| 31D6 | 4 | 4/5 | measured | Energy taken by the battery heating (J) | raw-0x80000000 [J], cumulative counter |  | advances only while the battery coolant is being heated: before and at the start of DC fast charges ; not a charge counter, as first published ; zero assumed, by analogy with the awake-time counter 220430 |
| 31EC | 1 | 4/5 | measured | DC plug inserted | 2 while a DC plug is in, charging or not, 0 otherwise |  | one value per phase in every charge log |
| 5005 | 20 | 4/5 | measured | History of the last 10 charges: average power supplied by the station or the mains (kW) | 10 x 2 bytes, most recent first, raw [kW] |  | written when the charge ends |
| 5006 | 20 | 4/5 | measured | History of the last 10 charges: average power allowed by the battery (kW) | 10 x 2 bytes, most recent first, raw [kW] |  | written when the charge ends ; average of the BMS limit DADB 229018 |
| 5009 | 20 | 4/5 | measured | History of the last 10 charges: charge duration estimated at the start (min) | 10 x 2 bytes, most recent first, raw [min] |  | written as soon as the charge starts, not updated during it ; the only field found that carries the remaining time announced to the driver: equal to it at the start of one charge ; that time ran to 100 % on the dashboard, not to the end of the current (one charge) |
| 501A | 1 | 4/5 | measured | Phase of a DC fast charge, other coding | 6 during an active DC fast charge, 9 charge over with the plug still in, 0 otherwise ; 2 read briefly around the plugging of a DC plug, meaning not established |  | value 9 read at the end of two charges |
| 501B | 1 | 4/5 | measured | DC plug inserted, other coding | 2 while a DC plug is in, charging or not, 1 otherwise |  | one value per phase in every charge log |
| 501E | 1 | 4/5 | measured | Temperature of a probe of the AC charging inlet, second probe (°C) | raw-40 [°C] |  | follows 22501F within one degree in nine logs, and 22304C in the eight that read it ; the three move apart from the probes of the DC inlet during a charge |
| 501F | 1 | 4/5 | measured | Temperature of a probe of the AC charging inlet, third probe (°C) | raw-40 [°C] |  | follows 22501E within one degree in nine logs, and 22304C in the eight that read it ; the three move apart from the probes of the DC inlet during a charge |
| 5025 | 1 | 4/5 | measured | Temperature of a probe of the DC charging inlet (°C) | raw-40 [°C] |  | rises during a DC fast charge, together with 225026 and 225027, in nine logs |
| 5026 | 1 | 4/5 | measured | Temperature of a probe of the DC charging inlet, second probe (°C) | raw-40 [°C] |  | rises during a DC fast charge, together with 225025 and 225027, in nine logs |
| 5027 | 1 | 4/5 | measured | Temperature of a probe of the DC charging inlet, third probe (°C) | raw-40 [°C] |  | rises during a DC fast charge, together with 225025 and 225026, in nine logs |
| 5028 | 2 | 4/5 | measured | Current limit of the DC fast charge (A) | raw [A] ; 0 in AC charge |  | equals the power 22502D divided by the pack voltage 2202C1, in two logs ; keeps its last value for a moment after unplugging ; the role of limit is an assumption |
| 502D | 2 | 4/5 | measured | Power available for the charge (kW) | raw/20 [kW] |  | in AC charge: current announced by the pilot signal times mains voltage ; with a DC plug: follows the limit 225029, level or slightly below ; back to 0 on unplugging ; not a current, as first published |
| E108 | 2 | 4/5 | measured | Atmospheric pressure, second raw reading | raw |  | proportional to the pressure 22038E in nine logs |
| E10D | 2 | 4/5 | measured | Same stepped value as 2210D4, within two units (role not established) | raw |  | same steps as 2210D4 in ten logs |
| E10F | 2 | 4/5 | measured | Ignition state, delayed | second byte: 16 ignition on, 18 from about 30 s after ignition off, back to 16 when the ignition returns |  | short ignition cuts of a few seconds do not change it ; seen in three logs ; 16 also after some sleeps, ignition off and not switched on since: in one log it moved to 18 within about a minute without any new cut, in two logs of the same morning it stayed at 16 for more than six minutes ; after the sleeps of two charge logs it stayed at 18 ; reason not established |
| E11B | 2 | 4/5 | measured | Refrigerant pressure, raw voltage of a sensor | raw |  | rises when the climate compressor runs (2231B3), steady low level with the circuit at rest, in nine logs |
| E138 | 1 | 4/5 | measured | Ignition state, delayed, other coding | 5 ignition on, 6 from about 30 s after ignition off, back to 5 when the ignition returns |  | changes together with 22E10F, in three logs ; like it, 5 also after some sleeps, ignition off and not switched on since: see 22E10F |
| E13B | 4 | 4/5 | measured | Timer (s) | raw [s], origin unknown |  | one step per second while the car is ready, in three logs ; when it restarts is not known |
| E13C | 4 | 4/5 | measured | Timer, second reading (s) | raw [s], origin unknown |  | one step per second while the car is ready, in three logs ; when it restarts is not known |
| E13D | 2 | 4/5 | measured | Raw voltage of a temperature probe of the AC charging inlet | raw, falls when the inlet warms up |  | moves with the probe temperatures 22304C, 22501E and 22501F in nine logs ; isolated aberrant readings |
| E13E | 2 | 4/5 | measured | Raw voltage of a temperature probe of the AC charging inlet, second probe | raw, falls when the inlet warms up |  | moves with the probe temperatures 22304C, 22501E and 22501F in nine logs |
| E13F | 2 | 4/5 | measured | Raw voltage of a temperature probe of the AC charging inlet, third probe | raw, falls when the inlet warms up |  | moves with the probe temperatures 22304C, 22501E and 22501F in nine logs |
| E140 | 2 | 4/5 | measured | Raw voltage of a temperature probe of the AC charging inlet, fourth reading | raw, falls when the inlet warms up |  | moves with the probe temperatures 22304C, 22501E and 22501F in nine logs |
| E141 | 4 | 4/5 | measured | Charge requested (third byte) | third byte: 78 when a charge is requested (22304B at 1), 0 otherwise ; other bytes not decoded |  | agrees with 22304B on every read of nine logs |
| E142 | 2 | 4/5 | measured | Charge phase (first byte) | first byte: 14 no charge (13 at times), 48 waiting for the timer, 54 AC charge active, 53 DC fast charge active ; the two bytes form a single number that moves in small steps |  | 53 and 54 steady through every charge logged ; 48 is also read just before a DC fast charge starts, and in AC with 223050 at 1 and the battery at its limit (full scan): it does not prove that the timer is awaited ; 45 read once just before an AC charge |
| E143 | 2 | 4/5 | measured | Raw voltage of a temperature probe of the DC charging inlet | raw, falls when the inlet warms up |  | moves with the probe temperatures 225025, 225026 and 225027 in nine logs |
| E144 | 2 | 4/5 | measured | Raw voltage of a temperature probe of the DC charging inlet, second probe | raw, falls when the inlet warms up |  | moves with the probe temperatures 225025, 225026 and 225027 in nine logs |
| E145 | 2 | 4/5 | measured | Charge phase, other coding (first byte) | first byte: 45 or 46, at times 43, 44 or 47, with no notable charging current (no charge, waiting, charge over), 51 or 52 AC charge active, 26 DC fast charge active (24 just before one started) ; the two bytes form a single number that moves in small steps, hence the neighbouring values |  | the groups of values stay apart in every charge log, but the first byte moves between neighbours within a phase ; 46 is also read in AC with the battery at its limit (full scan): it probably follows the current rather than the state |
| E146 | 2 | 4/5 | measured | Charge flap open (first byte) | first byte: 32 with the flap open, plugged in or not, 0 otherwise |  | follows 223058 in every charge log |
| E147 | 2 | 4/5 | measured | Charge flap open, other coding | 10000 with the flap open, plugged in or not, 0 otherwise |  | follows 223058 in every charge log ; a command at 100.00 %? (hypothesis on the unit) |
| E14A | 1 | 4/5 | measured | No plug inserted | 1 without a plug, flap open or not, 0 plugged in, AC or DC |  | inverse of 223083 in every charge log |
| E157 | 2 | 4/5 | measured | Climate system running (cooling or heating) | 9599 running, 999 off, 9499 when 223072 reads 242 (another running state not identified) |  | follows the announced climate and heating actions, together with 220401 and 223072 ; a few fixed steps, the same for cold and hot air: not a measured power |
| E177 | 1 | 4/5 | measured | Charge flap open, second reading | 1 flap open or plugged in, 0 flap closed |  | same value as 223058 ; rose before it in one AC charge ; not a charge in progress |
| E17A | 2 | 4/5 | measured | Supervisor asleep (first byte) | first byte: 55 asleep, 29 awake or ready ; second byte not decoded |  | follows the wake state 22012C in ten logs |
| E17B | 2 | 4/5 | measured | Supervisor asleep (first byte), second reading | first byte: 55 asleep, 29 awake or ready ; second byte not decoded |  | follows the wake state 22012C in ten logs |
| E17D | 2 | 4/5 | measured | Supervisor asleep (first byte), third reading | first byte: 55 asleep, 29 awake or ready ; second byte not decoded |  | follows the wake state 22012C in ten logs |
| E17E | 2 | 4/5 | measured | Supervisor asleep (first byte), other coding | first byte: 55 asleep, 56 awake or ready ; second byte not decoded |  | follows the wake state 22012C in ten logs |
| E185 | 2 | 4/5 | measured | Plug inserted, and its type (first byte) | first byte: 97 no plug, 64 AC plug, 78 or 79 DC plug ; second byte not decoded |  | steady in each phase of every charge log |
| F010 | 16 | 4/5 | source | Fingerprint (programming fingerprint) |  |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) ; may hold part of a serial number: do not publish its content |
| F011 | 10 | 4/5 | source | IndexSrvData (name of the ECU diagnostic database) | RBOSCHEVC3 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F012 | 10 | 4/5 | source | Manufacturer software number (Ref C) | 237D32290R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F0D1 | 1 | 4/5 | source | Cycle count (fault-related counter) |  |  | DID common to Renault ECUs (CanZE Zoe Ph2 name) ; a counter, not identification data ; source only, not measured |
| F1A0 | 1 | 4/5 | source | diagnosticVersion | 21 |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A1 | 10 | 4/5 | source | Part number (Nissan variant) | 237D40976R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F1A2 | 10 | 4/5 | source | Configuration file reference | 237D32101R |  | identification DID common to Renault ECUs (CanZE Zoe Ph2 name) |
| F819 | 24 | 4/5 | measured | InfoType $19: usage times (s) | 6 words of 4 bytes, raw [s]: time ready to drive (recent, total), time ready at standstill (recent, total), city driving time (recent, total) |  | first word checked live against 22011C ; words 2 to 6 equal 22011D, 22011A, 22011B, 220118 and 220119 in the full scan, a single read ; same list as the Californian rules on usage data (13 CCR 1962.5) ; no source read names this InfoType |
| 0189 | 2 | 3/5 | measured | Refrigerant pressure, computed (unit not established) | raw |  | varies with the raw sensor value 22E11B in nine logs |
| 0197 | 2 | 3/5 | measured | Second torque limit, above the published motor torque (nature not established) | (raw - 10240)/10 [Nm]? |  | flat at low motor speed, then decreasing ; same curve as 220198 at another scale ; 10240 when the car is not ready ; not a copy of the discharge limit of the BMS (DADB 22900F) |
| 0198 | 2 | 3/5 | measured | Second torque limit, other scale (nature not established) | (raw - 32768)/32 [Nm]? |  | same quantity as 220197 in three logs |
| 019F | 2 | 3/5 | measured | Motor torque, other reading? (Nm) | (raw - 10240)/10 [Nm]? |  | signed quantity centred on 10240 that grows with the longitudinal acceleration ; agrees with the actual torque 2202A3 less closely than 22026C and 22308F do: not settled |
| 01A3 | 1 | 3/5 | measured | Quantity tied to the temperature of the power electronics (nature not established) | raw |  | varies in the same direction as 220259 in eleven logs ; a cooling request? (hypothesis) |
| 01BF | 2 | 3/5 | measured | Third torque limit, below the published motor torque (nature not established) | (raw - 32768)/32 [Nm]? |  | flat at low motor speed, then decreasing ; the same in every driving mode and at every regeneration level ; the actual torque 2202A3 can exceed it: not a cap on the instantaneous traction torque |
| 01CE | 20 | 3/5 | measured | History of the last 10 charges: energy recovered by braking since the previous charge (kWh) | 10 x 2 bytes, most recent first, (5100 - raw) x 0.05 [kWh] |  | written when the charge starts ; sign and order of magnitude checked against the motor power integrated between two charges, step known to about 10 % only |
| 01D0 | 20 | 3/5 | measured | History of the last 10 charges: energy spent on traction since the previous charge (kWh) | 10 x 2 bytes, most recent first, (raw - 5100) x 0.05 [kWh] |  | written when the charge starts ; sign and order of magnitude checked against the motor power integrated between two charges, step known to about 10 % only |
| 01DD | 2 | 3/5 | measured | Third torque limit, second reading (nature not established) | (raw - 32768)/32 [Nm]? |  | same value as 2201BF ; not a copy of the regeneration limit of the BMS (DADB 22900E) |
| 025D | 4 | 3/5 | measured | Changes at the same time as 22E111 (coding not established) | raw |  | simultaneity checked in eight logs ; the four bytes are not decoded |
| 0292 | 1 | 3/5 | measured | Indicator from 0 to 100 tied to 2202C8 (nature not established) | raw |  | varies in the same direction as 2202C8 in ten logs ; drops with it on hard accelerations |
| 02A1 | 2 | 3/5 | measured | Torque requested by the accelerator (Nm) | (raw - 20000)/10 [Nm] |  | follows 223066 while driving, in one road log, not the actual torque (2202A3) ; to be ignored at standstill, where it can keep an old value |
| 02A2 | 2 | 3/5 | measured | Quantity tied to braking (nature and unit not established) | raw, second byte |  | grows with the brake pressure read on the brake ECU (DA2D 224B0E), on one trip |
| 0355 | 1 | 3/5 | measured | General conditions of a driving cycle met since start-up | 1 met, 0 not met ; back to 0 at the next start |  | sets after ten minutes since start-up and about five minutes above 40 km/h, the usual on-board diagnostics thresholds ; agrees with four trips |
| 03DC | 42 | 3/5 | measured | Counter of reverse selections (first four bytes) | bytes 1 to 4: raw ; the rest of the response is not decoded |  | one step at each selection of R in ten logs, no step otherwise ; few events |
| 0433 | 4 | 3/5 | measured | Average speed since the origin or an old reset (km/h) | raw/100 [km/h] |  | rises when the car drives faster than this average and falls otherwise, as distance over moving time does |
| 10D4 | 2 | 3/5 | measured | Stepped value, probably of the thermal circuit (role not established) | raw ; car ready: 3000 at low speed, 8000 above about 31 km/h, back to 3000 near 28 km/h ; 8000 also at standstill at the start of a DC fast charge, while the battery is heated, and once just after a route to a charging station was started ; while 22308B reads 0: 3500 charging, 1312 plugged in without charging and for a few minutes before and after a DC fast charge ; 1000 supervisor asleep |  | speed threshold checked with two speed readings ; limit or setpoint: maximum speed of a compressor or fan, lowered at low speed? (hypothesis) |
| 308B | 1 | 3/5 | measured | Follows the stepped value 2210D4 (role not established) | 15 when 2210D4 reads 3000 or 8000, 0 when it reads 1312 or 3500 |  | no exception in eight logs ; 0 while plugged in without battery heating, and for a few minutes before and after a DC fast charge ; lower bound of the same limit? (hypothesis) |
| 308F | 2 | 3/5 | measured | Motor torque, other reading (Nm) | int16/10 [Nm] |  | follows the actual torque 2202A3 at the same scale ; only one log reads both together |
| 30B2 | 1 | 3/5 | measured | Same value as DADD 22501F: slow thermal quantity of the charger (unit not established) | raw |  | within one unit of DADD 22501F in two logs |
| 30BD | 16 | 3/5 | measured | Distance driven per speed band (km) | 4 x 4 bytes, raw-0x80000000 [km] |  | first band: below about 35 km/h ; the other thresholds are not known ; only the first counter was followed on the road, the three others were read in two surveys, in which the four add up to the odometer (22F4A6) within one kilometre |
| 30CF | 2 | 3/5 | measured | Counter of DC fast charges started | raw |  | one step at the start of each DC fast charge read, none in AC charge or while driving ; few events |
| 30D0 | 2 | 3/5 | measured | Counter of DC fast charges completed | raw |  | one step at the end of each DC fast charge read, where 2230CF counts the starts ; few events |
| 31CB | 1 | 3/5 | measured | Demand to the thermal circuit | 0 ignition off and climate system off, 208 climate system running, 133 at the start of a DC fast charge |  | only the value 0 is checked, in nine logs ; the role of 208 and 133 comes from few readings |
| 31D0 | 1 | 3/5 | measured | Car has been ready since the last wake-up of the supervisor | 0, then 2 from the first time the car is ready ; back to 0 when the supervisor falls asleep |  | few events, two of each kind |
| 31D8 | 2 | 3/5 | measured | Counter of ready-to-drive starts | raw |  | one step each time the car becomes ready, none otherwise ; few events |
| 5003 | 40 | 3/5 | measured | History of the last 10 events of the AC inlet: time (min) | 10 x 4 bytes, raw [min], on the clock of 22F0D3 as 223063 is |  | plug-ins and scheduled starts are among the events ; not every plug-in is there: a short one without a charge was missing ; the full list of events is not known ; for the last plug-in, read 225004, which may also hold another event ; history of the car: do not publish its content |
| 5004 | 40 | 3/5 | measured | Time of the last plug-in, AC or DC, or of another event of the inlet? (min) | first 4 bytes, raw [min], on the clock of 22F0D3 as 223063 is ; the nine other entries were at zero in the scan |  | one step at each plug-in read, none otherwise ; one exception: after a full charge, an instant between the end of the charge and the unplugging, with no plug-in then |
| 5007 | 20 | 3/5 | measured | History of the last 10 charges: maximum power of the on-board charger (kW)? | 10 x 2 bytes, most recent first: 7 single-phase AC, 11 three-phase AC, 0 DC |  | written when the charge ends ; reading 7 and 11 as kilowatts is an assumption |
| 5015 | 1 | 3/5 | measured | State of the charging inlet: plug unlocked? | 0 or 1 ; 1 with the flap open and no plug, then during part of the charge and from its end until unplugging |  | same state as 22E153, 22E154 and 22E155 in nine logs ; the role is an assumption |
| 5024 | 2 | 3/5 | measured | Parameter of the DC fast charge session (nature and unit not established) | 412 while a DC plug is in, 0 otherwise |  | same value at two different stations ; a voltage limit in volts? (hypothesis) |
| E111 | 2 | 3/5 | measured | Second stepped value, probably of the thermal circuit (role not established) | raw ; car ready, at low speed: 2999 in D or R, 3046 in N ; 3499 above about 31 km/h, while charging and with the ignition off ; 999 supervisor asleep |  | speed threshold checked with two speed readings ; stayed on the low level at any speed during battery heating, in one log ; limit or setpoint (hypothesis) |
| E14D | 1 | 3/5 | measured | Low-speed state (role not established) | 1 at standstill and low speed, 0 while driving and while a DC fast charge current flows |  | hysteresis: goes to 0 between about 20 and 26 km/h when accelerating, back to 1 near 10 km/h when slowing down |
| E150 | 1 | 3/5 | measured | Low-speed state, second reading (role not established) | 1 at standstill and low speed, 0 while driving and while a DC fast charge current flows |  | same behaviour as 22E14D |
| E153 | 2 | 3/5 | measured | State of the charging inlet: plug unlocked? | 8192 or 0 ; non-zero with the flap open and no plug, then during part of the charge and from its end until unplugging |  | same state as 225015, 22E154 and 22E155 in nine logs ; the role is an assumption |
| E154 | 2 | 3/5 | measured | State of the charging inlet: plug unlocked? | 10000 or 0 ; non-zero with the flap open and no plug, then during part of the charge and from its end until unplugging |  | same state as 225015, 22E153 and 22E155 in nine logs ; the role is an assumption |
| E155 | 2 | 3/5 | measured | State of the charging inlet: plug unlocked? | 8192 or 0 ; non-zero with the flap open and no plug, then during part of the charge and from its end until unplugging |  | same state as 225015, 22E153 and 22E154 in nine logs ; the role is an assumption |
| E179 | 2 | 3/5 | measured | Raw voltage that changes level with the wake state (role not established) | raw |  | one level with the supervisor awake, a lower one asleep, in nine logs ; neither a temperature nor the 12 V voltage |
| E17C | 2 | 3/5 | measured | Raw voltage that changes level with the wake state, second reading (role not established) | raw |  | same levels as 22E179 in nine logs |
| F816 | 32 | 3/5 | measured | OBD InfoType $16: counter of ready-to-drive starts (first four bytes) | first word of 4 bytes: raw ; the rest is not decoded |  | one step each time the car becomes ready ; quick restarts seem not to be counted, unlike 2231D8 ; few events ; no source read names this InfoType |
| F81D | 32 | 3/5 | measured | InfoType $1D: time ready to drive with the climate system off (first word, s) | first word of 4 bytes: raw [s] ; the others are not decoded |  | no increase while the climate system runs ; no source read names this InfoType |
| F896 | 8 | 3/5 | measured | OBD InfoType $96: counter of ready-to-drive starts (first four bytes) | first word of 4 bytes: raw ; the rest is not decoded |  | same steps as 22F816 ; few events ; no source read names this InfoType |
| 012E | 2 | 2/5 | hypothesis | Another voltage setpoint of the 14 V network? (V) | raw/100 [V] |  | round values, higher while charging ; the converter output (DADD 223004) does not always follow it, unlike 22012B |
| 012F | 1 | 2/5 | hypothesis | State tied to the sleep of the supervisor around an AC charge? | 4 almost always, AC charge with the supervisor awake included ; 0 read only with the supervisor asleep, during an AC charge or in the minutes before it |  | changes only in the AC charge logs, but cannot be used to recognise an AC charge ; constant through repeated off, ignition and ready cycles in two logs, which rules out the ignition-off reading ; did not change during a DC fast charge with the supervisor asleep ; in the second AC charge log, changes during two of the supervisor sleep periods, the first one before the charge, and returns afterwards |
| 0181 | 1 | 2/5 | hypothesis | State seen during an AC charge (nature not established) | 1 read during one AC charge, in the full scan and once after an AC charge, unplugged, 0 otherwise, DC fast charge included |  | stayed at 0 all through another AC charge log: not a marker of AC charging ; few readings |
| 0196 | 2 | 2/5 | hypothesis | Temperature of a traction part? (°C) | raw x 0.00736 - 92 [°C]? |  | rises while driving ; with this scale, every value seen falls on a whole degree ; equal to DADF 227010 (raw-40) each time both were read together, twice while warm ; exactly 0 °C after the car has slept, until the ignition is on: a default value ; part unknown ; not the 12 V network voltage |
| 01C5 | 20 | 2/5 | hypothesis | History of the last 10 charges: energy of the auxiliaries since the previous charge (kWh)? | 10 x 2 bytes, most recent first, raw-15000 [kWh]? |  | thermal circuit or 14 V converter: both readings remain possible ; written when the charge starts |
| 0265 | 1 | 2/5 | hypothesis | State that partly follows the sleep of the supervisor | 1 most of the time ; 0 in almost every reading with the supervisor asleep, and at times with it awake |  | in a DC fast charge log, goes to 0 more than a minute after the wake state (22012C), and returns to 1 only some time after the supervisor wakes ; first seen during AC charging, hence the earlier reading "specific to AC charging", withdrawn ; constant through repeated off, ignition and ready cycles, in which the supervisor does not go to sleep ; stayed at 0 with the supervisor awake in most readings of an AC charge, and for a moment in a DC fast charge: depends on something other than the sleep |
| 02A6 | 1 | 2/5 | hypothesis | Last mode of the car? | 4 once the car has been ready, 2 since an AC plug was inserted, 1 since a DC plug was inserted ; 0, 1 or 2 with the supervisor asleep |  | keeps its value afterwards, so its value at rest depends on what came before |
| 02C8 | 1 | 2/5 | hypothesis | Indicator from 0 to 100 tied to the power demand? | raw |  | 100 at standstill and at a steady pace, drops within seconds on hard accelerations, recovers in tens of seconds, lower ceiling at high speed |
| 305B | 1 | 2/5 | hypothesis | DC fast charge over, plug still in? | 1 in that phase, 0 in all the others |  | read at the end of two DC fast charges |
| 3073 | 1 | 2/5 | hypothesis | Heating of the battery coolant running? | 100 running, 0 otherwise |  | read at 100 in three stretches only, each with the battery coolant warming up: on the way to a DC station set in the navigation, and at the start of DC fast charges |
| 308D | 10 | 2/5 | hypothesis | History of the last 10 charges: cause of the end? | 10 x 1 byte, most recent first: 1 limit reached, a full battery included, 3 stopped by the driver, 8 interruption or unplugging, 2 seen once, unexplained |  | read against the few charges whose end is known |
| 31D2 | 1 | 2/5 | hypothesis | State related to the driver seat belt | 2 at rest, 1 around belt actions |  | changed once without 22031E changing |
| 5008 | 10 | 2/5 | hypothesis | History of the last 10 charges: flag, stop wanted by the driver? | 10 x 1 byte, most recent first: 1 on some charges, 0 on the others |  | reads 1 exactly when 22308D reads 2 or 3 |
| 5029 | 2 | 2/5 | hypothesis | Power limit of the DC fast charge (kW)? | raw/20 [kW] ; 0 in AC charge |  | high at the opening of the session, then steps down by 5 kW towards the actual power and stays above it ; keeps its last value after unplugging ; a power, not a current as first published ; the role of limit is an assumption |
| 502A | 2 | 2/5 | hypothesis | Parameter of the DC fast charge session? | 462 from the start of a DC fast charge, kept after unplugging ; 0 before |  | nature and unit not established |
| E176 | 2 | 2/5 | hypothesis | Raw voltage of a temperature probe of the thermal circuit? | raw, falls when the probe warms up? |  | falls while the climate compressor or the battery heating work, rises slowly otherwise |
| F013 | 10 | 2/5 | hypothesis | Secondary Operational Reference |  |  | same DID named in CanZE on nine ECUs of the Zoe, with the same length ; blank here, so not testable |
| F0A5 | 1 | 2/5 | hypothesis | FOTA cancel counter |  |  | same DID named in CanZE (LBC2) ; constant in every log: not testable |
| F88B | 8 | 2/5 | hypothesis | InfoType $8B: usage counter, recent and total (quantity not established) | 2 words of 4 bytes, raw |  | the total equals 2231D9 in the full scan ; no source read names this InfoType |
| F8A2 | 8 | 2/5 | hypothesis | OBD InfoType $A2 (content not decoded) |  |  | F8xx range mirrors the OBD InfoTypes ; no source read names this one |
| F8A5 | 1 | 2/5 | hypothesis | OBD InfoType $A5 (content not decoded) |  |  | F8xx range mirrors the OBD InfoTypes ; no source read names this one |
| F8A6 | 2 | 2/5 | hypothesis | OBD InfoType $A6 (content not decoded) |  |  | F8xx range mirrors the OBD InfoTypes ; no source read names this one |
| F8A7 | 2 | 2/5 | hypothesis | OBD InfoType $A7 (content not decoded) |  |  | F8xx range mirrors the OBD InfoTypes ; no source read names this one |
| 02A7 | 1 | 1/5 | hypothesis | State related to cruise control? | 0, and 1 once |  | a single change in the logs |
| 0339 | 2 | 1/5 | hypothesis | Setpoint related to cruise control? | int16, -20000 at rest |  | another value read once only |
| 0386 | 1 | 1/5 | hypothesis | Transient event of the driver-assistance control | 0, non-zero during one read cycle |  | non-zero for one cycle when cruise control or the limiter is switched, in two logs |
| 03F0 | 1 | 1/5 | hypothesis | State related to cruise control? | 0, and 1 once |  | a single change in the logs |
| 03F2 | 1 | 1/5 | hypothesis | Transient event of the driver-assistance control | 0, non-zero during one read cycle |  | non-zero for one cycle when cruise control or the limiter is switched, in two logs |
| 123F | 1 | 1/5 | hypothesis | Heating request? | raw |  | non-zero with heating at maximum in one log, and once without an announced action |
| 3042 | 2 | 1/5 | hypothesis | Counter related to AC charges? | raw |  | one step at the start of an AC charge, none in DC fast charge ; but several steps during one night with a single known start ; not a battery current, as other Renault data would suggest |
| 306A | 10 | 1/5 | hypothesis | History of the last 10 charges: temperature (°C), other sensor | 10 x 1 byte, most recent first, raw-40 [°C] |  | all 0x28, the rest value of the neighbouring tables |
| 31CE | 2 | 1/5 | hypothesis | Power of the cabin heating? | raw |  | few readings with the heating on |
| 31D5 | 4 | 1/5 | hypothesis | Energy taken by the cabin heating (J)? | raw-0x80000000 [J]?, cumulative counter |  | sits next to the energy counters 2231D3, 2231D4 and 2231D6 ; few readings with the heating on ; zero assumed, by analogy with the awake-time counter 220430 |
| 31EA | 4 | 1/5 | hypothesis | Counter related to the driver leaving the car at the end of a trip? | raw |  | few events |

## Unknown (658)

| DID | Bytes | Remarks |
|---|---|---|
| 0107 | 1 | constant in the 8 live logs that read it |
| 0108 | 1 | constant in the 8 live logs that read it |
| 0117 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 012A | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0130 | 2 | constant in the 8 live logs that read it |
| 0131 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0132 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0133 | 1 | constant in the 8 live logs that read it |
| 0134 | 1 | constant in the 8 live logs that read it |
| 0137 | 1 | constant in the 8 live logs that read it |
| 013E | 2 | constant in the 8 live logs that read it |
| 013F | 1 | constant in the 8 live logs that read it |
| 0153 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0154 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0155 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0158 | 1 | constant in the 8 live logs that read it |
| 015D | 2 | constant in every situation: not a 12 V network measurement ; constant in the 8 live logs that read it |
| 015E | 2 | changes in live logs, for a reason not found |
| 015F | 2 | constant in the 8 live logs that read it |
| 0170 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0174 | 2 | changes in live logs, for a reason not found |
| 0178 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0179 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 017A | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 017B | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 017C | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 017E | 1 | constant in the 8 live logs that read it |
| 0182 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0183 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0184 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0185 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0187 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 018A | 4 | constant in the 8 live logs that read it |
| 018B | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 018C | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 018D | 2 | constant in the 8 live logs that read it |
| 018E | 2 | all 0xFF ; constant in the 8 live logs that read it |
| 0190 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0191 | 1 | constant in the 8 live logs that read it |
| 0192 | 1 | constant in the 8 live logs that read it |
| 0194 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0195 | 1 | constant in the 8 live logs that read it |
| 0199 | 2 | constant in the 8 live logs that read it |
| 019A | 2 | constant in the 8 live logs that read it |
| 019B | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 019C | 2 | constant in the 8 live logs that read it |
| 019E | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 01A2 | 4 | constant in the 8 live logs that read it |
| 01A4 | 1 | constant in the 8 live logs that read it |
| 01A5 | 1 | constant in the 8 live logs that read it |
| 01A6 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 01A7 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 01A8 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 01A9 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 01AA | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 01AB | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 01AC | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 01AD | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 01AE | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 01AF | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 01B0 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 01B1 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 01B2 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 01B3 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 01B4 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 01B5 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 01B6 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 01B7 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 01B8 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 01C3 | 1 | constant in the 8 live logs that read it |
| 01C4 | 4 | constant in the 8 live logs that read it |
| 01C6 | 120 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 01C8 | 2 | changes in live logs, for a reason not found |
| 01C9 | 120 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 01CA | 20 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 01CB | 60 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 01CC | 20 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 01CD | 60 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 01CF | 60 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 01D1 | 60 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 01D2 | 120 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 01D4 | 120 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 01D6 | 30 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 01D8 | 30 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 01D9 | 40 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 01DA | 120 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 01DC | 120 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 01E3 | 10 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 01E4 | 40 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 01E7 | 10 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 01E9 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 01EA | 2 | constant in the 8 live logs that read it |
| 01ED | 2 | constant in the 8 live logs that read it |
| 01EE | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 01FB | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0204 | 1 | constant in the 8 live logs that read it |
| 0205 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 020C | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0210 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0217 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 021B | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 021C | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 021D | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0223 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0239 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 023B | 1 | constant in the 8 live logs that read it |
| 023E | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 023F | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0241 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0242 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0243 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0244 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0245 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0246 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0247 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0249 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 024A | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0257 | 4 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0258 | 2 | constant in the 8 live logs that read it |
| 025E | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 025F | 1 | constant in the 8 live logs that read it |
| 0261 | 1 | constant in the 8 live logs that read it |
| 0264 | 1 | constant in the 8 live logs that read it |
| 0266 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0267 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0269 | 4 | constant in the 8 live logs that read it |
| 026E | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0270 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0271 | 1 | constant in the 8 live logs that read it |
| 0273 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0274 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0275 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0276 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0277 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0278 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0279 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 027A | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0283 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0284 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0285 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0286 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0287 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0288 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0289 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 028A | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 028B | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 028C | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 028D | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0293 | 1 | changes in live logs, for a reason not found |
| 02C2 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 02C3 | 1 | constant in the 8 live logs that read it |
| 02C4 | 1 | constant in the 8 live logs that read it |
| 02C7 | 1 | constant in the 8 live logs that read it |
| 02CA | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 02CC | 1 | constant in the 8 live logs that read it |
| 02CD | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 02CE | 1 | constant in the 8 live logs that read it |
| 02CF | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 02D4 | 1 | constant in the 8 live logs that read it |
| 02D5 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0317 | 1 | constant in the 8 live logs that read it |
| 0318 | 1 | constant in the 8 live logs that read it |
| 031A | 1 | constant in the 8 live logs that read it |
| 0325 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0327 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0328 | 1 | constant in the 8 live logs that read it |
| 0329 | 1 | constant in the 8 live logs that read it |
| 032B | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0331 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0332 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0333 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0334 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0335 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0336 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0337 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 033A | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 033B | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 033C | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 033D | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 033F | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0341 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0342 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0343 | 1 | constant in the 8 live logs that read it |
| 0344 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0345 | 1 | constant in the 8 live logs that read it |
| 0346 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0347 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0348 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 034D | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 034F | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0356 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0357 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0358 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0359 | 4 | constant in the 8 live logs that read it |
| 035A | 20 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 035B | 4 | constant in the 8 live logs that read it |
| 035C | 6 | first 4 bytes constant in the 8 live logs that read it |
| 035F | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0361 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0362 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0363 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0364 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0365 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0366 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0367 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0368 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0369 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 036A | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 036B | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 036C | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 036D | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 036E | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 036F | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0370 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0371 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0372 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0373 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0374 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0375 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0376 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0377 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0378 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0379 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 037A | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0381 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0382 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0383 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0384 | 1 | constant in the 8 live logs that read it |
| 0385 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0387 | 1 | constant in the 8 live logs that read it |
| 0388 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0389 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 038B | 4 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 038C | 4 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 038D | 4 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 038F | 2 | constant in the 8 live logs that read it |
| 0391 | 2 | constant in the 8 live logs that read it |
| 0392 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0395 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0396 | 2 | all 0xFF ; constant in the 8 live logs that read it |
| 0397 | 4 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 039C | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 039E | 1 | constant in the 8 live logs that read it |
| 03A1 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03A2 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03A3 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03A5 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03D3 | 1 | constant in the 8 live logs that read it |
| 03D5 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03DD | 42 | table or structure ; changes in live logs, for a reason not found |
| 03DE | 84 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 03DF | 84 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 03E1 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03E5 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03E6 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03E8 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03E9 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03EA | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03EB | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03EC | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03ED | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03EE | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03EF | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03F1 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03F3 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03F4 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03F6 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03F8 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03F9 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03FB | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03FC | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03FD | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03FE | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 03FF | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0402 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0403 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0404 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0405 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0406 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0407 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0409 | 46 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 040A | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 040B | 1 | constant in the 8 live logs that read it |
| 040C | 24 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 040D | 8 | first 4 bytes constant in the 8 live logs that read it |
| 040E | 1 | constant in the 8 live logs that read it |
| 040F | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0410 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0419 | 28 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 041B | 8 | first 4 bytes constant in the 8 live logs that read it |
| 041C | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0431 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0434 | 4 | constant in the 8 live logs that read it |
| 0435 | 4 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0436 | 4 | constant in the 8 live logs that read it |
| 0437 | 4 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0438 | 4 | constant in the 8 live logs that read it |
| 0439 | 4 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 043B | 4 | constant in the 8 live logs that read it |
| 043C | 4 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 043D | 4 | constant in the 8 live logs that read it |
| 043E | 4 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 043F | 4 | constant in the 8 live logs that read it |
| 0441 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0445 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 0447 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 1087 | 2 | all 0xFF ; constant in the 8 live logs that read it |
| 11CD | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 11F4 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 1243 | 4 | changes in live logs, for a reason not found |
| 1244 | 4 | constant in the 8 live logs that read it |
| 1245 | 4 | constant in the 8 live logs that read it |
| 1246 | 4 | constant in the 8 live logs that read it |
| 3006 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3007 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3031 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 303B | 1 | constant in the 8 live logs that read it |
| 303C | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3041 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3043 | 1 | constant in the 8 live logs that read it |
| 3044 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3045 | 1 | all zero in the standstill scan ; constant in the 10 live logs that read it |
| 3046 | 1 | constant in the 8 live logs that read it |
| 3047 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 304A | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 304D | 1 | constant in the 8 live logs that read it |
| 304F | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3051 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3059 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 305E | 1 | constant in the 8 live logs that read it |
| 306F | 10 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 3071 | 1 | constant in the 8 live logs that read it |
| 3074 | 1 | constant in the 8 live logs that read it |
| 3077 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3078 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3079 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 307A | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 307B | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 307C | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 307D | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 307E | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 307F | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3081 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3084 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3085 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3086 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 308E | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3091 | 1 | constant in the 8 live logs that read it |
| 3092 | 1 | constant in the 8 live logs that read it |
| 3094 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3095 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3096 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3097 | 1 | constant in the 8 live logs that read it |
| 3098 | 1 | constant in the 8 live logs that read it |
| 3099 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 309A | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 309E | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 309F | 1 | constant in the 8 live logs that read it |
| 30AE | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 30B0 | 4 | changes in live logs, for a reason not found |
| 30B5 | 1 | constant in the 8 live logs that read it |
| 30B8 | 1 | constant in the 8 live logs that read it |
| 30B9 | 1 | constant in the 8 live logs that read it |
| 30BB | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 30BE | 1 | constant in the 8 live logs that read it |
| 30CB | 1 | constant in the 8 live logs that read it |
| 30CC | 1 | constant in the 8 live logs that read it |
| 30D1 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 30D4 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 30D5 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 30D6 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 30DA | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 30E3 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 30E4 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 30E5 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 30F0 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 30F1 | 1 | constant in the 8 live logs that read it |
| 30F2 | 20 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 30F3 | 80 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 30F4 | 20 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 30F5 | 20 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 30F6 | 20 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 30F7 | 20 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 30FB | 40 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 30FC | 20 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 30FD | 20 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 30FE | 20 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 30FF | 20 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3101 | 20 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3102 | 20 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 3103 | 20 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3104 | 20 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3105 | 20 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 3106 | 20 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3107 | 20 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3108 | 40 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3109 | 20 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 310A | 40 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 310B | 40 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 310C | 40 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 310D | 40 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 310E | 40 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 310F | 40 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3110 | 40 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 3111 | 40 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3112 | 40 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3113 | 40 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3114 | 40 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3115 | 20 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3116 | 40 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3117 | 40 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3118 | 40 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3119 | 40 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 311A | 40 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 311B | 40 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 311C | 40 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 311D | 20 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 311E | 40 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 311F | 40 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 3121 | 80 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3122 | 40 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 3123 | 40 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 3124 | 40 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 3125 | 160 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3126 | 20 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3127 | 40 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 3128 | 40 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 3129 | 40 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 312A | 80 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 312B | 160 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 312C | 160 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 312D | 80 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 312E | 80 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 312F | 80 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3130 | 80 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 3131 | 80 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 3132 | 80 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3133 | 40 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 3134 | 80 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 3135 | 80 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 3136 | 80 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 3137 | 80 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 3138 | 80 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 3139 | 80 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 313A | 80 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 313B | 80 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 313C | 40 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 313D | 80 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 313E | 80 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 313F | 160 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3141 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3142 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3144 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3146 | 160 | truncated in the scan: start and end read, middle missing ; a table of 4-byte counters, all zero in the part read |
| 3147 | 80 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3148 | 80 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 314A | 1 | earlier reading as the discharge limit of the V2L withdrawn: it did not follow the two announced changes of that setting, which 223186 follows ; constant in every live log that reads it |
| 314B | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 314D | 80 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 314E | 1 | constant in the 8 live logs that read it |
| 314F | 1 | all zero in the standstill scan ; constant in the 10 live logs that read it |
| 3150 | 4 | constant in the 8 live logs that read it |
| 3151 | 2 | constant in the 8 live logs that read it |
| 3152 | 1 | constant in the 8 live logs that read it |
| 3153 | 1 | constant in the 8 live logs that read it |
| 3154 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3155 | 4 | constant in the 8 live logs that read it |
| 3156 | 2 | constant in the 8 live logs that read it |
| 3157 | 1 | constant in the 8 live logs that read it |
| 3158 | 1 | constant in the 8 live logs that read it |
| 3159 | 1 | constant in the 8 live logs that read it |
| 315A | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 315B | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 315C | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 315D | 1 | constant in the 8 live logs that read it |
| 315E | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 315F | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3161 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3162 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3163 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3164 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3165 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3166 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3167 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3168 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3169 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 316A | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 316B | 1 | constant in the 8 live logs that read it |
| 316C | 1 | constant in the 8 live logs that read it |
| 316D | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 316F | 1 | constant in the 8 live logs that read it |
| 3170 | 1 | constant in the 8 live logs that read it |
| 3171 | 4 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3172 | 4 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3173 | 4 | constant in the 8 live logs that read it |
| 3174 | 4 | constant in the 8 live logs that read it |
| 3177 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3178 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3179 | 80 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 317A | 10 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 317B | 10 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 317C | 10 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 317D | 10 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 317E | 10 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 317F | 10 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3181 | 10 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 3182 | 20 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 3183 | 5 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 3184 | 5 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 3190 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3191 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3192 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3193 | 4 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3194 | 4 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3195 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3196 | 4 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3197 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3198 | 1 | constant in the 8 live logs that read it |
| 3199 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 319A | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 319B | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 319C | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 319D | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 319E | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 319F | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 31A1 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 31A2 | 4 | constant in the 8 live logs that read it |
| 31A3 | 4 | constant in the 8 live logs that read it |
| 31A4 | 4 | constant in the 8 live logs that read it |
| 31A5 | 4 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 31A8 | 20 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 31A9 | 20 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 31AA | 5 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 31AB | 10 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| 31C2 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 31C4 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 31D7 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 31D9 | 4 | constant in the 8 live logs that read it ; same number as the total of 22F88B in the full scan |
| 31E9 | 4 | constant in the 8 live logs that read it |
| 31EB | 4 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 31ED | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 31F9 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 3236 | 1 | constant in the 8 live logs that read it |
| 3481 | 2 | constant in the 8 live logs that read it |
| 5002 | 10 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 500A | 20 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| 500B | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 500C | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 500D | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 500E | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 500F | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 5010 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 5016 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 5017 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 5018 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 5021 | 2 | constant in the 8 live logs that read it |
| 5022 | 2 | constant in the 8 live logs that read it |
| 502B | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| 5038 | 1 | constant in the 8 live logs that read it |
| 506F | 1 | constant in the 8 live logs that read it |
| 7028 | 1 | constant in the 8 live logs that read it |
| 7029 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| A147 | 403 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| A148 | 403 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| A149 | 403 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| A14A | 403 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| A152 | 403 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| A159 | 403 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| A163 | 403 | truncated in the scan: start and end read, middle missing ; the part read is nearly all zero |
| A165 | 403 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| A167 | 403 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| A168 | 403 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| A16A | 403 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| A16B | 403 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| E107 | 4 | changes in live logs, for a reason not found |
| E109 | 2 | constant in the 8 live logs that read it |
| E10E | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E110 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E112 | 1 | constant in the 8 live logs that read it |
| E113 | 1 | constant in the 8 live logs that read it |
| E114 | 1 | constant in the 8 live logs that read it |
| E115 | 1 | constant in the 8 live logs that read it |
| E116 | 1 | constant in the 8 live logs that read it |
| E117 | 1 | constant in the 8 live logs that read it |
| E118 | 1 | constant in the 8 live logs that read it |
| E119 | 1 | constant in the 8 live logs that read it |
| E11A | 1 | constant in the 8 live logs that read it |
| E11D | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E11E | 2 | constant in the 8 live logs that read it |
| E11F | 2 | constant in the 8 live logs that read it |
| E125 | 2 | constant in the 8 live logs that read it |
| E126 | 2 | constant in the 8 live logs that read it |
| E127 | 2 | constant in the 8 live logs that read it |
| E12B | 2 | constant in the 8 live logs that read it |
| E12C | 2 | constant in the 8 live logs that read it |
| E12D | 2 | constant in the 8 live logs that read it |
| E131 | 2 | constant in the 8 live logs that read it |
| E132 | 2 | constant in the 8 live logs that read it |
| E133 | 2 | constant in the 8 live logs that read it |
| E137 | 176 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| E139 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E13A | 1 | constant in the 8 live logs that read it |
| E148 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E14B | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E14C | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E156 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E158 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E159 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E15A | 4 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E15B | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E15C | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E15D | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E15E | 1 | constant in the 8 live logs that read it |
| E15F | 1 | constant in the 8 live logs that read it |
| E160 | 1 | constant in the 8 live logs that read it |
| E161 | 1 | constant in the 8 live logs that read it |
| E162 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E163 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E164 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E166 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E168 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E169 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E16B | 1 | constant in the 8 live logs that read it |
| E16C | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E16D | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E16E | 2 | constant in the 8 live logs that read it |
| E16F | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E170 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E171 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E172 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E173 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E174 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E178 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E180 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E181 | 1 | constant in the 8 live logs that read it |
| E182 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E183 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E184 | 1 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E186 | 2 | all zero in the standstill scan ; constant in the 8 live logs that read it |
| E18C | 36 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| E18D | 192 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| E18E | 192 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| E18F | 104 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| E190 | 36 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| E191 | 192 | truncated in the scan: start and end read, middle missing ; the part read repeats one byte, probably an empty record |
| E192 | 192 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| E193 | 104 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| F054 | 6 | all zero in the standstill scan ; first 4 bytes constant in the 8 live logs that read it |
| F062 | 1 | all 0xFF ; constant in the 8 live logs that read it |
| F075 | 20 | ASCII string ; first 4 bytes constant in the 8 live logs that read it |
| F080 | 75 | table or structure ; first 4 bytes constant in the 8 live logs that read it |
| F0AA | 6 | first 4 bytes constant in the 8 live logs that read it |
| F0AB | 6 | first 4 bytes constant in the 8 live logs that read it |
| FD00 | 256 | truncated in the scan: start and end read, middle missing ; opaque block (key, signature or certificate?): do not publish its content |
| FD01 | 256 | opaque block (key, signature or certificate?): do not publish its content ; first 4 bytes constant in the 8 live logs that read it |
| FD02 | 256 | truncated in the scan: start and end read, middle missing ; opaque block (key, signature or certificate?): do not publish its content |
| FD03 | 256 | truncated in the scan: start and end read, middle missing ; opaque block (key, signature or certificate?): do not publish its content |
| FD04 | 256 | truncated in the scan: start and end read, middle missing ; opaque block (key, signature or certificate?): do not publish its content |
