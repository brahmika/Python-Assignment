def battery_drain(drain):
    battery = 100
    minutes = 0

    while battery > 0:
        battery -= drain
        minutes += 1

    return minutes