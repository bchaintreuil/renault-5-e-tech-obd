# Architecture in diagrams

French version: [../fr/10-architecture.md](../fr/10-architecture.md)

These diagrams show the diagnostic addresses that answer and the values we compared. This is not a wiring diagram: neither the internal data networks nor the place of the ECUs in the car was surveyed. A single car was studied (model year 2026, 52 kWh), at a single software level, and an ECU that stayed silent during our probes does not appear here.

Useful words: an ECU is reached through an address, in 29-bit or 11-bit format. Mode 01 asks standard questions, service 22 asks questions specific to the manufacturer. A PID or a DID is the number of a reading.

## On the car

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/car-dark.svg">
  <img alt="Side view of a small car: ten numbered parts and the addresses of the related ECUs, listed in the ECU inventory." src="figures/car-light.svg" width="400">
</picture>

The drawing is schematic. The batteries, the motor, the charging socket, the radar and the camera are placed as in the pictures of the owner's manual, the rest according to common practice. The full inventory is in [02-ecus.md](02-ecus.md).

## The ECUs by function

```mermaid
block
  columns 3
  h1["<b>Drive and charging</b>"]:3
  DA["<b>DA</b><br/>supervisor"] DB["<b>DB</b><br/>battery"] DC["<b>DC</b><br/>insulation"]
  DF["<b>DF</b><br/>inverter"] DD["<b>DD</b><br/>charging, 12 V"] E7D8["<b>7D8</b><br/>charging modem"]
  h2["<b>Braking and steering</b>"]:3
  E2D["<b>2D</b><br/>brakes"] E742["<b>742</b><br/>steering"] E70C["<b>70C</b><br/>chassis"]
  h3["<b>Equipment</b>"]:3
  E743["<b>743</b><br/>cluster"] E714["<b>714</b><br/>multimedia"] E7AA["<b>7AA</b><br/>phone charger"]
  E745["<b>745</b><br/>body"] E799["<b>799</b><br/>hands-free entry"] E74D["<b>74D</b><br/>12 V network"]
  h4["<b>Thermal</b>"]:3
  E744["<b>744</b><br/>climate"] E98["<b>98</b><br/>second unit, role open"]:2
  h5["<b>Communication</b>"]:2 h6["<b>Unidentified</b>"]
  D4["<b>D4</b><br/>gateway"] E7CA["<b>7CA</b><br/>telematics"] E7F1["<b>7F1</b>"]
  h7["<b>Driver assistance and safety</b>"]:3
  E723["<b>723</b><br/>front radar"] E7DC["<b>7DC</b><br/>front camera"] E74E["<b>74E</b><br/>parking aid"]
  E752["<b>752</b><br/>airbags"] E73F["<b>73F</b><br/>pedestrian sound"] space
  v1["&nbsp;"]:3
  v2["&nbsp;"]:3
  classDef titre fill:none,stroke:none
  classDef b29 fill:#1f6feb,stroke:#1f6feb,color:#ffffff
  classDef b11 fill:#007d5f,stroke:#007d5f,color:#ffffff
  classDef d29 fill:#1f6feb,stroke:#f0b429,stroke-width:3px,stroke-dasharray:6 4,color:#ffffff
  classDef d11 fill:#007d5f,stroke:#f0b429,stroke-width:3px,stroke-dasharray:6 4,color:#ffffff
  classDef gris fill:#57606a,stroke:#57606a,color:#ffffff
  class h1,h2,h3,h4,h5,h6,h7,v1,v2 titre
  class DA,DB,DD,DF,E2D,D4 b29
  class DC,E98 d29
  class E7D8,E742,E7DC,E74E,E752,E73F,E743,E714,E7AA,E745,E799,E74D,E744,E7CA b11
  class E723,E70C d11
  class E7F1 gris
```

Blue: 29-bit address. Green: 11-bit address. Grey: 11-bit address that answers without naming itself. Dashed yellow border: deduced function (index 3 or 4); the others name themselves (index 5). `DB` and `DC` are two addresses of the same unit; `DC` has nothing to do with direct current. The sorting by function is ours.

## What answers, depending on the question

```mermaid
block
  columns 3
  P["<b>OBD socket</b><br/>phone and adapter"]:3
  a1["▼"] a2["▼"] a3["▼"]
  M["<b>Mode 01</b><br/>query to all"] A["<b>Service 22</b><br/>29-bit address"] B["<b>Service 22</b><br/>11-bit address"]
  b1["▼"] b2["▼"] b3["▼"]
  M1["<b>3 answer</b><br/>DA, DB, DD"] A1["<b>8 addresses</b><br/>2 761 DIDs"] B1["<b>17 addresses</b><br/>list unpublished"]
  v1["&nbsp;"]:3
  N["<b>No ECU found for</b><br/>gear selector, stalks, reversing camera"]:2 space
  v2["&nbsp;"]:3
  classDef vide fill:none,stroke:none
  classDef fleche fill:none,stroke:none,color:#8b949e,font-size:22px
  classDef gris fill:#57606a,stroke:#57606a,color:#ffffff
  classDef b29 fill:#1f6feb,stroke:#1f6feb,color:#ffffff
  classDef b11 fill:#007d5f,stroke:#007d5f,color:#ffffff
  classDef manque fill:none,stroke:#8b949e,stroke-width:2px,stroke-dasharray:3 4
  class P gris
  class a1,a2,a3,b1,b2,b3 fleche
  class M,A,M1,A1 b29
  class B,B1 b11
  class N manque
  class v1,v2 vide
```

