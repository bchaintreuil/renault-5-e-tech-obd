# ECU inventory

French version: [../fr/02-ecus.md](../fr/02-ecus.md)

Vehicle: Renault 5 E-Tech electric, model year 2026, techno trim, comfort range 52 kWh - 150 hp (110 kW), AmpR Small platform, SWEET400 electronic architecture. Machine-readable version: [`data/ecus.csv`](../../data/ecus.csv).

The same ECUs in drawings: [10-architecture.md](10-architecture.md).

Serial numbers and the VIN are left out on purpose: they identify the car.

## Sources

| Tag | Source | What it brings |
|---|---|---|
| CS | Car Scanner ECU scan (iOS) and its ELM log | Internal list of 105 addresses tried (37 in 29-bit, 68 in 11-bit), identification DIDs |
| P29 | Pelican PID Detector, full 29-bit scan | `3E 00` on the 256 addresses `18DAxxF1`, then `21 00-FF` and `22 0000-FFFF` on every ECU that answers |
| P11 | Pelican PID Detector, 11-bit test scan | `22 F180-F1A0` on the 13 ECUs known at the time |
| S11 | 11-bit probe by script (ELM327), ignition on, run twice | `3E 00` (and, on the second run, `22 F1A0`) on the 256 request addresses `700`-`7FF`, listening to every `7xx` response, then identification DIDs on each pair found |
| OPEN | CanZE ECU and field tables (Zoe Ph2), supplier press releases, public teardown summaries | Independent confirmation of a role or of a supplier |
| DDT | Renault addressing table of ddt4all and pyren | Renault functional address, CAN identifiers, Renault acronym |

## Confidence in the function

| Index | Meaning |
|---|---|
| 5 | The ECU names itself (OBD name, `F197`, `F011` or `F80A`) and everything agrees |
| 4 | Supplier, software and DDT table agree, without an explicit name |
| 3 | Two concordant clues, but another reading remains possible |
| 2 | Hypothesis resting on a single clue |

## What the scans establish

- In all, 25 diagnostic addresses answer: 8 on the 29-bit bus and 17 on the 11-bit bus. That makes 24 identified ECUs and one responder that is not identified (`7F1`/`7F9`). `DB` and `DC` are two addresses of one unit.
- The 29-bit bus carries exactly 8 diagnostic ECUs. P29 tried the 256 target addresses with source `F1`: only `2D`, `98`, `D4`, `DA`, `DB`, `DC`, `DD`, `DF` answer. CS finds the same 8. A script probe (`3E 00` then `22 F1A0`, ignition on) finds the same 8 with source `F1` and nothing at all with tester sources `F2` and `F3`.
- The 29-bit target address is the Renault functional address of the DDT table.
- ddt4all gives the same address plan to three other cars: the Alpine A290 (project X1316A), the Renault 4 (X1317) and a compact EV for Nissan (X1322). What is found here may hold for them; nobody has checked it.
- Three ECUs answer legislated OBD-II (functional request `18DB33F1`): `DA`, `DB`, `DD`. Nothing answers the 11-bit functional request `7DF`.
- The 11-bit bus carries 16 identified ECUs: the 13 found by CS, plus `714`, `7D8` and `7AA` found by S11. A seventeenth pair, `7F1`/`7F9`, answers but is not identified. The second S11 run probed every address with `3E 00` and `22 F1A0`, so an ECU that ignores `3E 00` no longer escapes; one that answers neither, or only in another vehicle state, still would.
- No ECU accepts service `21` (`7F 21 11` everywhere). Everything goes through UDS `22`.
- The 13 ECUs known to CS refuse the KWP session `10 C0` and service `17`. These were not sent to the 29-bit ECUs.
- `F1A0` is the Renault diagnostic version (VDIAG).
- `F011` gives a network name of the form `R` + supplier + function + generation (`RBOSCHEVC3`, `RVITESPEB2`). It is the best clue to the function. `70C` follows another form, and `7F1` has no `F011`.
- `F197` exists on no 11-bit ECU (`7CA` answers "conditions not correct" instead of "out of range").
- The first scans (CS, P11, P29) were made with the car plugged in (AC), charge finished, at standstill; S11 with ignition on, at standstill. The two S11 runs did not see the same ECUs (`752` and `7AA` only on the second), which shows it: an ECU may be silent in one state and answer in another.

