# Open questions and next steps

French version: [../fr/08-open-questions.md](../fr/08-open-questions.md)

Contributions are welcome on any of these. Please follow the [rules](01-method.md): read only, and no data that identifies a car.

## ECUs

1. Which ECUs answer in other vehicle states (ignition off, ready to drive, AC charging, DC charging)? Discovery was done plugged in with the charge finished (29-bit and Car Scanner) and with ignition on (11-bit probe).
2. Why did the airbag ECU `752` and the wireless charger `7AA` stay silent during one probe and answer during the next? An ECU that wakes up only in some states would have escaped both.
3. What is `7F1`, which serves nothing but the VIN read and is in no known table?
4. What exactly is `98`? Heat pump, battery thermal circuit, or both. One of its temperatures, `301B`, is probably that of the battery coolant. A log with heating, then with battery preconditioning, should tell.
5. What does `70C` drive, and what is its supplier (`A701`, network name `N1PANA0540`)? The names published for the Zoe do not carry over.
6. Who are the suppliers behind `A427` (`98`), `D807` (`74D`) and `U2F` (`73F`)? The network names suggest Denso, Lear and Aptiv.
7. Where are the reversing camera, the driver monitoring camera, the rear radars, the gear selector and stalks?
8. Do other trims, the 40 kWh battery, the 36.5 kWh one with LFP cells and the cars that share the same address plan (Alpine A290, Renault 4) expose the same ECUs, DIDs and software references?

## Reading

9. Does any ECU accept several DIDs in one `22` request? It would multiply the logging throughput.
10. The instrument cluster `743` was asked for fifteen DIDs only. A sweep could look for the displayed percentage or the announced range. Do not sweep `745`, `799` and `7CA` (see [03-11-bit-bus.md](03-11-bit-bus.md)).
11. Why did Pelican load our second fork of the signalset and not the first one (see [06-tools.md](06-tools.md))? The name of the fork is one candidate among others.
12. **Answers longer than four bytes:** the Car Scanner lists used for most of our logs keep only the first bytes, four in nearly every case. They left out the following bytes of 193 supervisor DIDs and 48 charger DIDs. The full sensor file read them on 25 December for nine supervisor DIDs (eight tables of the charge history and the speed bands `30BD`), and they had moved since the static scan. For the others, these bytes are known from the static scan alone, and nobody has seen whether they move. Formulas that name the last bytes, or a probe that keeps whole answers, would tell.

## Driving

13. **Regeneration level, auto hold, One Pedal:** not found on the supervisor, at standstill with one action at a time or on the road. The other ECUs were hardly read during these tests: look on the brake ECU `2D` and on the 11-bit side.
14. **Inverter `DF`** (663 DIDs, only the speed followed without interruption): phase currents, temperatures, torque, motor speed. The best candidates for a first log are in [04-findings.md](04-findings.md). Check the float hypothesis on the `E1xx` range.
15. **Brake ECU `2D`:** split between regenerative and friction braking, yaw-rate scale, zero of the longitudinal acceleration `4B07`, scale of the brake pressure `4B0E`.
16. **Pack current on the supervisor:** `DA` `03DB` was checked at standstill and while charging. Its lag and its scale in a strong discharge are not known. If both are good, a list for one ECU could give the power while driving.
17. **Values that change level with speed** (`DA` `10D4`, `E111`, `E14D`, `E150`): what are they for? Compare them with the fans, the compressor and the pedestrian sound during a slow acceleration from 0 to 40 km/h.
18. Eight supervisor DIDs change without a reason found: `015E`, `0174`, `01C8`, `0293`, `03DD`, `1243`, `30B0`, `E107`. Five do on the charger: `0147`, `3031`, `5007`, `5026`, `5037`.

## Charging