Blue: 29 bits. Green: 11 bits. The 2 761 DIDs are those of the eight 29-bit addresses, not of the whole car; on 11 bits, one ECU was swept in full and another in part. Asked on 11 bits, the Mode 01 question gets no answer. The list at the bottom is partial: these functions may be in another ECU, at a silent address, out of reach or absent from this car. The gateway `D4` is probably between the socket and the internal networks; its place was not checked.

## What the supervisor copies

```mermaid
block
  columns 3
  v0["&nbsp;"]:3
  DB["<b>DB</b><br/>battery"] DD["<b>DD</b><br/>charging, 12 V"] E2D["<b>2D</b><br/>brakes"]
  q1["charge level,<br/>voltage, current,<br/>temperatures"] q2["mains,<br/>current of the<br/>12 V network"] q3["speed"]
  a1["▼"] a2["▼"] a3["▼"]
  DA["<b>DA supervisor</b><br/>copies, often with fewer decimals"]:3
  q4["also gives states: ready to drive, gear selector,<br/>plug inserted, charge in progress"]:3
  v1["&nbsp;"]:3
  N["<b>Followed too little to compare</b><br/>DF, DC, 98, D4 and the 11-bit bus"]:2 space
  classDef vide fill:none,stroke:none
  classDef fleche fill:none,stroke:none,color:#8b949e,font-size:22px
  classDef b29 fill:#1f6feb,stroke:#1f6feb,color:#ffffff
  classDef val fill:none,stroke:#1f6feb
  classDef manque fill:none,stroke:#8b949e,stroke-width:2px,stroke-dasharray:3 4
  class DA,DB,DD,E2D b29
  class q1,q2,q3,q4 val
  class a1,a2,a3 fleche
  class N manque
  class v0,v1 vide
```

An arrow means that the same value was read on both sides. The direction is deduced from the role of each ECU and, for the battery, from lost decimals or from a delay: no internal message was observed. Other exchanges exist, for example the odometer that the battery copies.

## The path of the energy

```mermaid
block
  columns 3
  v0["&nbsp;"]:3
  CH["<b>DD charger</b><br/>mains socket"] BOR["<b>fast charger</b>"] BAT["<b>DB battery</b>"]
  a1["▼"] a2["▼"] a3["▲▼"]
  HT["<b>high-voltage network</b>"]:3
  b1["▲▼"] b2["▼"] b3["▼"]
  OND["<b>DF inverter</b>"] CONV["<b>DD</b><br/>converter"] CLIM["<b>compressor</b>,<br/>battery heating"]
  c1["▲▼"] c2["▼"] space
  MOT["<b>motor</b>"] BT["<b>12 V network</b>"] space
  v1["&nbsp;"]:3
  classDef vide fill:none,stroke:none
  classDef gris fill:#57606a,stroke:#57606a,color:#ffffff
  classDef fleche fill:none,stroke:none,color:#8b949e,font-size:22px
  classDef b29 fill:#1f6feb,stroke:#1f6feb,color:#ffffff
  classDef ht fill:#b45309,stroke:#b45309,color:#ffffff
  class CH,BAT,OND,CONV b29
  class BOR,CLIM,MOT,BT gris
  class a1,a2,a3,b1,b2,b3,c1,c2 fleche
  class HT ht
  class v0,v1 vide
```

Blue: element whose ECU we read. Grey: other element of the circuit. `DD` appears twice: the same unit charges the battery from the mains and feeds the 12 V network. A double arrow marks energy that goes both ways.

This is a schematic, not an electrical diagram. Our power balances confirm the main exchanges, not the connection points: the place of the battery contactors and the exact point where the fast charger connects are not established. The two-way path to the motor is deduced from the torque, the motor speed and the recovered energy. The cabin heating and the supply of a device by the car (V2L) were not measured.

## One value, three readings

```mermaid
block
  columns 3
  v0["&nbsp;"]:3
  DB["<b>DB battery</b><br/>produces the user state of charge"]:2 DA["<b>DA supervisor</b><br/>copies it"]
  a1["▼"] a2["▼"] a3["▼"]
  S["<b>Service 22</b><br/>DB 9002"] M["<b>Mode 01</b><br/>PID 5B"] C["<b>Service 22</b><br/>DA 026F"]
  s1["to 0.01<br/>point"] m1["up to 1.3 points<br/>too low"] c1["within<br/>0.05 point"]
  s2["<b>recommended<br/>reading</b>"] m2["up to 1.25 s<br/>late"] c2["up to 0.5 s<br/>late"]
  v1["&nbsp;"]:3
  v2["&nbsp;"]:3
  v3["&nbsp;"]:3
  classDef vide fill:none,stroke:none
  classDef fleche fill:none,stroke:none,color:#8b949e,font-size:22px
  classDef b29 fill:#1f6feb,stroke:#1f6feb,color:#ffffff
  classDef gris fill:#57606a,stroke:#57606a,color:#ffffff
  classDef mieux fill:none,stroke:#1f6feb,stroke-width:2px
  classDef val fill:none,stroke:#57606a
  class DB,DA gris
  class S b29
  class M,C gris
  class s1,s2 mieux
  class m1,c1,m2,c2 val
  class a1,a2,a3 fleche
  class v0,v1,v2,v3 vide
```

The recommended reading is the left column. Mode 01 comes from the same ECU, but it truncates the value and arrives later. The gaps were recorded on one car, while the value was steady. The user state of charge is not the percentage of the dashboard.
