def final_amount(amount):
    if amount >= 5000:
        return int(amount * 0.8)
    elif amount >= 3000:
        return int(amount * 0.9)
    elif amount >= 1000:
        return int(amount * 0.95)
    return amount