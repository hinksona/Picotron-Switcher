
---

# File: `config.py`

Create `config.py`:

```python
# config.py

# Relay modules are usually active-low:
# IN LOW = relay energized
RELAY_ACTIVE_LOW = True

# Pins
IR_PIN = 1
RELAY1_PIN = 22
RELAY2_PIN = 21

# Extron UART: UART1 uses TX=GP4, RX=GP5
EXTRON_UART_NUM = 1
EXTRON_TX_PIN = 4
EXTRON_RX_PIN = 5
EXTRON_BAUD = 9600

# Ignore repeated IR codes from held buttons
REPEAT_MS = 500

# Relay states for TV input
# (relay1, relay2)
# 1 = ON, 0 = OFF
INPUTS = {
    "RGB": (1, 0),
    "YPBPR": (0, 1),
    "COMPOSITE": (0, 0),
}

# Which relay input should be selected for each preset
PRESET_INPUT = {
    1: "RGB",
    2: "YPBPR",
    3: "COMPOSITE",
    4: "RGB",
    5: "YPBPR",
    6: "COMPOSITE",
    7: "RGB",
    8: "YPBPR",
    9: "COMPOSITE",
}

# Extron commands
# Most Extron Matrix/Preset commands are "P1", "P2", ...
# Change these to match your exact Extron serial command set.
PRESET_CMD = {
    1: b"P1\r",
    2: b"P2\r",
    3: b"P3\r",
    4: b"P4\r",
    5: b"P5\r",
    6: b"P6\r",
    7: b"P7\r",
    8: b"P8\r",
    9: b"P9\r",
}

# Fill this table after running capture.py.
# The key is the tuple printed by capture.py.
IR_COMMANDS = {
    # Example placeholders. Replace with captured tuples.
    #
    # key_from_key_1: ("preset", 1),
    # key_from_key_2: ("preset", 2),
    # key_from_key_3: ("preset", 3),
    # key_from_key_4: ("preset", 4),
    # key_from_key_5: ("preset", 5),
    # key_from_key_6: ("preset", 6),
    # key_from_key_7: ("input", "RGB"),
    # key_from_key_8: ("input", "YPBPR"),
    # key_from_key_9: ("input", "COMPOSITE"),
    # key_from_key_0: ("input", "COMPOSITE"),
}
