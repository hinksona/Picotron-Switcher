# main.py
import time
import machine
import irx5
import config


def make_key(code):
    """
    Convert irx5.decode() output into a usable dictionary key.
    """
    if code is None:
        return None

    if isinstance(code, tuple):
        return tuple(code)

    if isinstance(code, int):
        return code

    return None


def relay_value(on):
    """
    Convert logical relay state to GPIO value.
    """
    if config.RELAY_ACTIVE_LOW:
        return 0 if on else 1

    return 1 if on else 0


# Relay pins
relay1 = machine.Pin(config.RELAY1_PIN, machine.Pin.OUT, value=relay_value(False))
relay2 = machine.Pin(config.RELAY2_PIN, machine.Pin.OUT, value=relay_value(False))

# Extron UART
extron_uart = machine.UART(
    config.EXTRON_UART_NUM,
    baudrate=config.EXTRON_BAUD,
    tx=config.EXTRON_TX_PIN,
    rx=config.EXTRON_RX_PIN,
    bits=8,
    parity=None,
    stop=1,
)

# IR receiver
receiver = irx5.IRX5(pins=[config.IR_PIN])


def log(text):
    print(text)


def set_input(input_name):
    try:
        r1, r2 = config.INPUTS[input_name]
    except KeyError:
        log("Unknown input: %s" % input_name)
        return

    relay1.value(relay_value(r1))
    relay2.value(relay_value(r2))

    log("Relay state for %s: R1=%d, R2=%d" % (input_name, r1, r2))


def send_extron(command_bytes):
    extron_uart.write(command_bytes)
    extron_uart.flush()

    log("Extron TX: %s" % repr(command_bytes.decode()))

    data = extron_uart.read()
    if data:
        log("Extron RX: %s" % repr(data.decode()))


def apply_preset(preset):
    input_name = config.PRESET_INPUT.get(preset, None)

    if input_name:
        set_input(input_name)

    command = config.PRESET_CMD.get(preset, None)

    if command:
        send_extron(command)


def process_ir_key(key):
    action = config.IR_COMMANDS.get(key)

    if action is None:
        log("Unmapped IR key: %r" % (key,))
        return

    kind, value = action

    if kind == "preset":
        apply_preset(int(value))

    elif kind == "input":
        set_input(str(value))


def main():
    last_key = None
    last_time = 0

    while True:
        code = receiver.decode()
        key = make_key(code)

        if key is None:
            continue

        now = time.ticks_ms()

        if key == last_key:
            if time.ticks_diff(last_time, now) < config.REPEAT_MS:
                continue

        last_key = key
        last_time = now

        process_ir_key(key)


main()
