def atm_validator(balance, transactions):
    results = []
    for amt in transactions:
        if amt % 100 == 0 and balance >= amt:
            balance -= amt
            results.append("SUCCESS")
        else:
            results.append("FAILED")
    return results, balance