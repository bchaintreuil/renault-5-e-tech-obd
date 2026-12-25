# 11-bit bus: finding the ECUs

French version: [../fr/03-11-bit-bus.md](../fr/03-11-bit-bus.md)

The 29-bit bus is easy to enumerate: 256 target addresses, one response address each. The 11-bit bus is not, because the response identifier of an ECU cannot be derived from its request identifier. This page explains how the 16 identified 11-bit ECUs, and one unidentified responder, were found, which addresses were tried, and what remains. The resulting inventory is in [02-ecus.md](02-ecus.md).

## Starting point

Car Scanner tries an internal list of 68 request/response pairs at 500 kbit/s. Thirteen answer on this car (see the appendix for the 55 silent ones). Pelican's PID Detector, given the same thirteen pairs, reads their identification DIDs (`22 F180` to `F1A0`) without trouble.

## Reference tables

1. The Renault addressing table of ddt4all (`projects.json`): about 140 11-bit entries for project X1316 "Renault R5 (EV)", nearly all of them common to every Renault project. It gives, for each Renault functional address, the request and response identifiers and an acronym.
2. The `_Ecus.csv` files of CanZE (Zoe, Zoe Ph2, Twingo 3 Ph2).
3. The headers used in neighbouring OBDb repositories (Zoe, Megane E-Tech, Dacia Spring, Clio, Twingo, Leaf).

The Renault acronyms from these tables are more reliable than the Car Scanner names, but they describe what an address is reserved for, not what is fitted. Only the ECU's own identification settles it.

Observed convention: response = request + `0x20` for most addresses in `700`-`75F` and `780`-`79F`, request + `8` for `7E0`-`7E7`, and irregular pairs elsewhere (`70C`/`700`, `723`/`735`, `73F`/`761`, `7CA`/`7DA`, `7DC`/`7DD`).

## Candidate pairs

Built by taking the reference tables, removing the 68 pairs Car Scanner had tried, and removing pairs with an identifier below `0x700` (Daimler/Smart entries of the table, outside the Renault diagnostic range). We advise against transmitting below `0x700`: those identifiers may belong to functional frames.

### Lot 1: never tried, plausible on this car

| Request | Response | Renault acronym | Expected function | Result |
|---|---|---|---|---|
| `7C5` | `7C4` | e-shifter | Steering-column gear selector | silent |
| `786` | `7A6` | DMS | Drive mode selector | silent |
| `7D8` | `7C8` | PLC-PLGW | Charging PLC modem | **found** |
| `746` | `726` | SCCM | Steering column module (stalks). Car Scanner tried `746` while listening on `783` | silent |
| `7AA` | `7AD` | WCGS | Wireless phone charger | **found** (second run only) |
| `714` | `734` | MIU | Multimedia unit | **found** |
| `708` | `728` | DIU-MID | Driver display | silent |
| `756` | `776` | Supervisor-DCDC | 11-bit alias of the charger/DCDC seen as `DD` | silent |
| `719` | `739` | VCCU | Vehicle charge controller | silent |
| `75A` | `77E` | PEB | 11-bit alias of the inverter `DF` | silent |
| `785` | `7A5` | INSULATOR | CAN1-CAN2 gateway | silent |
| `78A` | `7D7` | CSHV | High-voltage safety at standstill | silent |
| `788` | `7A8` | SR | Event data recorder | silent |
| `7C7` | `7D3` | SIB | Secure interface box | silent |
| `70B` | `72B` | DDR | Diagnostic data recorder | silent |

### Lot 2: never tried, unlikely

`705`/`725` DDCM, `706`/`726` PDCM, `711`/`731` additional heater, `712`/`732` audio, `716`/`736` LDCM, `717`/`737` RDCM, `750`/`770` HFCK, `751`/`771` HLS, `780`/`7A0` C-Box, `78B`/`7AB` AFBCU, `79F`/`7A7` steering wheel switch, `7C6`/`7D1` WSU, `7CD`/`7CF` engineering, `7D6`/`7D2` AAM/BAC, `7E2`/`7EA` LNG.

Five more pairs reuse a request address with another response address: `711`/`701` Nav2/AMP, `714`/`704` tuner box, `7C6`/`7C7` transaxle, `79C`/`79D` tachograph, `74F`/`757` 12 V battery sensor. Pelican accepts one response address per request address, so these need a separate pass.

### Lot 3: silent for Car Scanner, to retry in another vehicle state