## 29-bit bus (request `18DAxxF1`, response `18DAF1xx`)

| Addr. | Car Scanner name | Function | Supplier | Network name `F011` | Readable DIDs | Confidence |
|---|---|---|---|---|---|---|
| `2D` | ABS control unit | Integrated brake system: ABS, ESC and booster (Continental MK C2) | Continental (`CAS`) | `RCONTIEBA2` | 204 | 5 |
| `98` | HVAC 2 | Second thermal ECU (HVAC2): heat pump or battery thermal management | `A427` (probably Denso) | `RDENSHVAC2` | 82 | 3 |
| `D4` | S-GW4 | Secure gateway | Bosch (`B408`) | `RBOSCSGW02` | 118 | 5 |
| `DA` | EVC-HCM-VCM | EV supervisor (HEVC), powertrain control module | Bosch | `RBOSCHEVC3` | 1 040 | 5 |
| `DB` | LBC (HEV) | Traction battery BMS, energy control module | E2-CAD (`e2cad`) | `RE2CADBMS3` | 428 | 5 |
| `DC` | LBC2 | Secondary BMS entity (LBC2): insulation measurement, same unit as `DB` | E2-CAD (`E2CAD`) | `RE2CADBMS3` | 93 | 4 |
| `DD` | Supervisor-DCDC | On-board charger and DC/DC converter | Zhejiang EV-Tech (`EVTECH`) | `RZJEVDCDC2` | 133 | 5 |
| `DF` | INV-ME | Traction motor inverter (PEB) | Vitesco | `RVITESPEB2` | 663 | 5 |

Identification read on each ECU:

| ECU | OBD or system name | Part `F187` | Software `F188` | Hardware `F191` | Software version `F194` / `F195` | Calibration `F012` | VDIAG |
|---|---|---|---|---|---|---|---|
| `2D` | | `476609701R` | `476609701R` | `285J95274R` | `MKC2E` / `NC2CG002261 - MLC7015` | `478551391V` | `07` |
| `98` | | `285259091R` | | `285J94992R` | `275315893R` / `81` | `285259091R` | `04` |
| `D4` | | `284Z10857R` | `284Z10857R` | `285J94784R` | | `284Z38733R` | `0C` |
| `DA` | `PCM-PowertrainCtrl`, `HPCM-HybridPtCtrl`, `HEVC` | `237D40976R` | `237D52288R` | `237D40975R` | `A211` / `9811` | `237D32290R` | `21` |
| `DB` | `BECM-B+EnergyCtrl` | `293A00375R` | `293867558R` | `293A03395R` | `CL01` / `9130` | `293867558R` | `06` |
| `DC` | | `293A08154R` | `293868428R` | `293A04450R` | `CL01` / `9010` | `293868428R` | `06` |
| `DD` | `BCCM-B+ChargerCtrl` | `296054290R` | `296E27502R` | `296052212R` | `D200` / `3077` | `296E27502R` | `11` |
| `DF` | `DMCM-DriveMotorCtrl`, `INV-ECHO` | `291A51801R` | `291D71598R` | `291A53019R` | `E001` / `7500` | `291D71598R` | `20` |

Notes:

