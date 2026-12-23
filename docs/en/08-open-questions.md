# Open questions and next steps

French version: [../fr/08-open-questions.md](../fr/08-open-questions.md)

Contributions are welcome on any of these. Please follow the [rules](01-method.md): read only, and no data that identifies a car.

## ECUs

1. Which ECUs answer in other vehicle states (ignition off, ready to drive, AC charging, DC charging)? Discovery was done plugged in with the charge finished (29-bit and Car Scanner) and with ignition on (11-bit probe).
2. Why does the airbag ECU `752` ignore `3E 00`? A probe with `22 F1A0` should catch it and any other ECU with the same behaviour.
3. `F194` and `F195` of the two ECUs found last (`714`, `7D8`) have not been read.
4. What exactly is `98`? Heat pump, battery thermal circuit, or both. A log with heating, then with battery preconditioning, should tell.
5. What does `70C` drive, and what is its supplier (`A701`, network name `N1PANA0540`)?
6. Who are the suppliers behind `e2cad` (BMS), `A427`, `D807`, `U2F`, `255414`, `B408`?
7. Where are the reversing camera, the driver monitoring camera, the rear radars, the gear selector and stalks, tyre pressure monitoring?
8. Do other trims and the 40 kWh battery expose the same ECUs, DIDs and software references?

## Reading

9. Read again the 90 long responses truncated in the sweep (`D4` 66, `DA` 20, `DF` 2, `98` 2), with flow control.
10. Exploit a full `22` sweep of the 11-bit ECUs. Nothing is published for them beyond identification.
11. Does any ECU accept several DIDs in one `22` request? It would multiply the logging throughput.
12. Why does Pelican not load a forked signalset (see [06-tools.md](06-tools.md))?

## Decoding

13. **Regeneration level, auto hold, One Pedal, drive mode:** not found on the supervisor, at standstill with one action at a time or on the road. Look on the brake ECU `2D` (204 DIDs) and on the 11-bit side.
14. **Inverter `DF`** (663 DIDs, never live-logged): motor speed, torque, phase currents, temperatures. Check the float hypothesis on the `E1xx` range.
15. **Brake ECU `2D`:** wheel speeds, regenerative versus friction braking, parking brake states, yaw-rate scale.
16. **Charger `DD` in DC fast charge**, and on a three-phase station.
17. **Supervisor with ignition off and no charge:** done at standstill for the DIDs that are constant on a trip, without reaching the supervisor sleep state. Nine states follow that sleep state during a charge; a log of the car asleep and not charging is missing. Still to do for the DIDs that vary on a trip.
18. Supervisor charge history `3063` to `3070`: several fields are not decoded.
19. The supposed temperatures of `DA` and `DD` (raw - 40, or raw / 10 - 40): five on `DA` equal the BMS battery temperatures; confirm the others against a known temperature change.
20. Heating: five supervisor DIDs change with the air conditioning system without telling cooling from heating. Cabin preconditioning, V2L: nothing observed yet. Battery preconditioning before a fast charge: no supervisor state changes when navigation to a charging station starts, although the battery coolant then warms up faster than on an ordinary drive.

## Battery

21. Pack voltage at 100 %, to settle the maximum cell voltage. Which DID carries the displayed state of charge? Over eight readings the dashboard is up to a point below the BMS user state of charge at low charge and up to a point above it at high charge, and it matches neither the user nor the real state of charge rounded.
22. What do `9243` (energy charged), `9210` and `9215` (charge counters) really count? Over one DC fast charge `9243` rises by about 98 % of the energy metered by the station and the partial-charge counter `9215` by one. Same question for `9245` and `9247`, which count more over a trip than voltage times current.
23. Origin of the constant offset between the pack mileage `91CF` and the odometer.
24. Current `9284` at high power and in DC fast charge, against a reference.
25. `9013`, `9014`: are they really the minimum and maximum of the 12 probes?
26. Sort the `DC` DIDs that merely duplicate `DB`.

## Publication

27. Propose the confirmed signals to the OBDb repository for this model (model-year filters for commands that do not answer in 2026, corrected formulas for `9005` and `9006`, missing cell number in `9256`).
28. Propose the ABRP list ([07-abrp.md](07-abrp.md)) to ABRP's PID repository.