`792`/`793` BCB (charger), `79B`/`7BB` LBC (EV), `7E4`/`7EC` EVC. Their 29-bit equivalents answer (`DA`, `DB`, `DC`, `DD`, `DF`), so these 11-bit aliases are unlikely.

### Lot 4: gaps, by the + `0x20` convention

`702`/`722`, `70D`/`72D`, `71B`/`73B`, `71C`/`73C`, `71D`/`73D`, `71E`/`73E`, `757`/`777`, `75F`/`77F`, `789`/`7A9`, `79E`/`7BE`.

## Exhaustive probe: listen to every response

Guessing the response address is the real limit. An ELM327 terminal removes it by accepting any `7xx` response:

```
ATSP6            CAN 11-bit, 500 kbit/s
ATH1             show the identifier of received frames
ATCF 700         receive filter ...
ATCM 700         ... and mask: every identifier 700-7FF
ATSH 700         request address
3E00
ATSH 701
3E00
...
```

Any positive response or any refusal reveals an ECU, and the identifier of the received frame is its response address. 256 requests cover `700`-`7FF` in two to three minutes. The script in [`tools/identify_ecus_11bit/`](../../tools/identify_ecus_11bit/) does this, then reads the identification DIDs of each pair found (`F011`, `F18A`, `F187`, `F188`, `F191`, `F194`, `F195`, `F197`, `F1A0`, and `F190` and `F18C`, the VIN and the serial number, masked by default).

### Result of the first run (ignition on, at standstill, not charging, one pass, `3E 00` only)

- 14 pairs answered: 12 of the 13 known ones, plus `714`/`734` (multimedia unit, Visteon) and `7D8`/`7C8` (charging PLC modem, LG Innotek).
- Every other request address from `700` to `7FF` stayed silent, which covers lots 1 to 4 in that vehicle state.
- The airbag ECU `752`/`772` did not answer `3E 00`, although it serves `22` reads. A probe based on `3E 00` alone therefore misses some ECUs. The script now sends `3E 00` then `22 F1A0` to each address.
- `7D8` answers `7F 3E 21` (busy) to `3E 00`: a refusal is as good as an answer for discovery.
- `F197` (system name) is refused by all 11-bit ECUs; `F011` is readable on all those that answered.

### Result of the second run (ignition on, at standstill, one pass, `3E 00` then `22 F1A0`)

- 17 pairs answered: the 14 of the first run with identical identification, plus `752`/`772`, `7AA`/`7AD` and `7F1`/`7F9`.
- `752`/`772` (airbag) answered `3E 00` this time. Its earlier silence was therefore not a refusal of the service.
- `7AA`/`7AD` (wireless phone charger, Forvia) had stayed silent during the first run: an ECU can be absent from one pass and present in the next. A single pass does not close the list.
- `7F1`/`7F9` is in none of the reference tables. It refuses `3E 00` (`7F 3E 12`) and `22 F1A0` (`7F 22 31`), which is enough to reveal it, and serves only the VIN read. Not identified.
- No address was revealed by `22 F1A0` alone: every pair found also reacted to `3E 00`, positively or with a refusal.
- `7D8` answered `3E 00` positively this time; `7CA` answered `7F 3E 78` (response pending).
- The 11-bit functional request `7DF` gets no answer to OBD-II mode `01`. Mode `01` is served on the 29-bit bus only.

## What was read so far

| ECU | What was asked | DIDs found |
|---|---|---|
| `70C` | the full range, `0000` to `FFFF` | 264 |
| `723` | `0000` to `ACB1`, about two thirds of the range | 37 |
| `743` | fifteen DIDs known from other models | 13 |
| the other identified ECUs | identification DIDs only | |

- Everything was read at standstill and nothing was followed in live logs, so no name of a quantity is checked. No 11-bit DID inventory is published here.
- `70C` describes itself: seventeen DIDs in `DFxx` hold one bit per DID served, and together they announce exactly the 264 DIDs that the sweep found. Many of its answers look like a value followed by a mask of the same size. The names that CanZE gives to the same pair on the Zoe do not carry over.
- `743`: `020C` and `020D` fit the names of CanZE, a service interval in km and in days; the names of the OBDb signalsets do not fit. `0207`, often called the odometer, reads zero: use `DA` `F4A6` instead. The percentage of the dashboard is in none of these thirteen DIDs.
- Nothing found on these ECUs helps trip planning, so no further sweep is planned.

