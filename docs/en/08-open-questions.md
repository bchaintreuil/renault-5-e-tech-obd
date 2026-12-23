# Open questions and next steps

French version: [../fr/08-open-questions.md](../fr/08-open-questions.md)

Contributions are welcome on any of these. Please follow the [rules](01-method.md): read only, and no data that identifies a car.

## ECUs

1. Which ECUs answer in other vehicle states (ignition off, ready to drive, AC charging, DC charging)? Discovery was done plugged in with the charge finished (29-bit and Car Scanner) and with ignition on (11-bit probe).
2. Why did the airbag ECU `752` and the wireless charger `7AA` stay silent during one probe and answer during the next? An ECU that wakes up only in some states would have escaped both.
3. What is `7F1`, which serves nothing but the VIN read and is in no known table?
4. What exactly is `98`? Heat pump, battery thermal circuit, or both. A log with heating, then with battery preconditioning, should tell.
5. What does `70C` drive, and what is its supplier (`A701`, network name `N1PANA0540`)? The names published for the Zoe do not carry over.
6. Who are the suppliers behind `A427` (`98`), `D807` (`74D`) and `U2F` (`73F`)? The network names suggest Denso, Lear and Aptiv.
7. Where are the reversing camera, the driver monitoring camera, the rear radars, the gear selector and stalks?
8. Do other trims, the 40 kWh battery and the cars that share the same address plan (Alpine A290, Renault 4) expose the same ECUs, DIDs and software references?

## Reading

9. Does any ECU accept several DIDs in one `22` request? It would multiply the logging throughput.
10. The instrument cluster `743` was asked for fifteen DIDs only. A sweep could look for the displayed percentage or the announced range. Do not sweep `745`, `799` and `7CA` (see [03-11-bit-bus.md](03-11-bit-bus.md)).
11. Why does Pelican not load a forked signalset (see [06-tools.md](06-tools.md))?

## Driving

12. **Regeneration level, auto hold, One Pedal:** not found on the supervisor, at standstill with one action at a time or on the road. The other ECUs were hardly read during these tests: look on the brake ECU `2D` and on the 11-bit side.
13. **Inverter `DF`** (663 DIDs, only the speed followed live): phase currents, temperatures, torque, motor speed. The best candidates for a first log are in [04-findings.md](04-findings.md). Check the float hypothesis on the `E1xx` range.
14. **Brake ECU `2D`:** split between regenerative and friction braking, yaw-rate scale, zero of the longitudinal acceleration `4B07`, scale of the brake pressure `4B0E`.
15. **Pack current on the supervisor:** `DA` `03DB` was checked at standstill and while charging. Its lag and its scale in a strong discharge are not known. If both are good, a list for one ECU could give the power while driving.
16. **Values that change level with speed** (`DA` `10D4`, `E111`, `E14D`, `E150`): what are they for? Compare them with the fans, the compressor and the pedestrian sound during a slow acceleration from 0 to 40 km/h.
17. Eight supervisor DIDs change without a reason found: `015E`, `0174`, `01C8`, `0293`, `03DD`, `1243`, `30B0`, `E107`. Five do on the charger: `0147`, `3031`, `5007`, `5026`, `5037`.

## Charging

18. **Role of `DA` `3048`:** planned power, permitted power, or something else? Read it with `F4B3`, `DB` `9018` and the pack current at the start and at the end of an AC charge.
19. **AC charging at 7 or 11 kW, and at another wallbox rating:** the logs cover single-phase low-power charging only. Do the pilot signal (`DA` `E187`, `3055`, `DD` `5032`) and the charger measurements keep the same decoding, and where are the three phases?
20. **Discharge limit of V2L:** `DA` `3186` and `314A` both equal the setting of the studied car. Change the setting and see which one follows.
21. **Battery preconditioning:** seen once, on the way to a DC station set in the navigation of the car. `DA` `3073` may be the heating of the coolant. What starts it, and at which distance and temperature?
22. **End of a charge:** the codes of `DA` `308D` rest on a few known cases.
23. **Temperatures of the power electronics** (`DD` `3022`, `3036`, copied to `DA` `0259`): the scale is established, not the place of the probe.
24. Heating: the scale of the compressor power `DA` `31B3` was checked at moderate power only, and the energy of the cabin heating `31D5` is a guess.

## Battery

25. The law of the displayed percentage below about 10 % (see [04-findings.md](04-findings.md)).
26. The end of a full charge: pack voltage, and what the battery does after the dashboard shows 100 % (filling, balancing of the cells, or both).
27. What does `DB` `9215` count? The source calls it a counter of partial charges, but it moves more often than the charge counter of the supervisor. Read it before and after each plug-in.
28. What makes the battery rewrite the mileage kept in `DB` `91CF`?
29. The 12 V voltage of the BMS, `DB` `9011`: the divisor 1 024 comes from the source. A multimeter would settle it.
30. The state of health `DB` `9003` never moved. Its scale needs a car whose battery has aged.
31. `DC` was never followed live: insulation impedance, and DIDs that merely duplicate `DB`.

## Publication

32. Propose the confirmed signals to the OBDb repository for this model (model-year filters for commands that do not answer in 2026, corrected formulas for `9005` and `9006`, missing cell number in `9256`).
33. The list of [07-abrp.md](07-abrp.md) has been proposed to ABRP's PID repository. Try the finer speed line and the displayed percentage in the app, then add them to that proposal.
