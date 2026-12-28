# A Better Routeplanner (ABRP)

French version: [../fr/07-abrp.md](../fr/07-abrp.md)

A working configuration of ABRP's "OBD PID editor" for the Renault 5 E-Tech (52 kWh, model year 2026), built from the decodings of this repository. Read only (UDS service `22`). Every key was read in the app with the car at standstill, first without charging, then at the start of an AC charge, `soc` with an equation that has changed since (see "Behaviour of the app"). What the app shows with this version while driving, during a DC charge and at the end of a charge has not been checked yet (see "Still to check"). To enter it in the app, follow [Step by step](#step-by-step).

The page also gives a [vehicle model](#vehicle-model) for ABRP, which can be used with or without an OBD adapter.

## Step by step

How to enter the [configuration](#configuration) of this page in the app. The screenshots were taken on an iPhone in December 2026, with the app in French: each name read on the screen is followed by its meaning, and the English app may use other words. The orange numbers are those of the steps. The clock of the phone, the identifiers, another connection of the vehicle and the values read on the car are cropped or masked, except two speeds that read 0 at standstill. The interface shown belongs to the publisher of ABRP.

### Before you start

- **An adapter with Bluetooth Low Energy (BLE).** ABRP does not support classic Bluetooth and gives [a list of adapters](https://abrp.featurebase.app/en/help/articles/7457755-choosing-an-obd-device).
- **The car at standstill and switched on,** the phone next to it, and the adapter free: if another app such as Car Scanner is connected to it, ABRP cannot use it.
- **The [configuration](#configuration) at hand.** Copy and paste rather than type: one wrong character is enough to make a line fail, or to send another request than the intended one.
- **Only read requests.** The editor warns that wrong commands can harm the car. In this list, every line sent to the car starts with `22`, a read request; the lines starting with `AT` only set the adapter. Do not add a command that you do not understand.

### Connect the adapter

1. **Add the OBD adapter.** Plug it into the OBD socket. In ABRP, open the settings, choose the vehicle, then its connections (`Settings`, then `Edit Connections`, in ABRP's help). On the line "Adaptateur OBD" (OBD adapter), tap "Connecter" (connect) and follow the app. The line must end up under "Connexions ajoutées" (added connections), as below.
2. **Open "Éditeur OBD PID"** (OBD PID editor), lower on the same screen, under "Commandes OBD avancées" (advanced OBD commands).

<img alt="Connections screen. 1: OBD adapter, under the added connections. 2: OBD PID editor, under the advanced OBD commands." src="../images/abrp/01-connections.png" width="280" align="top">

### Enter the commands

3. **"Version du protocole OBD"** (OBD protocol version): choose `7`.
4. **"Commande de maintien en direct"** (keep-alive command): leave the field empty.
5. **"Commandes d'initialisation"** (initialisation commands): add the seven lines of the [configuration](#configuration), in its order, with "Ajouter une commande" (add a command). If the list already holds other commands, take a screenshot of them, then delete them: "Supprimer la commande" (delete the command) is at the bottom of each sheet.
6. **"Commandes de récupération de données"** (data retrieval commands): empty the list in the same way if it is not empty, then add the lines of the table placed under "Loop" in the [configuration](#configuration), in its order, as explained below.

<img alt="Editor screen, with the four settings to fill in, numbered 3 to 6, and the test, numbered 7." src="../images/abrp/02-editor.png" width="280" align="top"> <img alt="Two screens: the choice of the protocol, with 7 ticked among 6, 7 and generic, and the empty field of the keep-alive command." src="../images/abrp/03-protocol-and-keep-alive.png" width="280" align="top"> <img alt="The seven initialisation commands, from ATZ to ATFCSM1." src="../images/abrp/04-init-commands.png" width="280" align="top">

The table under "Loop" makes twenty-two lines, because each of its two rows of `AT` commands holds three, to enter one by one. The order matters: the `AT` lines choose the ECU that answers the lines after them. Each line has its own sheet, where "Commande OBD" (OBD command) holds the command:

| Field of the sheet | `AT` command | `22` command, type `Number` | `22` command, type `Boolean` |
|---|---|---|---|
| "Clé de télémétrie" (telemetry key) | Empty | Column "Key" | Column "Key" |
| "Équation" (equation) | Empty | Column "Equation" | Column "Equation" |
| "Type de données" (data type) | `Number` | `Number` | `Boolean` |
| "Minimum", "Maximum" | Empty | Columns "Min" and "Max" | Not shown |
| "Associations" | 0 | 0 | 0 |

<img alt="Sheet of an AT command: only the command ATSHDADBF1 is filled in." src="../images/abrp/05-command-at.png" width="280" align="top"> <img alt="Sheet of the command 2291C8: key soe, equation INT24(A:B:C), type Number, minimum 0, maximum 60000." src="../images/abrp/06-command-number.png" width="280" align="top"> <img alt="Sheet of the command 223050: key is_charging, equation A==1, type Boolean, no bounds, 0 associations." src="../images/abrp/07-command-boolean.png" width="280" align="top">

There is no button to confirm a sheet: go back to the list with the arrow at the top left, and the app keeps what was entered. [ABRP's help](https://abrp.featurebase.app/en/help/articles/2478825-obd-pid-editor) mentions an "update" button, which the app used here in December 2026 does not have. The configuration as a whole is saved at step 10, on the test screen.

Once everything is entered, the list reads as below (the two screenshots overlap), and the editor screen counts 7 initialisation commands and 22 data commands.

<img alt="Data commands, first part: from ATSHDADBF1 to ATCRA18DAF1DA." src="../images/abrp/08-data-commands-1.png" width="280" align="top"> <img alt="Data commands, second part: from 229284 to 220296, the last one." src="../images/abrp/09-data-commands-2.png" width="280" align="top">

### Test, then save

7. **"Identifiant du paramètre de test"** (literally "identifier of the test parameter", a clumsy translation of "test PIDs"), on the editor screen: tap it to open the test screen, "Tester les PID".
8. **"Démarrer"** (start): the app connects to the adapter, sends the initialisation commands, then the data commands. If the connection fails, see [If something does not work](#if-something-does-not-work).
9. **Read the result.** The initialisation and the data commands must read "Réussi" (succeeded). The keep-alive command reads "Inutile" (not needed), which is normal since it is empty. Then scroll through "Données TLM analysées" (parsed telemetry data): each of the sixteen keys of the table must have a value. The app adds `power` and `speed` itself. Compare `odometer`, `ext_temp` and `soc` with the dashboard; for `soc`, a gap of about 3 points is normal near empty and near full (see the notes of the configuration).
10. **"Sauvegarder"** (save), once the test has succeeded.

<img alt="Test screen: result of the three groups of commands (9), log, parsed values, Save button (10), Start button (8). The identifiers and the voltage are masked." src="../images/abrp/10-test.png" width="280" align="top">

Afterwards:

- In "Données temps réel" (live data) of the vehicle, the values read by this list must say "OBD", with a recent age. Others, such as the range or the capacity, may come from another source, and this screen does not show every key of the list.
- "Soumettre la configuration" (submit the configuration) and "Réinitialiser la configuration" (reset the configuration) are not needed.
- The list is [stored on the phone](https://abrp.featurebase.app/p/enable-obd-pid-editor-in-web-interface-for-protocol-porting), according to ABRP's team: expect to enter it again on another phone.
- Do not publish a screenshot of the test as it is: its log shows the identifier of the adapter and a vehicle number, and its values include the odometer.
- Remove the adapter when you leave the car. ABRP [warns](https://abrp.featurebase.app/en/help/articles/8378485-link-your-vehicle-via-an-obd-device) that all the BLE adapters it knows accept a connection from anyone nearby at certain times.

### If something does not work

| What you see | What to check |
|---|---|
| "Adaptateur OBD" is not offered | The vehicle chosen in ABRP: without this line, ABRP does not support OBD for it. ABRP's team [announced](https://abrp.featurebase.app/p/obd-support-for-renault-5-e-tech) this support for the Renault 5 in July 2025, without naming the versions. On the studied car, OBD was used with a custom model, made from ABRP's Renault 5 E-Tech 52 kWh (see [Vehicle model](#vehicle-model)). The other way is Car Scanner, see [09-car-scanner.md](09-car-scanner.md) |
| The adapter is not found, or the initialisation fails | The car is on, the adapter is a BLE one, the phone lets ABRP use Bluetooth, and no other app is connected to the adapter |
| The test says that the adapter is not connected, although "Données temps réel" shows it connected, with its values | A bug of the app, seen with version 8.0.3 on an iPhone and [reported to ABRP](https://abrp.featurebase.app/en/p/obd-pid-editor-unable-to-test-and-save-custom-pids) (a post that other users could not see yet in December 2026). The app seems to keep reading the adapter in the background. Unplug the adapter from the OBD socket, plug it in again and tap "Démarrer" at once. Repeat if needed, until the test succeeds: the configuration can then be saved |
| All the values of one ECU are missing | The three `AT` lines placed before them, and their order |
| One value is missing | The command, the key and the equation of that line, then its bounds |
| The remaining energy shows 0 | The equation of `soe` must give Wh, not kWh |
| Live data still follow an equation that you have changed | Save again, close the app, open it and look at the equation in the editor. This may not be enough: [another user](https://abrp.featurebase.app/p/obd-pid-editor-custom-soc-equation-not-applied-during-live) did it, the test showed the new equation, and the live data kept the old one. That report had no solution in December 2026 |

The first two rows follow the answers of ABRP's team and [its help](https://abrp.featurebase.app/en/help/articles/8256644-i-cannot-seem-to-link-my-vehicle-via-obd-what). The connection failure, its workaround and the zero energy were seen on the studied car. The last row follows the report that it links to, and was not seen on the studied car. The other rows are deduced from the way the list works.

## Vehicle model

The configuration of this page tells ABRP what the car is doing. The vehicle model tells it how much the car consumes and how fast it charges, and a plan is built on that. ABRP's own model for this version is "Renault 5 E-Tech", trim "EV52", year 2025. The owner changed it in ABRP's editor of custom models and shares the result, so that anyone with this version can add it.

- **Import link:** <https://abetterrouteplanner.com/home/app/vehicles/import/01a1e324-036f-7aee-b1dd-c7f38515ebc9>
- **Vehicle model ID:** `01a1e324-036f-7aee-b1dd-c7f38515ebc9`

Compared with ABRP's model, it plans about 3 % less consumption at 90 km/h, 3 % more at 110 km/h and 8 % more at 130 km/h, and it charges along a curve drawn from published tests. It came closer to the real consumption on the owner's trips, on average, but nothing proves it for another car. To import it, the next two parts are enough: the rest says where each value comes from.

It works without an OBD adapter. To use it with the configuration of this page, add the model first, choose it in ABRP, then connect the adapter: ABRP links the adapter to one saved vehicle.

### Which car it suits

- **The Renault 5 E-Tech 52 kWh, 110 kW (150 hp), before the update of the model range announced at the end of August 2026** ("26a" here). The name of the model says 2026, but the tests and the data sheets behind it describe cars built since 2024, with the same battery and the same motor.
- **After that update ("26b"), the consumption it forecasts is probably too high.** Renault now announces up to 430 km WLTP instead of 410 km, with [a lower ride height, new mirrors and optimised battery electronics](https://www.electrive.com/2026/08/25/renault-5-gains-more-range-and-new-entry-level-lfp-version/). We found no announced change of fast charging for this battery: Renault still gives 100 kW, and 30 minutes from 15 to 80 %.
- **Not the 40 kWh version, the Five or the Alpine A290,** whose battery, power or body differ.

### Add it to ABRP

1. **Open the import link** in a browser and sign in to ABRP. An account is needed: without one, the link only leads to the sign-in page.
2. **Choose "Add vehicle".** The page is called "Enter a vehicle model ID", and the ID is already filled in. It does not show the values.
3. **Check the values:** on the "Custom Vehicles" page of ABRP's website, open the new vehicle. Its summary should match the image below.
4. **Choose it in the app:** according to [ABRP's help](https://abrp.featurebase.app/en/help/articles/5577371-select-and-save-a-vehicle), custom models are at the top of the vehicle list, under "Custom vehicles".

<img alt="Summary of the custom model in ABRP: each changed setting, with the value of ABRP's model then the new one. The same values are in the table below." src="../images/abrp/11-model-summary.png" width="280" align="top">

**If the link does not work,** open [the vehicles page](https://abetterrouteplanner.com/home/app/vehicles) of ABRP's website and choose "Add vehicle", then "Import from ID". If the ID does not work either, start from "Renault 5 E-Tech", trim "EV52", and copy the values below. Set "Physical properties" to "Custom": on "Inherit", ABRP computed exactly the consumption of its own model in our simulations, as if the range entered did not count.

We read these steps in the public code of ABRP's website, and did not import the model with another account. ABRP says that the link lets others "create a custom vehicle with the same configurations", so an imported model is probably a separate copy, which does not follow the later changes of the original.

### Values

These are the values of 28 December 2026, so that the model can be entered by hand.

| Setting | This model | ABRP's model | Where the value comes from |
|---|---|---|---|
| Trim, Model year | 52 kWh 150 ch – 26, 2026 | EV52, 2025 | Name of the version (ch means hp) |
| Heat pump | Yes | No | [Renault's data sheet](https://cdn.group.renault.com/ren/gb/transversal-assets/brochures/mobile-brochure-tech-spec/mobile-tech-spec-R5.pdf) for this version. It changed nothing in our simulations, down to -5 °C |
| Charge curve | Power curve, 23 points | Generated by ABRP | Published tests, see [Charge curve](#charge-curve) |
| Peak DC | 100 kW | 103 kW | Data sheet. It is the top of the curve, not a field to fill in |
| Max AC power | 11 kW | Not shown | Data sheet |
| Cycle, then Range | @110 km/h, 287 km | @110 km/h, 299 km | Estimate, see [Consumption](#consumption) |
| Physical properties | Custom | Not shown | Needed for the five settings below |
| Kerb weight | 1449 kg | Not shown | [Renault](https://cdn.group.renault.com/ren/ie/brochures/r5-brochure.pdf.asset.pdf/1774605299826.pdf): 1449 to 1460 kg, without the driver |
| Height | 1498 mm | Not shown | [Renault](https://www.renault.fr/faq-vehicules/r5-e-tech-electrique/dimensions-poids-habitabilite.html) |
| Width | 1808 mm | Not shown | The same page. The owner's manual gives it with the mirrors folded, and 1774 mm without them |
| Body shape | Hatchback/Wagon | Not shown | Five-door body |
| Aerodynamic efficiency | 0 %, slider fully to the left ("Boxy") | 50 % | Simulated trips, see [Consumption](#consumption) |

The other settings are those of ABRP's model, and they agree with the car: single motor, FWD, 52 kWh usable, CCS, 400 V, NMC, DC preconditioning on "Yes". The model holds no battery voltage: with a power curve, the editor has no field for it.

### Charge curve

In the editor, choose "Power curve", then enter the 23 points:

| SoC (%) | kW | SoC (%) | kW | SoC (%) | kW |
|---|---|---|---|---|---|
| 0 | 85 | 40 | 86 | 80 | 45 |
| 5 | 95 | 45 | 80 | 85 | 36 |
| 10 | 100 | 50 | 75 | 90 | 33 |
| 15 | 100 | 55 | 70 | 92 | 30 |
| 20 | 100 | 60 | 65 | 95 | 20 |
| 25 | 98 | 65 | 61 | 98 | 15 |
| 30 | 95 | 70 | 57 | 100 | 12 |
| 35 | 90 | 75 | 53 | | |

<img alt="The curve in ABRP's editor: 85 kW at 0 %, 100 kW from 10 to 20 %, then a slow fall to 45 kW at 80 % and 12 kW at 100 %." src="../images/abrp/12-model-charge-curve.png" width="400" align="top">

These points were not read on the studied car. They come from medians of published tests and curves, rounded, with values interpolated between them. Besides the sources of the table below, Fastned's curve, two tests of the Alpine A290, which has the same battery, and the published readings of another owner were used. We opened the sources of the table again in December 2026:

| Source | Peak | At 50 % | At 80 % | 10 to 80 % |
|---|---|---|---|---|
| This curve | 100 kW | 75 kW | 45 kW | About 31 min, computed by ABRP |
| [Input](https://www.inputmag.dk/elbilguiden/ladekurve/), measured at 21 °C | 101 kW | 78 kW | 50 kW (at 79 %) | 31 min |
| [Automobile Propre](https://www.automobile-propre.com/articles/essai-renault-5-electrique-les-temps-de-recharge-et-de-voyage-de-notre-supertest/), measured | 102 kW | 75 kW (chart) | 49 kW | 30 min |
| [ADAC](https://assets.adac.de/image/upload/Autodatenbank/Autotest/at6481-renault-r5-e-tech-electric-150-comfort-range-52-kwh-techno/renault-r5-e-tech-electric-150-comfort-range-52-kwh-techno.pdf), measured | 103 kW | About 76 kW (chart) | 50 kW | 30 min |
| [Caradisiac](https://www.caradisiac.com/renault-5-electrique-les-vraies-consommations-et-autonomies-sur-route-autoroute-et-en-ville-211982.htm), measured | 101 kW | About 75 kW (chart) | 43 kW | 31 min |
| [evkx](https://evkx.net/models/renault/5/5_e-tech_52kwh_150hp/chargingcurve/), origin of the curve not stated | 100 kW | 75 kW | 45 kW | 31 min |

Its limits:

- **It is lower than the median of these sources in places.** They agree within about 2 kW from 10 to 75 %. At 80 %, the curve has 45 kW and the median about 48 kW; at 95 %, 20 kW and about 32 kW. Below 10 %, it rests on evkx alone.
- **It is for a warm battery.** With a battery at 8 to 10 °C, [Automobile Propre](https://www.bevolt.com/fr-fr/automobile/essais-et-tests/supertests-electrique/256480-supertest-0-c-la-renault-5-e-tech-a-t-elle-peur-de-lhiver/) measured 36 minutes from 10 to 80 %, and 31 minutes after preconditioning. [Auto Express](https://www.autoexpress.co.uk/renault/5) never saw more than 87 kW.
- **It is only partly checked on the studied car.** During the only fast charge followed in detail on the car's battery computer (BMS), the power agreed with the curve over most of the charge. It was lower at the start, when the battery was not warm yet. Neither the 100 kW part nor the end of the curve was followed in detail. The other fast charges, except those up to 100 %, lasted a few percent longer than ABRP computes.
- **The very end is uncertain.** The curve gives about 25 minutes from 80 to 100 %. The tests of Input and Automobile Propre show 100 % after 20 to 22 minutes, but in the second one the charge only stopped after 33 minutes, and Auto Express counts 34 minutes. On the studied car too, the end of a charge up to 100 % took longer than computed. Do not rely on this curve to plan a fast charge up to 100 %.

### Consumption

- **Range at 110 km/h.** 52 kWh over 287 km make 181 Wh/km, which ABRP calls the [reference consumption](https://abrp.featurebase.app/en/help/articles/3305478-reference-consumption). It is an estimate drawn from two series of published tests, those of Automobile Propre and of Bjørn Nyland, and ABRP's calibration on the studied car agreed with it. With a third series, that of ArenaEV, the average would be nearer to 295 km. It is a starting point: with live data, ABRP can calibrate this value on your own car.
- **Aerodynamic efficiency.** Trips of the owner were simulated in ABRP with six positions of this slider: the further to the left, the closer the forecasts came to the real consumption, on average. ADAC's measurements point the same way: a drag coefficient of 0.32 and a frontal area of 2.33 m². For a hatchback, the public code of ABRP's editor goes from 0.33 at 0 % to 0.23 at 100 %, and draws a frontal area of 2.30 m² from this height and this width. ABRP does not document this slider, and we do not know whether its planner uses the same numbers.
- **Limits of this setting.** The six positions were simulated at speeds 5 % above the limits, which favours the lowest forecast, and the test was not repeated at the limits. The way consumption rises with speed in the published tests would rather suit a position between 15 and 65 %. The effect is small: between 0 and 50 %, less than 2 % at a steady 90 to 130 km/h, and about 3 % in town.

### Is it more accurate than ABRP's model?

On the owner's trips it was, on average. Nothing proves it for another car. Both models were compared in December 2026 through consumptions computed by ABRP.

**On the trips of the studied car,** replayed on about fifteen routes:

- the total energy was right within 2 % with both models;
- route by route, the average error was smaller with this model, which was the closer one on a little more than half of the routes. It mainly avoids the largest errors: ABRP's model had slightly more routes within 10 % of the real consumption;
- ABRP's model counted too much at low speed and too little on the motorway. This model has the same fault, but its error is less than half as large;
- limits: one driver, one car, one autumn, very little motorway, about half of the routes driven only once, and simulations without wind or traffic.

**On an almost flat route, mostly motorway, at 20 °C,** in Wh/km, next to the consumptions published by tests at these speeds, made between 14 and 20 °C when the temperature is given:

| Speed | This model | ABRP's model | Published tests |
|---|---|---|---|
| 90 km/h | 143 | 147 | [126](https://www.arenaev.com/renault_5_etech_real_world_range_test-news-5004.php), [136](https://www.zerofy.net/ev-database.html), [145](https://www.automobile-propre.com/articles/essai-renault-5-electrique-toutes-les-consommations-et-autonomies-mesurees-de-notre-supertest/) |
| 110 km/h | 185 | 179 | 186 |
| 130 km/h | 236 | 219 | 199, 216, [234](https://www.largus.fr/actualite-automobile/renault-5-electrique-2024-quelle-est-son-autonomie-reelle-30036597.html), 236 |

This model follows the tests with the highest consumptions, those of Automobile Propre (145, 186 and 236) and L'argus (234). The winter article of Automobile Propre gives 226 instead of 236 for the same measurement. At 130 km/h, ABRP's model is closer to ArenaEV (216) and Caradisiac (199).

At a steady speed, this model is therefore on the cautious side of the published tests. On the motorway trips of the studied car, its forecast was still a little too low: keep a margin at arrival.

ABRP's own charge curve was not compared with real charges.

## What the editor offers

- The OBD protocol version (`7`), a keep-alive command, initialisation commands sent once to the ELM327 adapter, and data commands sent in a loop, in order.
- Each data command has a telemetry key, an equation and a type. A `Number` also has a minimum and a maximum; a `Boolean` has neither, and its equation is a condition such as `A==1`. No field designates the ECU. "Associations" replace chosen results of the equation by another value; this configuration uses none.
- A test button, a "submit configuration" button and a "reset configuration" button. The save button is on the test screen.

### Telemetry keys

From the ABRP Telemetry API documentation:

| Key | Unit | ABRP description |
|---|---|---|
| `soc` | % | State of charge, preferably the dashboard one |
| `power` | kW | Instantaneous power, positive out of the battery, negative while charging |
| `speed` | km/h | Vehicle speed |
| `is_charging` | 0 or 1 | 1 while charging |
| `is_dcfc` | 0 or 1 | 1 for DC fast charging |
| `is_parked` | 0 or 1 | 1 if P is engaged or the driver has left |
| `capacity` | kWh | Estimated usable capacity |
| `soe` | kWh | Energy in the battery |
| `soh` | % | State of health |
| `ext_temp` | °C | Outside temperature |
| `batt_temp` | °C | Battery temperature |
| `voltage` | V | Pack voltage |
| `current` | A | Pack current, same sign as `power` |
| `odometer` | km | Odometer |

`kwh_charged`, `soc_bms`, `soc_factor`, `batt_temp_min`, `batt_temp_max` and `vehicle_reported_speed` are offered by the app's selector but absent from that documentation.

For its consumption calibration, ABRP asks for `speed`, `power` and `is_charging` at least every 10 s and recommends 5 s. The loop must stay short.

### Equations

`A`, `B`, `C`... are the data bytes, `A` being the first byte after the echo `62 xx xx`. An equation reads one command only. The app's syntax differs from the README of ABRP's PID repository: the app uses `INT16(A:B)`, `INT24(A:B:C)` and `INT32(SIGNED(A):B:C:D)` with colons.

### Several ECUs: AT commands inside the loop

The header is not a field of the command. ABRP's official Zoe Ph2 list nevertheless queries two ECUs by putting AT commands in the loop, and the editor accepts them there without key or equation. The header, the receive filter and the flow-control header must all be switched at each change.

Functional addressing with a wide receive filter was not retained: several DIDs exist on several ECUs, and nothing says ABRP sorts responses by sender.

## Configuration

Protocol: `7`. Keep-alive command: left empty.

Initialisation: `ATZ`, `ATE0`, `ATAL`, `ATCP18`, `ATSP7`, `ATFCSD300000`, `ATFCSM1`.

Loop:

| Command | Key | Type | Equation | Min | Max |
|---|---|---|---|---|---|
| `ATSHDADBF1`, `ATCRA18DAF1DB`, `ATFCSH18DADBF1` | | | | | |
| `2291C8` | `soe` | `Number` | `INT24(A:B:C)` | 0 | 60000 |
| `229003` | `soh` | `Number` | `0.01*INT16(A:B)` | 50 | 105 |
| `229012` | `batt_temp` | `Number` | `INT16(A:B)/16-40` | -40 | 80 |
| `229013` | `batt_temp_min` | `Number` | `INT16(A:B)/16-40` | -40 | 80 |
| `229014` | `batt_temp_max` | `Number` | `INT16(A:B)/16-40` | -40 | 80 |
| `229006` | `voltage` | `Number` | `0.0009765625*INT32(A:B:C:D)` | 230 | 420 |
| `229284` | `current` | `Number` | `0.001*INT32(SIGNED(A):B:C:D)*-1` | -400 | 600 |
| `229002` | `soc` | `Number` | `0.01*INT16(A:B)` | -5 | 105 |
| `229243` | `kwh_charged` | `Number` | `0.001*INT32(A:B:C:D)` | 0 | 1000000 |
| `229001` | `soc_bms` | `Number` | `0.01*INT16(A:B)-3` | -5 | 105 |
| `ATSHDADAF1`, `ATCRA18DAF1DA`, `ATFCSH18DADAF1` | | | | | |
| `22F4A6` | `odometer` | `Number` | `0.1*INT32(A:B:C:D)` | 0 | 1000000 |
| `2201F0` | `vehicle_reported_speed` | `Number` | `0.01*INT16(A:B)` | 0 | 200 |
| `22F446` | `ext_temp` | `Number` | `A-40` | -40 | 80 |
| `223050` | `is_charging` | `Boolean` | `A==1` | | |
| `223088` | `is_dcfc` | `Boolean` | `A==1` | | |
| `220296` | `is_parked` | `Boolean` | `A==1` | | |

Notes:

- **`soe` in Wh.** The API documentation says kWh, but with an equation in kWh the app shows zero. Keep Wh.
- **Bounds** come from the published characteristics of the pack (92 NMC cells in series, 110 kW motor, 100 kW DC charging), with margins. They are not manufacturer thresholds. The upper bound of the voltage is wide on purpose: at the end of the one full charge logged, the pack reached about 396 V, which is an observation, not a limit published by the manufacturer.
- **Signedness.** `SIGNED` is used only for the current. Voltage and odometer are unsigned.
- **`soc`** receives the user state of charge of the BMS (`9002`), without a correction. It is not the percentage of the dashboard, which ABRP asks for when possible: none of the DIDs read so far holds that one. On the studied car, `9002` reads about 3 points higher than the dashboard near empty, stays within about one point of it in the middle of the scale (roughly 45 to 70 %), and reads about 3 points lower near full. ABRP may therefore show a few percent left when the dashboard is close to 0: allow for it when choosing the state of charge at arrival. The value is sent as it is because the gap was measured on one car only, and may change with the version, the state of health, the temperature or the software.
- **Percentage of the dashboard, experimental.** It can be computed from `9002`, and an earlier version of this page did so. The formula was fitted on one car only, so it is no longer recommended here. What is known of it is in [04-findings.md](04-findings.md), under "Displayed state of charge (experimental)".
- **`soc_bms`** receives the real state of charge (`9001`). The role of this key is not documented, and the app displays `soc`, not `soc_bms`. It can be left out.
- **`kwh_charged`** receives a total that only grows: the energy that enters the battery during its charges. Its increase was checked, not its absolute value. ABRP does not document whether it expects a total or the energy of the session; a comment in a third-party client, [saic-java-client](https://github.com/SAIC-iSmart-API/saic-java-client), says "typically a cumulative total, but also supports individual sessions". The energy added that the app shows for a charge did not seem to come from it in the one charge seen with this key (see "Behaviour of the app"), and no other use is known. It can be left out.
- **`is_charging`, `is_dcfc`** are useful. ABRP asks for the first to calibrate the consumption, although the app showed an AC charge without it; that it tells DC from AC without the second is only deduced. Fallbacks: `DA` `3185` for the first (1 or 2), `DA` `305A` equal to 2 for the second. Do not use `304B` or `3048`, which start before the charge, nor `DD` `5015`, blind to DC charging.
- **`is_parked`** is an approximation: the car has no P position, so the list reads the parking brake. It reads 0 at a short stop with the foot on the brake, and it once read 0 with the brake applied, during a long sleep before the ignition was switched on; it read 1 in the three other logs that caught the car asleep. The selector position is another possibility: `22020D`, equation `A==3` (N, the rest position of this car). It read N in every log with the car off, asleep or charging, and D or R while driving and at stops in gear. But it takes any passage through N for a parked car: in one log it read N for a few seconds in the middle of a manoeuvre, with the parking brake released. It has not been tried in the app, so the list keeps the parking brake. The key can also be left out.
- **`odometer`** is read on the supervisor. `DB` `925F` (raw / 100) gives the same value and is the fallback. Do not use `DB` `91CF`: it is the mileage stored by the battery, rewritten by steps and therefore behind the odometer by an amount that varies.
- **`vehicle_reported_speed` rather than `speed`:** this is the key that ABRP's Renault lists use for the speed read on the socket. `speed` is fed by the phone's GPS.

### Status of each key

What our logs say of each reading, whatever the app does with it.

| Key | DID | Status |
|---|---|---|
| `soe`, `batt_temp`, `batt_temp_min`, `batt_temp_max` | `DB` `91C8`, `9012` to `9014` | Confirmed: the energy follows what the battery exchanges, the temperatures equal the mean and the extremes of the twelve probes |
| `soh` | `DB` `9003` | Never changed in our logs, so its scale rests on the open sources |
| `voltage` | `DB` `9006` | Confirmed: equals the sum of the 92 cell voltages. `9005` gives the same voltage in two bytes |
| `current` | `DB` `9284` | Sign and scale confirmed by the energy counters, while driving and in both charge types |
| `soc` | `DB` `9002` | Confirmed as the user state of charge, which the supervisor and Mode 01 copy. The dashboard shows another scale |
| `kwh_charged` | `DB` `9243` | Its increase is confirmed: it counts the energy that enters the battery during a charge, and the supervisor counter `DA` `3061` rises with it. Its absolute value was not checked |
| `soc_bms` | `DB` `9001` | Confirmed as the real state of charge: the supervisor publishes the same value (`DA` `3011`) |
| `odometer` | `DA` `F4A6` | Confirmed: same value as `DB` `925F`, and the dashboard shows its whole part |
| `vehicle_reported_speed` | `DA` `01F0` | Confirmed: equal to the brake ECU speed, to 0.01 km/h. `F40D` is only its whole part, hence half a km/h too low on average, for the same request time |
| `ext_temp` | `DA` `F446` | Confirmed: equal to the dashboard within one degree |
| `is_charging` | `DA` `3050` | Confirmed: 1 during two DC and two AC charges, and in the first minutes of two other AC charges, 0 while plugged in waiting for a scheduled start. Back to 0 at the end of an AC charge with the plug still in, at the limit of the driver as with a full battery. Only the static scan, made with an AC charge at its limit and the mains still feeding the car, read 1 there |
| `is_dcfc` | `DA` `3088` | Confirmed on two fast charges: 1 only while the fast charge is active. `305A` is 2 from plugging in until unplugging |
| `is_parked` | `DA` `0296` | Confirmed as the state of the parking brake, which is not quite "parked" |

## Behaviour of the app

Observed with the list above, unless a line says otherwise. The equation of `soc` then computed the percentage of the dashboard; the plain `9002` was used in the app with the first version of the list only:

- AT commands are accepted in the loop and the switch from `DB` to `DA` works.
- At standstill and not charging, the test button gets a value for each of the sixteen keys, and the three `Boolean` keys read as expected (parked, not charging).
- At the start of an AC charge, the test button gets a value for each key again: `is_charging` and `is_parked` read 1, `is_dcfc` reads 0, and `kwh_charged` had grown since the charge began. The app showed its charging screen, but that screen had begun before the adapter was connected to the app, from another source of data: what `is_charging` triggers is not known.
- The app displays `soc`, not `soc_bms`. The percentage computed by the formula then in the list, since revised, was within one point of the dashboard in the two comparisons made: at a mid-range state of charge, where the plain `9002` would have been too, and near empty, on arrival from a long drive, where the plain `9002` would have read about 3 points too high.
- `soe` does not change the capacity that the app displays.
- `power` is displayed without being assigned: the app computes voltage times current.
- In the history of the app, where almost all the charges predate this list, the energy added by a charge is, for most of them, the rise of the state of charge that the app received multiplied by the capacity it holds for the car, not a metered energy. One charge was seen with `kwh_charged`, while it was still running: the value shown was well below the energy that had entered the battery, and fits a partial rise of the state of charge better than the counter. That is a clue, not a proof.
- With the first version of the list, which had no `is_charging`, a "charging" graph appeared during an AC charge, and not at standstill with a small consumption.
- With that same version, regeneration while driving was not counted as charging.

Deduced, not verified:

- ABRP detects charging from the sign of the power, probably crossed with speed.
- ABRP tells AC from DC charging by the power, compared with the limits of the vehicle model.
- `capacity` comes from the vehicle model, or from the ABRP app installed in the car.

## Keys left unassigned

| Key | Opinion |
|---|---|
| `power`, `speed`, `capacity` | Computed or provided by ABRP |
| `soc_factor` | Present in the editor, in no official list; role unknown |

## Sources compared in the logs

Each quantity was then compared on the supervisor, on the ECU that produces it and in Mode 01, on precision, reliability and speed (measurements in [04-findings.md](04-findings.md)). The configuration above follows the result. The only choice it changed is the speed, now read on `01F0`; the first version of this page used `F40D`.

- **Current, energy, state of health, battery temperatures:** the BMS is the only fine source. `F49A` on the supervisor and Mode 01 PID `9A` give a current refreshed once a second and late by about as much: a fallback, not an equivalent.
- **State of charge, pack voltage, odometer:** several readings give the same value. The one closest to its source is the finest, for the same request time.
- **Mode 01** is never the best choice: truncated values, more lag, and 150 to 300 ms per request when it alternates with service `22`.
- **Cost:** about 45 ms per read and as much again for each change of ECU. The list above needs one change per loop in each direction, and takes about two seconds in ABRP, according to the time stamps of a single loop: ABRP needs about twice as long per command as Car Scanner. That is within the 5 s it recommends.

## Still to check

1. In the app, a DC charge and the end of a charge: `is_charging`, `is_dcfc`, and whether ABRP uses `kwh_charged` at all.
2. In the app, the plain `9002` next to the dashboard near empty and near full, and what the gap does to the forecast at arrival.
3. In the app, the speed read on `01F0` and `is_parked` while driving, and the selector `020D` in place of the parking brake for `is_parked`. These DIDs were followed on the road, but in Car Scanner and Pelican.
4. The experimental formula of the displayed percentage: at other temperatures, with other software levels and on other cars.
5. The role of `soc_bms` and `soc_factor` in the app.
6. The vehicle model: what its import link shows to another ABRP account, whether an imported model follows the changes of the original, and how it compares with ABRP's model on other cars.

## Sources

- ABRP help, "OBD PID editor": https://abrp.featurebase.app/en/help/articles/2478825-obd-pid-editor
- ABRP help, "Link your vehicle via an OBD device": https://abrp.featurebase.app/en/help/articles/8378485-link-your-vehicle-via-an-obd-device
- ABRP help, "I cannot seem to link my vehicle via OBD": https://abrp.featurebase.app/en/help/articles/8256644-i-cannot-seem-to-link-my-vehicle-via-obd-what
- ABRP article, "Vehicle Missing in ABRP? Now You Can Add it Yourself.", on custom models: https://abetterrouteplanner.com/resources/article/2026-10-05_custom-vehicle-models
- ABRP PID lists, `renault/zoe2.json` as a model: https://github.com/iternio/ev-obd-pids
- ABRP Telemetry API: https://documenter.getpostman.com/view/7396339/SWTK5a8w