- `2D`: MK C2 is Continental's decoupled brake system (ABS, ESC and electric booster in one unit). DIDs cluster in `4Axx` to `4Dxx`. The wheel speeds, the vehicle speed and the state of the electric parking brake were confirmed in live logs. The split between regenerative and friction braking and the auto hold were not looked for.
- `98`: the car already has a cabin climate ECU on the 11-bit bus (`744`, BHTC), so this is a second thermal ECU. Hypothesis: heat pump and battery cooling circuit. One of its readings, `301B`, equals the battery coolant temperature of the BMS within one degree in one log: a clue for the second part, not a proof. The DDT table only says "air conditioning", and no open source describes this ECU. Its exact role is open.
- `D4`: a secure gateway, probably between the OBD socket and the internal networks; its place in the wiring was not checked. Reading with `22` passes without authentication. 66 of its 118 responses were truncated; their start and their end are known, and nothing in them calls for a second read. It is related to the secure gateway of the Zoe, which sits at address `D2`, with other lengths.
- `DA`: the equivalent of the Zoe's EVC, the conductor of traction, charging and energy management. It copies many quantities of the other ECUs, which makes it the widest source for trip planners; the battery values are finer on `DB`. The OBDb signalset had three commands for this ECU (`2003`, `20FE`, `21CC`); none answers on the 2026 car.
- `DB`: the ECU already covered by the OBDb signalset (about 150 commands in `22 9xxx`), same family as the Zoe Ph2 LBC. The 52 kWh pack has 92 cells in series; the BMS exposes 96 voltage slots, the last four read zero. The supplier code `e2cad` reads E2-CAD, a French electronics engineering firm in which Ampere (Renault group) took a 40 % stake in 2024 and which has worked with Renault since the Zoe. The link with the BMS rests on the ECU's own supplier field; the press does not state it.
- `DC`: same unit as `DB` seen under a second address, with distinct software. Same family as the Zoe Ph2 LBC2, with the high-voltage insulation impedance. Not followed in live logs.
- `DD`: the OBD name says charger, the network name says DC/DC: the unit combines the on-board AC charger and the high-voltage to 12 V converter. A public teardown summary of the Renault 5 describes a bidirectional "OBC + DC/DC" unit made by EVTECH (Zhejiang EV-Tech), which matches the supplier field and the `ZJEV` of the network name. The DDT table calls this address "Supervisor-DCDC" and keeps another one, `DE`, for a charger: nothing answers there on this car, and `DD` carries both functions.
- `DF`: PEB stands for Power Electronics Box. DIDs in `70xx`, `E1xx`, `FDxx`. Only the vehicle speed was followed without interruption in live logs; the high voltage (`7091`, `7092`, `E136`, `E137`), the clock and the odometer were read a few times.

## 11-bit bus

| Request | Response | Renault addr. | Car Scanner name | Function | DDT acronym | Supplier | Network name `F011` | Confidence |
|---|---|---|---|---|---|---|---|---|
| `70C` | `700` | `25` | Chassis | Integrated dynamics module (chassis), probably of Nissan origin | IDM-CDM | `A701` | `N1PANA0540` | 3 |
| `714` | `734` | `59` | not in its list | Multimedia unit (OpenR Link) | MIU | Visteon | `RVISTEMIU2` | 5 |
| `723` | `735` | `2B` | Intelligent brake assist | Front radar (adaptive cruise control, emergency braking) | FRRAD | Bosch | `RBOSCHFRD3` | 4 |
| `73F` | `761` | `81` | Vehicle stability control | Pedestrian warning sounder (AVAS) | VSP | `U2F` | `RAPTIVSP02` | 5 |
| `742` | `762` | `04` | Active steering (DAST3) | Electric power steering | EPS | NSK | `RNSKEPS001` | 5 |
| `743` | `763` | `51` | Dashboard/Instrument cluster | Instrument cluster | TDB | Visteon | `RVISTECLU3` | 5 |
| `744` | `764` | `29` | Heater & air conditioning | Climate control (ECU and front panel) | HVAC | BHTC | `RBHTCCLIM2` | 5 |
| `745` | `765` | `26` | BCM | Body control module | UCH/BCM | Continental | `RCONTIBCM3` | 5 |
| `74D` | `76D` | `27` | IPDM | 12 V power distribution and switching unit | USM/UPC | `D807` | `RLEARUSM01` | 5 |
| `74E` | `76E` | `0E` | Sonar | Ultrasonic parking aid | Parking Sonar | Valeo | `RVALESONA1` | 5 |
| `752` | `772` | `2C` | SRS/Airbags | Airbags and pretensioners | Airbag-SRS | Veoneer (`255414`) | `RVEONAIRB2` | 5 |
| `799` | `7B9` | `C0` | Hands free | Hands-free access and start | HFM | Continental | `RCONTIHFM4` | 5 |
| `7AA` | `7AD` | `82` | not in its list | Wireless phone charger | WCGS | Forvia (`FCE_China`) | `RFORVWCBS2` | 5 |
| `7CA` | `7DA` | `77` | Inter-vehicle communication module | Telematics unit (IVC, eCall, connected services) | DCM | Valeo | `RVALEOIVC2` | 5 |
| `7D8` | `7C8` | `97` | not in its list | Charging PLC modem (communication with the charging station) | PLC-PLGW | LG Innotek | `RLGINCPLC2` | 5 |
| `7DC` | `7DD` | `62` | Side magic bumper | Front driver-assistance camera | FCAM | ZF | `RZFFRCAMA2` | 5 |
| `7F1` | `7F9` | none | not in its list | Unidentified: answers only the VIN read | none | not read | refused | none |

