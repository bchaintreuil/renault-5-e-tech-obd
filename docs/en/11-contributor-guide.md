# Contributor guide: from a question to a confirmed reading

French version: [../fr/11-contributor-guide.md](../fr/11-contributor-guide.md)

You have a car, an OBD adapter and a phone, and you want to help. This page shows how to find a reading on your own car, work out what it means, prove it, and share the result.

**New here?** Read the [safety rules](#safety-rules), [plug in and connect](#plug-in-and-connect), then do test A of [Where to begin](#where-to-begin). Come back to the rest when you need it. If your car belongs to the updated range ("26b" on Renault's French site), we have no reading of it at all: this first test already teaches us something.

The examples use two apps, Pelican and Car Scanner. The method is the same with any app that lets you send a request of your choice and record the answers. The full rules are in [01-method.md](01-method.md), and the list of tests in [05-test-protocol.md](05-test-protocol.md).

## The method in six steps

1. [Find the ECU](#step-1-find-the-ecu): which part of the car knows this value?
2. [Find the DIDs](#step-2-find-the-dids): which identifiers does this ECU answer?
3. [Record](#step-3-record): what do they return, second by second?
4. [Isolate the role](#step-4-isolate-the-role): which one reacts to what I do, and only to that?
5. [Find the scale](#step-5-find-the-scale): how does the raw number become a speed, a voltage, a state?
6. [Confirm or reject](#step-6-confirm-or-reject): does it still hold against another source, or a second time?

A wrong lead ruled out is a result too: it saves the next person from trying it again.

Four words to know. An **ECU** is one of the computers of the car, reached through an address. A **DID** is the number of a reading in that ECU, such as `02D2`; the apps often call it a PID. **Service `22`** is the request that reads a DID. **Raw** is the number as the car sends it, before any conversion.

## Before you start

### Safety rules

- **Read only.** Send nothing but service `22` and the standard OBD-II modes `01` and `09`. In the apps, leave alone the ECU scan of Car Scanner (it also tries to open diagnostic sessions and reads fault codes), fault clearing, coding, adaptations, service functions, "action" sensors and diagnostic session settings. The OBD terminal of Pelican and the terminal of Car Scanner send whatever you type: you do not need them here.
- **Safe tests.** At standstill: level ground, away from traffic, parking brake on, since N does not lock the wheels, and a foot on the brake to move the selector. On the road: clear and dry, nobody behind, within the speed limits, driver aids on. All the rules are in [05-test-protocol.md](05-test-protocol.md#1-safety-rules).
- **No phone in your hand while driving.** Start the recording before you leave, stop it once parked, or let a passenger do it.
- **At your own risk.** The owner's manual advises using only accessories approved by Renault on the diagnostic socket: it warns of serious disturbances of the electronic systems, a risk of serious accidents and a breach of privacy. If a warning appears on the dashboard, park as soon as it is safe, then unplug the adapter and note the message.
- **Unplug the adapter when you leave the car.** It draws on the 12 V battery, and any nearby phone may be able to connect to it.
- **Some ECUs hold personal data.** Never sweep `745`, `799` and `7CA`, and do not read `0106` on `7AA` (see [03-11-bit-bus.md](03-11-bit-bus.md)).

### What you need

| | What to check |
|---|---|
| Adapter | It must be ELM327 compatible. An iPhone needs Bluetooth LE, Wi-Fi or a Bluetooth adapter certified by Apple. Check the exact name: according to its maker, the vLinker MC, without a plus sign, works with Android and Windows only, and the vLinker MC+ works with Android and iPhone. For Pelican, see its [list of tested adapters](https://pelican.clutch.engineering/handbook/obd/tested-scanners) |
| Car Scanner | iPhone and Android. Enough for the whole method, except the sweep of an ECU. Some features need the paid version: check yours |
| Pelican | iPhone and iPad only. Its PID Detector sweeps an ECU. In December 2026, it is not part of the free plan |
| Something to take notes with | At standstill, a notebook. On the road, a voice recorder: say what you do, when you do it |

One app at a time on the adapter: close the other one first. The names of screens and buttons below come from the public pages of the two apps in December 2026, or from our own use. Your version, or your language, may show others.

### Plug in and connect

1. With the car parked, plug the adapter into the OBD socket: driver's side, above the footrest, according to a maker of OBD tools.
2. Switch the ignition on: press the start button without touching the pedals. With a foot on the brake, the car becomes ready to drive ("READY").
3. On Android, pair the adapter in the Bluetooth settings of the phone. The vLinker MC shows up there under its name, with the code `1234`. On an iPhone, do not pair a Bluetooth LE adapter there: the app finds it by itself.
4. In Car Scanner, open the settings (the gear), then "Adapter". Choose the type of connection, Bluetooth on Android or Bluetooth LE on an iPhone, then "Select device" and your adapter.
5. If the app asks for a connection profile and your model is not listed, take Renault and "OBD-II".
6. Tap "Connect", and check that a standard sensor answers, for example the speed, at 0. As long as nothing answers, go back to points 2 to 4: creating sensors would not help.

With Pelican: Settings, "OBD scanning", switch it on, then "Connect over Bluetooth" and your adapter.

## Step 1: find the ECU

Ask yourself which part of the car produces the value, or needs it.

| You are looking for | Try first | Then |
|---|---|---|
| Battery: charge, voltage, current, cells, health, temperature | `DB` | `DA` |
| Charging, 12 V network | `DD` | `DA` |
| State of the car: ignition, selector, pedals, doors, cruise control | `DA` | |
| Motor and inverter: torque, motor speed | `DA` | `DF`, almost unexplored |
| Wheels, brakes, parking brake, acceleration | `2D` | |
| Heating, air conditioning, coolant | `DA` | `98`, almost unexplored |

- `DA` is the supervisor. It copies many values of the other ECUs, often with fewer decimals: when in doubt, start there.
- The 29-bit bus has eight addresses: the six of this table, `DC` and `D4`. Their DIDs are listed in this repository. The ECUs of the 11-bit bus are identified, but no list of their DIDs is published: see [02-ecus.md](02-ecus.md).
- An ECU may stay silent in one state of the car and answer in another. Silence with the ignition off proves nothing: try again with the ignition on, ready to drive, or while charging.

**Example.** You want to know how the car says that the hazard lights are on. It is a state of the car: start with `DA`. The brake ECU, `2D`, may know it too.

## Step 2: find the DIDs

### Look here first

Open [the sheet of the ECU](pids/) and search for a word with the "Find in page" function of your browser. To search all the ECUs at once, download [`data/pids-29bit.csv`](../../data/pids-29bit.csv) and open it in a spreadsheet: it is too large for GitHub to show it as a table. Four cases:

- **Identified or probable, `measured`:** someone followed it live. Repeating the test on your car is useful, above all if your car differs from ours.
- **Known from a source, never measured:** the notes end with "source only, not measured". There is a name, most often a formula, and nobody has checked them on this car. This is the best place to start: more than 200 DIDs are waiting, most of them on the battery and the brakes.
- **`hypothesis`:** a guess of ours. The notes say what it rests on. Prove it, or rule it out.
- **`unknown`:** nothing is known yet.

Skip the DIDs whose notes say never to publish the content: they hold numbers of the car or of its battery, or its usage history.

**Example.** In the sheet of `DA`, "hazard" gives `02D2`, identified and measured: 1 on, 0 off. In the sheet of `2D`, "hazard" gives `4B14`: the same meaning in the definitions of the Zoe, but never measured on the Renault 5. The second is a real question. The first is your control: if it stays empty while a standard sensor of the app answers, check the header and the command. If they are right, your car does not answer as ours does, and that is a result to report.

### Sweep an ECU, with Pelican

A sweep asks an ECU for every DID of a range and keeps those that answer. It serves to find DIDs that we have not seen, on a car that differs from ours, or to compare two states of the car. You do not need it to begin: without an iPhone or without Pelican, go to [Without Pelican](#without-pelican).

1. Park the car: the PID Detector refuses to work while it moves. Read the warning it shows first: a sweep may have unintended effects, and you alone are responsible for any damage.
2. **Strategy:** `Generic 29-bit`. On the 11-bit bus, it could also sweep the ECUs that hold personal data.
3. **ECUs:** one address only, to begin with.
4. **PIDs:** service `22` only, and a short range. The table of method M1 in [05-test-protocol.md](05-test-protocol.md#m1-snapshot-by-range-pelican-pid-detector) gives the useful ranges. Leave the diagnostic session settings alone.
5. Start. Allow about 15 seconds for 256 DIDs, and nearly an hour for the 65 536 DIDs of a whole ECU.
6. Read the grid: in light mode, black means that the DID answered, red that the ECU refused it. A grid that is mostly red is normal. Tap the grid, or the number of PIDs above it, to list the answers.

To see what an action changes, sweep the same short range twice, before and after. On a computer, [`tools/analysis/pelican_dids.py`](../../tools/analysis/README.md) turns the exports into a table that you can compare.

### Without Pelican

- **Supervisor and charger:** import [`r5-da-raw.csp`](../../data/carscanner/r5-da-raw.csp) (1 028 DIDs) or [`r5-dd-raw.csp`](../../data/carscanner/r5-dd-raw.csp) (127 DIDs) into Car Scanner, as explained in [09-car-scanner.md](09-car-scanner.md#importing-a-file). They give the first four bytes of each answer as a raw number, under the number of the DID alone. A sensor that stays empty is a DID that your car does not answer in that state. A DID that only your car has does not appear: that takes a sweep.
- **Other ECUs:** take the DIDs from the sheet, and create the sensors by hand (next step).

The odometer and the last charges are among these raw numbers, and nothing points them out: never publish a screenshot or a recording of these lists.

## Step 3: record

Read step 4 as well before you go to the car: it says what to do while the app records.

### Create a sensor in Car Scanner

If you already use the app, make a backup of its settings first. Then Settings, Sensors, Create new (+):

| Field | What to write | Example for `DA` `02D2` |
|---|---|---|
| Name | ECU, DID and your guess, with a question mark | `DA 02D2 hazard?` |
| Header | `DA`, then the address of the ECU, then `F1`. The first `DA` is the same for all of them | `DADAF1` |
| Command | Always `22`, then the DID: the app sends exactly what you type | `2202D2` |
| Commands before and after the request | Leave them empty | |
| Formula | The raw value, with no scale (table below) | `A` |
| Minimum, maximum | Bounds of the gauge | 0 and 255 |
| Unit | None for now | |
| Priority | `1/1` for what you test and for its references, slower for the rest | `1/1` |

| Size of the answer | Formula for the raw value |
|---|---|
| 1 byte | `A` |
| 2 bytes | `A*256+B` |
| 3 bytes | `A*65536+B*256+C` |
| 4 bytes | `A*16777216+B*65536+C*256+D` |

**Example.** The second sensor is on the brake ECU: name `2D 4B14 hazard?`, header `DA2DF1`, command `224B14`, formula `A`, everything else unchanged.

The size is in the column `length_bytes` of the CSV and in the sheets. The other functions (signed numbers, single bits, floats) are in the [documentation of the app](https://www.carscanner.info/custompids/). Record raw values: the recording keeps the result of your formula, not the answer of the car, and a wrong scale would hide what you are looking for.

### Choose what to read

- **Keep the list short.** The app reads 12 to 22 values per second in our logs. Ten sensors come back in about a second, a thousand in a minute or more.
- **Add one or two references:** values already understood that will show when each action took place, such as the speed (`2D` `4B04`) on the road or the selector (`DA` `020D`) at standstill.
- **Set aside what you do not need:** open "All sensors" and filter the list on a word that your sensors share (`hazard` for the example). In our recordings, the app read every sensor that passed the filter, on screen or not. The sensors of the car's profile are read as well, and slow everything down.

### Record and export

1. Before connecting, open "Data recording" on the main screen, and check that its switch is on.
2. Connect, display your sensors, filtered, and stay on that screen: according to the documentation of the app, only what is displayed is recorded.
3. Do your test (next step).
4. Tap "Disconnect" before you leave the app, otherwise the recording may be lost.
5. To see the curves in the app, open "Data recording", then the recording, and tick your sensors.
6. To export it as CSV on an iPhone, swipe the recording to the left, then "More", "Share". On Android, touch and hold it, then "Share".

The CSV holds one line per reading: the time in seconds since midnight, the name of the sensor, the value, the unit. It opens in any spreadsheet. To read the time in hours, divide it by 3 600: 52 200 becomes 14.5, that is 14:30.

With Pelican, following chosen DIDs over time means declaring them in a copy (a fork) of the OBDb repository of the car. This is for people who are comfortable with GitHub: see [06-tools.md](06-tools.md#custom-signalsets-loaded-from-a-fork).

## Step 4: isolate the role

### Write the hypothesis first

One sentence, before the test: "If this DID is the hazard lights, it goes from 0 to 1 when I switch them on, comes back to 0 when I switch them off, and nothing else moves it." Written afterwards, it always seems right.

### Pick the test that suits the guess

- **A state** (light, door, belt, selector): switch it, wait, switch it back, at least three times. It should take only a few fixed values, often two, and change at each action and only then. Trap: something else done at the same moment. For the selector, keep your foot on the brake during the whole test.
- **A speed, a torque, a power:** steady speeds, then an acceleration and a lift-off. It should follow the reference, and change sign if it is a torque, a power or a current. Trap: on the road, many values resemble the speed.
- **A temperature:** read it after a night outside, then after a drive or a charge. It should start near the outside temperature and move slowly. Trap: a slow counter.
- **A counter or an energy:** read it before and after a drive or a charge. It should only go up, and only in the situation it counts. Trap: a clock, which goes up all the time.
- **A setting or a limit:** change the setting, and nothing else. It should change with the setting, not with the driving. Trap: a value that needs a minute, or a restart, to follow.

The complete list, at standstill, on the road and while charging, is in [05-test-protocol.md](05-test-protocol.md#7-phase-a-standstill-tests).

### Rules of a good test

- **One action at a time.** Two actions together, and you cannot tell which one counted.
- **Hold it long enough** for the slowest sensor to be read twice. With a short list, 20 to 30 seconds are plenty.
- **Come back to the start, and repeat.** One change may be chance. Three in a row, at the right moments, seldom are.
- **Note the time of each action**, or say it aloud. The clock of Car Scanner may be ahead, by up to about a minute: find an action you are sure of in the recording, and shift the others by the same amount.
- **Try to prove yourself wrong.** Do what should not move it: the indicators, a door, the brake pedal.

### Read the recording

Look at one sensor at a time, on its curve or in the CSV, and ask: did it change at each action? Did it change at any other time? A DID that never moves is not useless: note in which states you tried it.

**Example.** Ignition on, car parked, two sensors: `DA` `02D2` and `2D` `4B14`. Switch the hazard lights on for 20 seconds, then off for 20 seconds, five times. Then the left indicator, then the right one. `02D2` should follow the hazard lights each time. What it does with the indicators is not recorded here: note it. Now look at `4B14`: whatever it does, it is not known here yet.

## Step 5: find the scale

A state has no scale: list its values and what each one means. A quantity needs a reference, read at the same moment: the dashboard, the GPS speed, the screen of the charging station, a thermometer, a standard Mode 01 PID, or a DID already identified.

Take at least three readings at very different values, and write the raw value next to the reference. The values below are made up:

| Raw | Reference | Raw / reference |
|---|---|---|
| 1 500 | 15 km/h | 100 |
| 5 000 | 50 km/h | 100 |
| 9 000 | 90 km/h | 100 |

The ratio is constant: the speed is raw / 100. If it is not, look at the differences: with raw values of 60, 75 and 90 at 20, 35 and 50 °C, the scale is 1 and the offset is 40, so the temperature is raw - 40.

Formulas seen often on this car: raw / 10, raw / 100, raw / 2.55 (a percentage in one byte), raw - 40 (a temperature).

A quantity that can be negative takes one of two forms in two bytes. Either zero sits in the middle, and the value is raw - 32 768. Or the raw value jumps from 0 to just under 65 536 when the quantity goes below zero: above 32 767, subtract 65 536, or use `ShortSigned(A,B)` as the formula.

One point proves nothing: with a single pair, a scale can always be found. A value that only looks plausible, 12 for a 12 V battery for example, is the trap that caught us most often.

## Step 6: confirm or reject

Before you call a DID confirmed:

- [ ] It agrees with an **independent source** (dashboard, GPS, charging station, standard PID), not with another copy of the same value; or it followed **several announced actions in two separate recordings**, not twice in the same one.
- [ ] You tried **the other explanations** you could think of, and they do worse.
- [ ] You know **what you did not test**: car asleep, charging, cold, at speed.

| What you have | What to claim |
|---|---|
| It agrees with an independent measurement, or several announced actions are found again in at least two recordings | confirmed |
| It behaves as expected in one or two recordings, with nothing independent to check it | probable |
| One observation, or a scale you do not understand | hypothesis |
| It moved when it should not have, or did not move when it should have | rejected: say so, with the reason |

The matching statuses and confidence indexes are in [01-method.md](01-method.md#statuses-and-confidence). When in doubt, claim less.

## Share the result

### What you may publish

| Yes | Never |
|---|---|
| The address of the ECU, the DID, the size of its answer | VIN, serial number, registration number, position |
| The list of the DIDs that your car answers | Odometer, counters, charge history, fault codes |
| The meaning, the states (`1` = on), the formula, the unit | The values read on your car, and the raw answers |
| Part numbers and software references (`F187`, `F188`, `F191`, `F194`, `F195`, `F1A0`) | Recordings, sweep files, backups and logs of the apps |
| The evidence, in words | Screenshots of the apps |

Keep every sweep file and every recording private, whatever you read. Pelican files hold the VIN. A sweep of `F180` to `F1A0` returns the serial number and the VIN, and the ranges of method M1 on `DB`, `DD` and `2D` return numbers of the battery or of other parts, and the usage history. Recordings may hold your position, your odometer and your last charges. We do not need these files, only what you concluded from them.

### Where

- **A question, an idea, a doubt:** the [Discussions](https://github.com/bchaintreuil/renault-5-e-tech-obd/discussions).
- **A result, even negative:** an [issue](https://github.com/bchaintreuil/renault-5-e-tech-obd/issues) with the text below.
- **You are comfortable with GitHub:** a pull request on the CSV, see [CONTRIBUTING.md](../../CONTRIBUTING.md).

### Text to copy

```
Car: range or model year ("26b" for example), trim, battery, country
ECU and DID: 2D 4B14, 1 byte
Software of the ECU, if known: F188, F195
Adapter, phone and app:
State of the car: ignition on, at standstill
Proposed meaning: hazard lights
Decoding: 0 off, 1 on
Test: what I did, how many times, how long
Evidence, in words, with no value read on the car: what it followed, in how many recordings, compared with what
What did not move it:
What I did not test:
```

French or English, as you prefer.

## Where to begin

From the easiest to the longest. No need to decode anything to be useful:

| | You need | What to do | What to report |
|---|---|---|---|
| A | Car Scanner, parked, 15 minutes once connected | The example of this guide: `DA` `02D2`, then `2D` `4B14`. For a first try, watching the values on the screen is enough | Whether each one follows the hazard lights, or stays empty |
| B | Car Scanner, parked | Import the essential file of [09-car-scanner.md](09-car-scanner.md). On Android, one contributor reports that the French file imports, and nothing yet about its readings | Which sensors stay empty or show an absurd value, by name, without the values |
| C | Car Scanner | In the full file, pick a sensor marked `(source)` or `?`, set its priority to `1/1`, filter the list on its DID, and test it. Otherwise it is read about once every ten minutes | Whether the name holds |
| D | Pelican, parked | Sweep one ECU over a range of the protocol, and compare with the CSV | The DIDs that are missing or new on your car, and the answers of another size. A long answer may seem missing because the adapter cut it |
| E | Time | One of the [open questions](08-open-questions.md) | The answer, or what you ruled out |

**If your car is not like ours,** it is the one we need most. Everything here comes from one car: a Renault 5 of the 2026 range before the update of the end of August 2026, with the 52 kWh battery. We have no reading of the model years before 2026, of the updated range, which Renault's French site calls "26b", of the 40 kWh and LFP batteries, of the Alpine A290 or of the Renault 4. Start with A, to check that the addresses and the numbers are the same, then B. "Everything answers as on yours" is already a new result.
