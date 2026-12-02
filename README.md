# RESOL VBus interface

I designed this board to connect my **RESOL DeltaSol CS Plus** solar controller to
ESPHome and Home Assistant, with hardware for both receiving and transmitting
VBus messages.

## Choose your board

**Choose isolated Rev E** if the grounding of the controller or USB-connected PC is unknown. Its isolated converter and digital isolator keep the ESP and VBus grounds separate. Both the LOLIN D1 mini and S3 Mini worked on the hand-corrected Rev D. The S3 Mini operated for weeks with a DeltaSol CS Plus.

**Choose ECO Rev A** when the installation allows the USB ground, external supply ground and rectifier negative to be joined. It uses 26 surface-mount parts instead of 35. Its schematic and PCB passed KiCad checks. Field testing is pending.

**Power and wiring for both boards:** use **USB or external 5 V**, one source at a time. Label the identical JST XH plugs before connecting them. **J1 = power** (pin 1 GND, pin 2 +5 V). **J2 = the controller’s low-voltage VBus**.

| Build step | Isolated Rev E | ECO Rev A |
|---|---|---|
| 1. Order the current board | [PCB, parts and placement](docs/fabrication.md) | [PCB, stencil, parts and placement](fabrication/eco-rev-a/README.md) |
| 2. Assemble and measure | [Assembly and first power](docs/assembly.md) | [Assembly and first power](hardware/eco-rev-a/README.md#assembly-and-first-power) |
| 3. Read the controller | [First telemetry with ESPHome](docs/first-telemetry.md) | [First telemetry with ESPHome](docs/first-telemetry.md) |
| Inspect the design | [Schematic PDF](docs/schematic.pdf) · [KiCad and rear view](hardware/rev-e/README.md) | [Schematic PDF](hardware/eco-rev-a/RESOL_VBus_ECO_RevA.pdf) · [KiCad and rear view](hardware/eco-rev-a/README.md) |

| Isolated Rev E | ECO Rev A |
|---|---|
| ![Isolated interface with separate ESP and bus grounds](docs/images/iso-3d.png) | ![ECO interface with common ground](docs/images/eco-3d.png) |

## Controller and firmware

The field installation used a DeltaSol CS Plus running firmware 1.11 and approximately 20 cm of VBus cable. The photograph shows the reworked Rev D. The [validation record](docs/validation.md) distinguishes those field results from checks on the published artwork.

<img src="docs/images/assembled-prototype.jpg" alt="Hand-reworked isolated Rev D connected to the solar controller" width="600">

Both boards use a 9600 baud, 8N1, non-inverted UART.

| Module | RX GPIO | TX GPIO for transmit-capable firmware |
|---|---:|---:|
| LOLIN D1 mini v4.0.0 (ESP8266) | 13 | 12 |
| LOLIN S3 Mini v1.0.0 | 11 | 13 |

The [ESPHome examples](docs/first-telemetry.md) receive telemetry. Transmission requires firmware that holds TX HIGH at idle and waits for a VBus grant. The [circuit guide](docs/circuit.md#transmit-path) explains the hardware inhibit and bus sink.

## Editing the design

Install KiCad 10 or newer with its standard libraries and open the `.kicad_pro`
file. Project libraries use relative paths. The optional RECOM 3D model is not
included; a missing model affects the 3D view only. See [third-party notices](THIRD_PARTY.md).

The [maintenance notes](docs/manual-review.md) explain test-point exclusions
and the checks to run after changes.

## Historical files

The [October isolated prototype release](https://github.com/labodj/resol-vbus-interface/releases/tag/rev-e-prototype-1) preserves the earlier Rev E artwork. Use the order links above for the current layouts.

## Citation

If you use this design in a publication, cite it using the [project citation metadata](CITATION.cff). Include the board revision so readers can identify the circuit you used.

## Background and license

My original design drew on the [ESPHome VBus documentation](https://esphome.io/components/vbus/)
and [FatBeard's VBus PCB project](https://github.com/FatBeard/vbus-arduino-library/tree/master/pcb).
This is an independent project, without endorsement by RESOL, ESPHome or LOLIN.
Their names and trademarks remain theirs.

Original hardware: **CERN-OHL-P-2.0**; documentation: **CC-BY-4.0**; scripts:
**MIT**. KiCad library data retains **CC-BY-SA-4.0 with the KiCad library exception**.
See [LICENSE.md](LICENSE.md) and [third-party notices](THIRD_PARTY.md).