The Car Scanner name is wrong or misleading for `73F`, `7DC`, `723`, `742` and `7CA`.

The DDT table gives two functions to three of these pairs: `73F`/`761` (parking assistance, address `21`, or pedestrian sounder, `81`), `74D`/`76D` (`27` or `42`, two names of the power distribution unit) and `7DC`/`7DD` ("Side Magic Bumper", `30`, or front camera, `62`). The identification read on the car settles the first and the third.

Readable identifiers: `70C` was swept in full (264 DIDs) and `723` over two thirds of the range (37 DIDs found). Fifteen DIDs known from other models were tried on `743`. The other ECUs only gave their identification. See [03-11-bit-bus.md](03-11-bit-bus.md).

| ECU | Part `F187` | Software `F188` | Hardware `F191` | Supplier `F18A` | Software `F194` | Version `F195` | VDIAG |
|---|---|---|---|---|---|---|---|
| `70C` | `285T35415R` | `285T35415R` | `285J95694R` | `A701` | `CDB1411071` | `5000` | `44` |
| `714` | `681035259R` | `253F81984R` | `285J94793R` | `VISTEON` | `SW08.05` | `SW08.05_D04_C08` | `22` |
| `723` | `284470820R` | `285479683R` | `285J96712R` | `BOSCH` | `SW3.4` | `SW410_SW3.4_SERIES` | `60` |
| `73F` | `285N70366R` | `285R72665R` | `285J90296R` | `U2F` | `RE60VS_ST400_P03_02` | not kept | `08` |
| `742` | `488107381R` | `285042242R` | `285007121R` | `NSKCEPS231` | `RN_SWEET400_D_040` | `REA3A00MR024Y08A` | `21` |
| `743` | `248099127R` | `248B34985R` | `285J94146R` | `Visteon` | `4.33.32.4181` | `2606` | `3C` |
| `744` | `285258982R` | `275313375R` | `285J95047R` | `BHTC` | `SW 17.13V3 Fota` | `2523700` | `14` |
| `745` | `284B21329R` | `284B38580R` | `284B26951R` | `CONTINENTAL AUTOMOTIVE` | `143312` | `09B4` | `95` |
| `74D` | `284B76050R` | `284M10143R` | `285J91374R` | `D807` | `S904` | `v19.07.03_rev27672` | `64` |
| `74E` | `284L04153R` | `284S99645R` | `285J94509R` | `VALEO` | `SW_04.06.01` | `UPA_SNP_SWEET400_REG_LL_021` | `09` |
| `752` | `285557552R` | `285A41416R` | `285J94908R` | `255414` | `S3021PHP68` | `P68` | `04` |
| `799` | `285E21393R` | `285J76316R` | `285E21161R` | `CONTINENTA` | `142A327B30` | `7B30` | `0B` |
| `7AA` | `283429135R` | `283H55289R` | `285J96492R` | `FCE_China` | `SW8.7` | `SW8.7.0` | `09` |
| `7CA` | `2591A3544R` | `282774091R` | `282A77851R` | `VALEO` | `SW22.04.45` | `22445.1009.02` | `34` |
| `7D8` | `283G04733R` | `283G88389R` | `285J99194R` | `LG_Innotek` | `283G88389R` | `SW65` | `05` |
| `7DC` | `284625188R` | `284A69314R` | `285J90186R` | `ZF` | `MB06.02.01` | `OF000.0.0.22.06.17.7.4` | `06` |