## Private data: three ECUs not to sweep

According to the public lists written for the Zoe, some 11-bit ECUs serve personal data:

- the body control module `745` and the hands-free module `799`: vehicle number, identifiers of the key cards and of the tyre sensors, security codes;
- the telematics unit `7CA`: identifiers of the unit and of its SIM card, phone number, codes, position;
- the wireless charger `7AA`, in one DID (`0106`): identifier of the phone placed on it.

Apart from the identification DIDs, which include the VIN and the serial number, none of this was asked of the R5, and we advise against checking it. Do not sweep `745`, `799` and `7CA`, do not read `0106` on `7AA`, and never share a log that contains their answers. The radar `723` also returns alignment values that belong to one car.

## Limits

- Two runs, both with ignition on at standstill, and they did not return the same list. ECUs linked to charging (`719`, `756`, `792`) or to driving may wake up in other states: plugged in and charging, ready to drive.
- The names of the 11-bit DIDs rest on open sources and on one static read. A single sweep, on one car, says which DIDs exist, not what they mean.
- In Pelican's `results.ecumap`, multi-frame responses on the 11-bit bus still contain the headers of the consecutive frames mixed with the data. Reassemble from the raw log before decoding long DIDs.

## Pelican settings for an 11-bit sweep

- 500 kbit/s, service `22` only (service `21` is refused everywhere).
- For discovery, a short range is enough: `F180` to `F1A0`. Run a full sweep only on addresses that answer, never on `745`, `799` or `7CA`, and leave `0106` out on `7AA` (see above).
- Default timeout, except `7CA`, which first answers `7F 22 78` (response pending) and needed 125 ms.
- `configuration.json` stores addresses in decimal, in a `generic11bit` section: `selectedECUs` lists the request addresses, and `addressing` alternates each request address with `{"receiveAddress": <response>, "flowControl": {}}`.

## Appendix: pairs tried by Car Scanner without response

`6FA`/`49F`, `701`/`721`, `704`/`724`, `707`/`727`, `709`/`729`, `70A`/`72A`, `70E`/`70F`, `710`/`730`, `713`/`733`, `718`/`738`, `71A`/`73A`, `73D`/`73E`, `740`/`760`, `746`/`783`, `747`/`767`, `748`/`768`, `749`/`74A`, `74B`/`76B`, `74C`/`76C`, `74F`/`76F`, `753`/`773`, `754`/`774`, `755`/`775`, `758`/`778`, `759`/`779`, `75B`/`77B`, `75C`/`77C`, `75D`/`77D`, `781`/`7C2`, `782`/`7A2`, `784`/`78C`, `78E`/`78F`, `790`/`791`, `792`/`793`, `795`/`7B5`, `796`/`7B6`, `797`/`79A`, `798`/`794`, `79B`/`7BB`, `79C`/`7BC`, `79D`/`7BD`, `7A1`/`7A9`, `7A4`/`7AC`, `7B0`/`7B8`, `7B7`/`7BA`, `7C3`/`7C9`, `7D4`/`7D5`, `7D9`/`7DB`, `7E0`/`7E8`, `7E1`/`7E9`, `7E3`/`7EB`, `7E4`/`7EC`, `7E5`/`7ED`, `7E6`/`7EE`, `7E7`/`7EF`.

That scan was made with the car plugged in, charge finished.

## Sources

- ddt4all, `src/ddt4all/resources/projects.json`: https://github.com/cedricp/ddt4all
- CanZE, `app/src/main/assets/*/_Ecus.csv` and `ZOE_Ph2/IDM_Fields.csv`: https://github.com/fesch/CanZE
- OBDb repositories for Renault, Dacia and Nissan: https://github.com/OBDb
- Forvia press release on the Renault 5 (wireless charger): https://forvia.com/en/press/forvias-innovative-and-eco-responsible-technologies-equip-future-renault-5-e-tech
- MarkLines teardown summary of the Renault 5 charger and DC/DC unit (EVTECH): https://www.marklines.com/statics/teardown/ltec_pdf_231.pdf
- L'Embarqué on Ampere and E2-CAD: https://lembarque.com/article/electronique-de-puissance-dans-lautomobile-ampere-groupe-renault-acquiert-40-de2-cad-pour-se-renforcer-dans-les-systemes-embarques
- Public scan of another Renault model showing the same airbag supplier code: https://github.com/cedricp/ddt4all/issues/124
