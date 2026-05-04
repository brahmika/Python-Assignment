def door_lock(correct_pin, attempts):
    for attempt in attempts:
        if attempt == correct_pin:
            return "ACCESS GRANTED"
    return "LOCKED"