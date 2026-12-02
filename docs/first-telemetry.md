# Read the first temperature from a DeltaSol CS Plus

Use this check after the first-power measurements for your board. The examples decode the controller's sensor 1 temperature and print it over USB. They configure only the UART receive pin. The carrier pull-up holds the transmit input idle.

| Socketed module | ESPHome configuration | Bus RX |
|---|---|---|
| LOLIN D1 mini v4.0.0 | [rx-d1-mini.yaml](../examples/rx-d1-mini.yaml) | GPIO13 |
| LOLIN S3 Mini v1.0.0 | [rx-s3-mini.yaml](../examples/rx-s3-mini.yaml) | GPIO11 |

1. Disconnect J1 and J2. Connect the module's USB port. Use a spare module or save the existing firmware configuration before installing the example.
2. From the repository root, run the command below for your module. Select its USB serial port. ESPHome builds and installs the example, then opens the serial log. No Wi-Fi credentials are needed.
3. Disconnect USB before wiring J2 to the controller's VBus terminals. For the ECO board, first confirm that the controller circuit can share the PC's USB ground. Use the isolated board if grounding is unknown. Keep J1 unplugged and reconnect USB for power and logs.

For the D1 mini:

```sh
esphome run examples/rx-d1-mini.yaml
```

For the S3 Mini:

```sh
esphome run examples/rx-s3-mini.yaml
```

If the log closed when USB was disconnected, run `esphome logs` with the same YAML path. Look for **VBus temperature 1** followed by a reading such as `VBus temperature 1 = 42.5 °C` as packets arrive. Compare it with sensor 1 on the controller. A sensor name in the startup configuration dump alone does not demonstrate reception.

If the ESP boots but no temperature updates appear, check the selected module and RX pin, the controller model, and the two VBus wires at J2. Return to the receiver measurements in the [isolated](assembly.md) or [ECO](../hardware/eco-rev-a/README.md#assembly-and-first-power) guide before changing UART settings.

Both examples were compiled with ESPHome 2026.11.2. The reported field installation used separate firmware. These examples do not issue commands to the controller.