Notes:

- `70C`: the DDT acronym points to the chassis. CanZE lists the same pair on the Zoe Ph2 as "Integrated Dynamics Control Module", with fields about brake hold, the parking brake request and a "company" setting whose default is Nissan: a chassis coordination module of Alliance origin. The sweep of the R5 unit answers fewer than a third of the DIDs of that list, more than a third of those with another length, and several names give impossible values at standstill: the CanZE names do not carry over. Its `F011` has a different form (no leading `R`, no function acronym). "PANA" might mean Panasonic: a guess. The supplier code `A701` is not decoded.
- `714`: found by S11, missing from the Car Scanner list (which looked for multimedia on `747`/`767`).
- `752`: silent during the first S11 run, it answered both `3E 00` and `22 F1A0` during the second. It therefore does support `3E`; the first silence came from the vehicle state or from a missed frame, not established. Its `F011` reads Veoneer, airbag. The same supplier code appears on the airbag ECU of another Renault model in a public scan.
- `7AA`: found by the second S11 run only, silent during the first. The network name reads Forvia, and "WCBS" is Renault's wording for the wireless charger base station; Forvia states that it supplies the wireless charger of the Renault 5. `FCE` most likely stands for Faurecia Clarion Electronics: an inference.
- `7F1`: found by the second S11 run. It refuses `3E 00` (sub-function not supported) and every identification DID (out of range), and serves only `F190`. Its pair follows the request + `8` convention of legislated OBD rather than the Renault one, and no table we know lists it. What it is remains open: a minimal node hosted by another ECU, or something else. Not tested in other vehicle states.
- `723`: "Intelligent brake assist" is the Nissan name for radar emergency braking.
- `73F`: Car Scanner announces stability control, but ESC lives in the brake unit `2D`. The DDT table gives VSP (pedestrian sounder) for this pair.
- `742`: `NSKCEPS` reads NSK, column EPS: a conventional power steering, not active steering.
- `745`: the full `F18A` string mentions a 433 MHz receiver, so the BCM hosts the radio receiver of the key. Do not sweep this ECU: see the privacy warning in [03-11-bit-bus.md](03-11-bit-bus.md).
- `7D8`: found by S11. Power-line communication modem for the charging station (CCS). It answered `7F 3E 21` (busy) to `3E 00` during the first run and positively during the second; it serves `22` reads normally.
- `7CA`: answers `78` (response pending) first, to `22` as to `3E`, hence the 125 ms timeout it needs in Pelican.
- `743`: the only 11-bit ECU in the OBDb signalset, with signals inherited from combustion models. The commands in service `21` are refused on the 2026 car, and `0207`, which several signalsets call the odometer, reads zero here.

## Expected and not found

No ECU has been identified yet for: reversing camera, driver monitoring camera, rear corner radars, steering-wheel gear selector and stalks. No separate ECU was found for the electric parking brake: its state is read on `2D`. As for the tyres, the owner's manual describes an indirect warning, worked out from the wheel speeds, so there may be no pressure to read. The missing ones are either integrated in a listed ECU, on an address that answers neither probe, or out of reach behind the gateway. One lead was tested and closed: the DDT table addresses several body and driver-assistance ECUs (stalks, steering column, driver monitoring camera, rear-view camera, side radars) on the 29-bit bus with tester source `F2` or `F3`, whereas P29 only used source `F1`. Probing the 256 target addresses with each of these two sources returned no frame, while the same probe with `F1` returned the 8 known ECUs. Either the gateway does not relay these sources from the OBD socket, or these ECUs are not fitted: the test cannot tell which. One vehicle state only.
