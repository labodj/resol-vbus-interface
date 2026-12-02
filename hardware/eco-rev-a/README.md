# RESOL VBus ECO Rev A

Dedicated, non-isolated VBus RX/TX interface for systems with a shared ground. Open [the KiCad project](RESOL_VBus_ECO_RevA.kicad_pro) to work on this board. The isolated interface has its own [Rev E project](../rev-e/Resol_VBus_RevE.kicad_pro).

Only the isolated prototype has been tested in the field. ECO Rev A has passed electrical and layout checks in KiCad; operation with a physical controller still needs verification.

| Front | Back |
|---|---|
| ![Front of the ECO Rev A carrier](../../docs/images/eco-3d.png) | ![Back of the ECO Rev A carrier](../../docs/images/eco-3d-back.png) |

[Fabrication ZIP, stencil layer and SMT placement file](../../fabrication/eco-rev-a/README.md)

## Interfaces

| Interface | Pin or setting |
|---|---|
| J1 supply | Pin 1 GND, pin 2 +5 V |
| J2 VBus | Pin 1 VBUS_B, pin 2 VBUS_A |
| LOLIN D1 mini v4 | RX GPIO13, TX GPIO12 |
| LOLIN S3 Mini v1 | RX GPIO11, TX GPIO13 |
| UART | 9600 baud, 8N1, non-inverted, TX idle HIGH |

Power the board from either J1 or the module USB connector, one at a time. The module's 3.3 V output supplies the receiver and transmit logic. The MAX809 supervisor and the logic gate inhibit the bus sink during startup and undervoltage. Firmware must still wait for a bus grant before driving TX.

The bridge negative, module ground, J1 ground and USB ground are common. Check the controller and USB grounding before combining them. Use a floating supply for initial VBus testing. The isolated Rev E is the appropriate choice when the installation's grounding is unknown.

## Assembly and first power

1. Fit the front SMD components first. Check pin 1 on U3 (TS391RIYLT) and the orientation of the BAT54S pairs at D2 and D3.
2. Fit C13 before the two 1×8 sockets. Solder J1/J2 and the sockets, then check polarity and check for a supply short with power removed.
3. Fit one module in the marked orientation. Leave USB and J2 disconnected. Apply current-limited 5 V at J1. Stop if the supply limits unexpectedly or a rail is wrong.

Use **TP9 (GND)** for the meter’s black lead throughout. These are nominal readings with J2 disconnected.

| Red lead | Expected | What it checks |
|---|---|---|
| TP7 | About 5 V | External power reaches the carrier |
| TP8 | About 3.3 V | Module regulator powers the receiver and logic |
| U5 pin 2 (also R9 pad 2) | Near 3.3 V after the startup delay | Supervisor has released the transmit inhibit |
| TP4 | LOW | Receiver is idle with no bus |
| TP5 | Near 0 V with TX idle HIGH | Sink MOSFET is off |

TP6 exposes the rectified bus voltage once J2 is connected. With grounding checked and idle readings correct, follow the [receive-only telemetry procedure](../../docs/first-telemetry.md).

## CAD verification

The [schematic PDF](RESOL_VBus_ECO_RevA.pdf) and [assembly BOM](BOM.csv) correspond to the dedicated design. The BOM has 29 fitted references, including the selectable module U7. Its two physical socket strips are part of the module mounting arrangement. Six copper test pads and four mechanical holes are omitted from the parts order.

The prototype layout uses the original 64 × 50 mm outline, mounting holes and connectors. Both 35 µm copper layers have common ground, with the module antenna and mounting exclusions retained. The RX series resistor R7 is 1.10 kΩ (0805), equal to the original 1 kΩ and 100 Ω in series. The TX series resistor R14 remains 1 kΩ. The saved schematic was checked against the simplified ECO circuit across all 26 nets and 89 pin endpoints. ERC and board DRC including zone refill and schematic parity passed in KiCad 10.0.8. Repeat both checks after manual edits.
