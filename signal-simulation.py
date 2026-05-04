def traffic_signal(t):
    t = t % 90
    if 1 <= t <= 30:
        return "RED"
    elif 31 <= t <= 45:
        return "YELLOW"
    return "GREEN"