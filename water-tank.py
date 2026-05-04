def overflow_minute(flows):
    total = 0
    for i, f in enumerate(flows):
        total += f
        if total > 1000:
            return i + 1
    return -1