19. **Role of `DA` `3048`:** planned power, permitted power, or something else? Read it with `F4B3`, `DB` `9018` and the pack current at the start and at the end of an AC charge.
20. **AC charging at 7 or 11 kW, and at another wallbox rating:** the logs cover single-phase low-power charging only. Do the pilot signal (`DA` `E187`, `3055`, `DD` `5032`) and the charger measurements keep the same decoding, and where are the three phases?
21. **V2L:** `DA` `3186` is the discharge limit set by the driver. Does the V2L stop when the displayed percentage reaches it? And what is `314A`, which held the same value but did not follow the setting?
22. **Battery preconditioning:** seen once, on the way to a DC station set in the navigation of the car. `DA` `3073` may be the heating of the coolant. What starts it, and at which distance and temperature?
23. **Charge states seldom or never logged:** the end of a DC fast charge with the plug still in (`DA` `305B` = 1, `501A` = 9, `E187` and `3055` at 100 %) was logged on two charges. With the flap open and no plug seen yet, `30A2` read 6 once in each of two logs (one DC plug, one AC plug), and `501A` briefly read 2 around the moment of plugging in (one DC plug): the state of the open flap, or a detection phase? The state after the end of an AC charge, plug still in, was logged once, at the limit of the driver and then with a full battery (`30A2` = 2, `3050` = 0): the static scan read `3050` = 1 with the battery at its limit, but with the ignition on and the mains still feeding the car. When does that state come? A scheduled charge that starts by itself was never logged. The codes of `308D`, the cause of the end, rest on a few known cases.
24. **`DA` `5003`, last ten events of the AC inlet:** plug-ins and scheduled starts are among them. What else adds an entry: opening the flap, the end of a charge, unplugging, preconditioning from the app? Read it before and after each action.
25. **Temperatures of the power electronics** (`DD` `3022`, `3036`, followed by `DA` `0259`): the scale is established, not the place of the probe.
26. Heating: the scale of the compressor power `DA` `31B3` was checked at moderate power only, and the energy of the cabin heating `31D5` is a guess. Log both with the heating at maximum, at standstill, next to the voltage and current of the battery.

## Battery

27. The law of the displayed percentage below 4 %, and on another car: does it depend on the health of the battery, its temperature or the software (see [04-findings.md](04-findings.md))?
28. Balancing of the cells: in the full charge logged, the battery went on filling after the dashboard showed 100 %, and neither the balancing switches (`DB` `912B`) nor the balancing counters moved. These counters do advance on this car: they were higher on 24 December than in the static scan, the part counted with the car awake as well as the part counted asleep. When does balancing happen, and at which state of charge?
29. What does `DB` `9215` count? The source calls it a counter of partial charges, and it did not move at the end of a full charge, but it moves more often than the charge counter of the supervisor. Read it before and after each plug-in.
30. What makes the battery rewrite the mileage kept in `DB` `91CF`?
31. The 12 V voltage of the BMS, `DB` `9011`: the divisor 1 024 comes from the source. A multimeter would settle it.
32. The state of health `DB` `9003` never moved. Its scale needs a car whose battery has aged.
33. `DC` was never followed live: insulation impedance, and DIDs that merely duplicate `DB`.

## Publication

34. Many of these signals were merged into the OBDb repository for this model on 27 December 2026, with the corrected formulas for `9005` and `9006`. Still to do there: the sign and scale of the lateral acceleration (`2D` `4B0B`), to be read in a known turn; the reads left out until their meaning is known (`DA` `0196`, `10D4`, `5024`, `502A`, `E176`, `DB` `92A2`, `92CB`, `DD` `3006`, `3012`, `501F`); the missing cell number in `9256`. On a 2026 car, Pelican hides these reads until it has recorded such a car answering them.
35. The list of [07-abrp.md](07-abrp.md), without `soc_bms`, whose role is unknown, has been proposed to ABRP's PID repository. Complete that proposal as the points listed under "Still to check" on that page are settled.
36. Try the sensor files of [09-car-scanner.md](09-car-scanner.md) while driving, on Android and on another car, and see what Car Scanner sends to ABRP for each role. Both files work at standstill on an iPhone; on Android, only the import of the essential one is known to work.
