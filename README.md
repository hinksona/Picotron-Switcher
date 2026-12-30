# Picotron-Switcher

A Raspberry Pi Pico firmware project that uses an IR receiver, 2 relay outputs,
and an Extron crosspoint matrix switcher.

The goal is:

- The Harmony 665 remote sends IR commands.
- The Harman Kardon AVR357 receives the commands and relays them over `IR Out`.
- The Raspberry Pi Pico receives the relayed IR commands.
- Numeric keys map to Extron presets.
- Separate keys map directly to relay/TV-input states.

Relay states:

| Input     | Relay 1 | Relay 2 |
|----------|---------|---------|
| RGB      | ON      | OFF     |
| YPbPr    | OFF     | ON      |
| Composite| OFF     | OFF     |

---

## Hardware

### Raspberry Pi Pico pin map

| Function               | Pico pin |
|------------------------|----------|
| IR receiver data       | GP1      |
| Relay 1 IN             | GP22     |
| Relay 2 IN             | GP21     |
| Extron RS-232 TX       | GP4      |
| Extron RS-232 RX       | GP5      |

### External IR receiver

Use a 38 kHz IR receiver, for example:

- TSOP38238
- TSOP34838
- TSOP1738

Connect:

```text
IR receiver VCC -> 3.3V/5V
IR receiver GND -> Pico GND
IR receiver OUT -> Pico GP1
