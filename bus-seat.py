def bus_allocation(requests):
    seats = 40
    result = []

    for req in requests:
        if req <= seats:
            result.append("CONFIRMED")
            seats -= req
        else:
            result.append("WAITLISTED")

    return result