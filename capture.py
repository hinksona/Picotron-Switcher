# capture.py
import time
import irx5


def make_key(code):
    """
    Convert irx5.decode() output into a usable tuple/int key.
    """
    if code is None:
        return None

    if isinstance(code, tuple):
        return tuple(code)

    if isinstance(code, int):
        return code

    return None


receiver = irx5.IRX5(pins=[1])

last_key = None
last_time = 0
REPEAT_MS = 300


while True:
    code = receiver.decode()
    key = make_key(code)

    if key is None:
        continue

    now = time.ticks_ms()

    if key == last_key:
        if time.ticks_diff(last_time, now) < REPEAT_MS:
            continue

    last_key = key
    last_time = now

    print("key:", key)
