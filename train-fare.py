def train_fare(distance, age):
    fare = distance * 2

    if age >= 60:
        fare *= 0.7
    elif age < 12:
        fare *= 0.5

    return int(fare)